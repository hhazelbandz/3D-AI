"""Dependency-light GLB writer/reader (numpy only). Supports positions, normals,
vertex colors (COLOR_0), indices and a basic PBR material."""
import json
import struct
import numpy as np


def compute_normals(vertices, faces):
    v = vertices.astype(np.float64)
    f = faces
    n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    acc = np.zeros_like(v)
    for i in range(3):
        np.add.at(acc, f[:, i], n)
    ln = np.linalg.norm(acc, axis=1, keepdims=True)
    ln[ln == 0] = 1
    return (acc / ln).astype(np.float32)


def write_glb(path, vertices, faces, normals=None, colors=None,
              metallic=None, roughness=None, name="mesh"):
    """colors: (V,3|4) float 0..1 or uint8. metallic/roughness: scalar factors."""
    vertices = np.ascontiguousarray(vertices, dtype=np.float32)
    faces = np.ascontiguousarray(faces, dtype=np.uint32)
    if normals is None:
        normals = compute_normals(vertices, faces)
    normals = np.ascontiguousarray(normals, dtype=np.float32)
    chunks, views, accs = [], [], []

    def add(data, target, count, ctype, atype, extra=None):
        raw = data.tobytes()
        off = sum(len(c) for c in chunks)
        chunks.append(raw + b"\x00" * ((4 - len(raw) % 4) % 4))
        views.append({"buffer": 0, "byteOffset": off, "byteLength": len(raw), "target": target})
        a = {"bufferView": len(views) - 1, "componentType": ctype, "count": count, "type": atype}
        if extra:
            a.update(extra)
        accs.append(a)
        return len(accs) - 1

    attrs = {}
    attrs["POSITION"] = add(vertices, 34962, len(vertices), 5126, "VEC3",
                            {"min": vertices.min(0).tolist(), "max": vertices.max(0).tolist()})
    attrs["NORMAL"] = add(normals, 34962, len(normals), 5126, "VEC3")
    if colors is not None:
        c = np.asarray(colors)
        if c.dtype != np.uint8:
            c = (np.clip(c, 0, 1) * 255 + 0.5).astype(np.uint8)
        if c.shape[1] == 3:
            c = np.concatenate([c, np.full((len(c), 1), 255, np.uint8)], axis=1)
        attrs["COLOR_0"] = add(np.ascontiguousarray(c), 34962, len(c), 5121, "VEC4", {"normalized": True})
    idx = add(faces.reshape(-1), 34963, faces.size, 5125, "SCALAR")
    pbr = {"baseColorFactor": [1, 1, 1, 1],
           "metallicFactor": 0.0 if metallic is None else float(metallic),
           "roughnessFactor": 1.0 if roughness is None else float(roughness)}
    gltf = {"asset": {"version": "2.0", "generator": "3DAI core"},
            "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "name": name}],
            "meshes": [{"name": name, "primitives": [{"attributes": attrs, "indices": idx, "material": 0}]}],
            "materials": [{"name": "3DAI_Material", "pbrMetallicRoughness": pbr}],
            "buffers": [{"byteLength": sum(len(c) for c in chunks)}],
            "bufferViews": views, "accessors": accs}
    js = json.dumps(gltf, separators=(",", ":")).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    bin_ = b"".join(chunks)
    total = 12 + 8 + len(js) + 8 + len(bin_)
    with open(path, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, total))
        f.write(struct.pack("<II", len(js), 0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II", len(bin_), 0x004E4942)); f.write(bin_)
    return total


def read_glb_header(path):
    with open(path, "rb") as f:
        magic, ver, length = struct.unpack("<III", f.read(12))
        if magic != 0x46546C67:
            raise ValueError("not a GLB")
        clen, ctype = struct.unpack("<II", f.read(8))
        return json.loads(f.read(clen))


def to_y_up(vertices, normals, up_axis):
    """Rotate so that `up_axis` (+) becomes glTF +Y, preserving handedness."""
    if up_axis == 1:
        return vertices, normals
    if up_axis == 2:   # Z-up -> Y-up: (x,y,z) -> (x,z,-y)
        m = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], dtype=np.float32)
    else:              # X-up -> Y-up: (x,y,z) -> (-y,x,z)
        m = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], dtype=np.float32)
    return vertices @ m.T, normals @ m.T
