"""Tiny numpy software renderer (point splat + z-buffer) for headless preview PNGs."""
import numpy as np


def render_png(path, vertices, colors, normals, yaw=35.0, pitch=15.0, size=900, up_axis=1):
    from PIL import Image
    v = vertices - (vertices.max(0) + vertices.min(0)) / 2
    v = v / np.abs(v).max()
    a, b = np.radians(yaw), np.radians(pitch)
    up = np.eye(3)[up_axis]
    # rotate about up axis (yaw) then tilt (pitch) around the camera-right axis
    ax = [i for i in range(3) if i != up_axis]
    def rot(vec, ang, i, j):
        r = vec.copy(); c, s = np.cos(ang), np.sin(ang)
        r[:, i] = vec[:, i] * c - vec[:, j] * s; r[:, j] = vec[:, i] * s + vec[:, j] * c
        return r
    v = rot(v, a, ax[0], ax[1]); n = rot(normals.copy(), a, ax[0], ax[1])
    v = rot(v, b, up_axis, ax[1]); n = rot(n, b, up_axis, ax[1])
    sx, sy, depth = v[:, ax[0]], v[:, up_axis], v[:, ax[1]]
    x = ((sx * 0.45 + 0.5) * size).astype(int); y = ((0.5 - sy * 0.45 * 1.0) * size).astype(int)
    ok = (x >= 0) & (x < size) & (y >= 0) & (y < size) & (n[:, ax[1]] < 0.05)  # cull back-facing
    light = np.array([0.4, 0.8, 0.5]); light /= np.linalg.norm(light)
    lam = np.clip(n @ np.eye(3)[[ax[0], up_axis, ax[1]]].T @ light if False else
                  (n[:, ax[0]] * light[0] + n[:, up_axis] * light[1] + n[:, ax[1]] * light[2]), 0, 1)
    shade = 0.45 + 0.9 * lam
    img = np.full((size, size, 3), 14, np.float32)
    order = np.argsort(-depth[ok])  # far first, near overwrites
    xi, yi = x[ok][order], y[ok][order]
    c = np.clip(colors[ok][order] * shade[ok][order][:, None] + 0.04, 0, 1) * 255
    for dx in (0, 1):
        for dy in (0, 1):
            img[np.clip(yi + dy, 0, size - 1), np.clip(xi + dx, 0, size - 1)] = c
    Image.fromarray(img.astype(np.uint8)).save(path)
