"""Texturing without UVs: per-vertex color painting.

Strategy (honest, no AI model): the car mesh has no UV map, so instead of
image textures we compute per-vertex colors from
  1. a reference image projected from side/top views (optional), and
  2. a procedural 'Batmobile' paint scheme driven by surface orientation,
     height and curvature (glossy black body, red emissive-style accents,
     chrome-ish wheels region) -- a fully local, deterministic algorithm.
Vertex colors export in GLB COLOR_0. This is NOT an AI generator.
"""
import numpy as np
from .glb import compute_normals


def vertex_curvature(vertices, faces, normals):
    """Cheap curvature proxy: 1 - mean dot(normal, neighbour-average normal)."""
    n = len(vertices)
    acc = np.zeros((n, 3)); cnt = np.zeros(n)
    for a, b in ((0, 1), (1, 2), (2, 0)):
        np.add.at(acc, faces[:, a], normals[faces[:, b]]); np.add.at(cnt, faces[:, a], 1)
        np.add.at(acc, faces[:, b], normals[faces[:, a]]); np.add.at(cnt, faces[:, b], 1)
    cnt[cnt == 0] = 1
    avg = acc / cnt[:, None]
    ln = np.linalg.norm(avg, axis=1); ln[ln == 0] = 1
    avg /= ln[:, None]
    return np.clip(1.0 - np.einsum("ij,ij->i", normals, avg), 0, 1)


def orient_axes(vertices, up_axis=None):
    """(length_axis, width_axis, up_axis). Up comes from the file (FBX/glTF Y-up by default);
    of the remaining two axes the longer is the car length."""
    ext = vertices.max(0) - vertices.min(0)
    if up_axis is None:          # FBX UpAxis metadata is unreliable on Meshy exports;
        up_axis = int(np.argmin(ext))   # a car is flatter than it is wide/long
    rest = [a for a in range(3) if a != up_axis]
    rest.sort(key=lambda a: -ext[a])
    return rest[0], rest[1], up_axis


def sample_image(img, u, v):
    h, w = img.shape[:2]
    x = np.clip((u * (w - 1)).astype(int), 0, w - 1)
    y = np.clip(((1 - v) * (h - 1)).astype(int), 0, h - 1)
    return img[y, x, :3].astype(np.float32) / 255.0


def paint_batmobile(vertices, faces, normals=None, reference=None, ref_blend=0.35, up_axis=None):
    """Return (V,3) float colors in 0..1."""
    if normals is None:
        normals = compute_normals(vertices, faces)
    L, W, U = orient_axes(vertices, up_axis)
    lo, hi = vertices.min(0), vertices.max(0)
    t = (vertices - lo) / np.maximum(hi - lo, 1e-9)       # normalised 0..1 per axis
    lt, wt, ut = t[:, L], t[:, W], t[:, U]
    nu = normals[:, U]
    curv = vertex_curvature(vertices, faces, normals)

    # base: glossy gunmetal-black with subtle blue-ish sky tint on upward faces
    base = np.array([0.025, 0.027, 0.032])
    col = np.tile(base, (len(vertices), 1))
    col += np.clip(nu, 0, 1)[:, None] * np.array([0.03, 0.03, 0.045])

    # red accent glow: sharp-curvature creases + lower sill band + rear section
    crease = np.clip((curv - 0.04) * 9.0, 0, 1)
    sill = np.exp(-((ut - 0.22) / 0.05) ** 2) * (np.abs(normals[:, W]) > 0.5)
    rear = np.exp(-((lt - 0.08) / 0.07) ** 2) * (np.abs(normals[:, L]) > 0.4)
    red = np.array([0.85, 0.06, 0.03])
    glow = np.clip(0.8 * crease + 0.9 * sill + 0.9 * rear, 0, 1)
    col = col * (1 - glow[:, None]) + red * glow[:, None]

    # silver rim/chrome look for lowest, widest, most side-facing zones (wheels)
    wheel = (ut < 0.38) * (np.abs(normals[:, W]) > 0.6) * (np.abs(wt - 0.5) > 0.33)
    chrome = np.array([0.62, 0.60, 0.56])
    col = col * (1 - 0.8 * wheel[:, None]) + chrome * 0.8 * wheel[:, None]

    if reference is not None:
        # project the reference image front->back along the length axis as a
        # soft tint (side projection: u=length, v=up). Blend only on side faces.
        side = np.abs(normals[:, W])
        proj = sample_image(reference, lt, ut)
        k = ref_blend * np.clip(side, 0, 1)[:, None]
        col = col * (1 - k) + proj * k
    return np.clip(col, 0, 1).astype(np.float32)
