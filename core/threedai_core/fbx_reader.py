"""Minimal pure-Python binary FBX reader (geometry, UVs, materials, textures).

No third-party dependencies except numpy. Works on Python 3.8+.
Supports FBX binary versions 7100-7700 (32-bit and 64-bit node headers).
"""
import struct
import zlib
import numpy as np

MAGIC = b"Kaydara FBX Binary  \x00\x1a\x00"


class FBXNode(object):
    __slots__ = ("name", "props", "children")

    def __init__(self, name):
        self.name = name
        self.props = []
        self.children = []

    def find(self, name):
        for c in self.children:
            if c.name == name:
                return c
        return None

    def find_all(self, name):
        return [c for c in self.children if c.name == name]


_ARR = {"f": ("f4", 4), "d": ("f8", 8), "l": ("i8", 8), "i": ("i4", 4), "b": ("u1", 1)}


def _read_prop(buf, pos):
    t = chr(buf[pos]); pos += 1
    if t == "Y": return struct.unpack_from("<h", buf, pos)[0], pos + 2
    if t == "C": return bool(buf[pos]), pos + 1
    if t == "I": return struct.unpack_from("<i", buf, pos)[0], pos + 4
    if t == "F": return struct.unpack_from("<f", buf, pos)[0], pos + 4
    if t == "D": return struct.unpack_from("<d", buf, pos)[0], pos + 8
    if t == "L": return struct.unpack_from("<q", buf, pos)[0], pos + 8
    if t in _ARR:
        dt, _ = _ARR[t]
        n, enc, clen = struct.unpack_from("<III", buf, pos); pos += 12
        raw = bytes(buf[pos:pos + clen]); pos += clen
        if enc == 1:
            raw = zlib.decompress(raw)
        return np.frombuffer(raw, dtype="<" + dt, count=n).copy(), pos
    if t in ("S", "R"):
        n = struct.unpack_from("<I", buf, pos)[0]; pos += 4
        raw = bytes(buf[pos:pos + n]); pos += n
        return (raw.decode("utf-8", "replace") if t == "S" else raw), pos
    raise ValueError("Unknown FBX property type %r" % t)


def _read_node(buf, pos, version):
    big = version >= 7500
    if big:
        end, nprops, plen = struct.unpack_from("<QQQ", buf, pos); pos += 24
    else:
        end, nprops, plen = struct.unpack_from("<III", buf, pos); pos += 12
    nlen = buf[pos]; pos += 1
    if end == 0:
        return None, pos + 0
    node = FBXNode(bytes(buf[pos:pos + nlen]).decode("utf-8", "replace")); pos += nlen
    for _ in range(nprops):
        v, pos = _read_prop(buf, pos)
        node.props.append(v)
    sentinel = 25 if big else 13
    while pos < end:
        if end - pos <= sentinel and not any(buf[pos:end]):
            pos = end
            break
        child, pos = _read_node(buf, pos, version)
        if child is None:
            break
        node.children.append(child)
    return node, end


def parse_fbx(path):
    with open(path, "rb") as f:
        buf = f.read()
    if not buf.startswith(MAGIC):
        raise ValueError("Not a binary FBX file")
    version = struct.unpack_from("<I", buf, 23)[0]
    pos = 27
    root = FBXNode("")
    while pos < len(buf) - 32:
        node, pos = _read_node(buf, pos, version)
        if node is None:
            break
        root.children.append(node)
    return version, root


class MeshData(object):
    """Triangulated mesh with per-corner UVs (indexed)."""

    def __init__(self, name, vertices, faces, uvs=None, uv_faces=None, normals=None):
        self.name = name
        self.vertices = vertices      # (V,3) float32
        self.faces = faces            # (F,3) int32
        self.uvs = uvs                # (U,2) float32 or None
        self.uv_faces = uv_faces      # (F,3) int32 or None
        self.normals = normals

    def bounds(self):
        return self.vertices.min(axis=0), self.vertices.max(axis=0)


def _triangulate(poly_idx):
    """FBX polygon index array: last vertex of each polygon is stored as ~i.
    Returns triangles (fan) as index-into-corner arrays + vertex ids."""
    tris_v, tris_c = [], []
    start = 0
    for i, v in enumerate(poly_idx):
        if v < 0:
            corners = list(range(start, i + 1))
            verts = [int(poly_idx[c]) for c in corners]
            verts[-1] = ~verts[-1]
            for k in range(1, len(corners) - 1):
                tris_v.append((verts[0], verts[k], verts[k + 1]))
                tris_c.append((corners[0], corners[k], corners[k + 1]))
            start = i + 1
    return np.array(tris_v, dtype=np.int32), np.array(tris_c, dtype=np.int32)


def _triangulate_fast(poly_idx):
    poly_idx = np.asarray(poly_idx, dtype=np.int64)
    ends = np.nonzero(poly_idx < 0)[0]
    sizes = np.diff(np.concatenate([[-1], ends]))
    if np.all(sizes == 3):
        corners = np.arange(len(poly_idx)).reshape(-1, 3)
        verts = poly_idx.copy(); verts[ends] = ~verts[ends]
        return verts.reshape(-1, 3).astype(np.int32), corners.astype(np.int32)
    return _triangulate(poly_idx)


def extract_meshes(root):
    meshes = []
    objs = root.find("Objects")
    if objs is None:
        return meshes
    for g in objs.find_all("Geometry"):
        if len(g.props) < 3 or g.props[2] != "Mesh":
            continue
        name = str(g.props[1]).split("\x00")[0]
        v = g.find("Vertices"); pvi = g.find("PolygonVertexIndex")
        if v is None or pvi is None:
            continue
        verts = v.props[0].reshape(-1, 3).astype(np.float32)
        faces, corners = _triangulate_fast(pvi.props[0])
        uvs = uv_faces = None
        layer = g.find("LayerElementUV")
        if layer is not None:
            uvn = layer.find("UV"); uvi = layer.find("UVIndex")
            mapping = layer.find("MappingInformationType")
            mapping = mapping.props[0] if mapping else ""
            if uvn is not None:
                uvs = uvn.props[0].reshape(-1, 2).astype(np.float32)
                if mapping == "ByPolygonVertex":
                    if uvi is not None and len(uvi.props[0]):
                        idx = uvi.props[0].astype(np.int32)
                    else:
                        idx = np.arange(len(pvi.props[0]), dtype=np.int32)
                    uv_faces = idx[corners]
                elif mapping == "ByVertice" or mapping == "ByVertex":
                    uv_faces = faces.copy()
        normals = None
        nl = g.find("LayerElementNormal")
        if nl is not None and nl.find("Normals") is not None:
            normals = nl.find("Normals").props[0].reshape(-1, 3).astype(np.float32)
        meshes.append(MeshData(name, verts, faces, uvs, uv_faces, normals))
    return meshes


def describe(root):
    """Return textual summary of materials/textures found in the FBX."""
    out = {"materials": [], "textures": []}
    objs = root.find("Objects")
    if objs is None:
        return out
    for m in objs.find_all("Material"):
        out["materials"].append(str(m.props[1]).split("\x00")[0])
    for t in objs.find_all("Texture"):
        fn = t.find("FileName") or t.find("RelativeFilename")
        out["textures"].append(fn.props[0] if fn and fn.props else "?")
    for t in objs.find_all("Video"):
        c = t.find("Content")
        out.setdefault("embedded", []).append(
            (str(t.props[1]).split("\x00")[0], len(c.props[0]) if c and c.props else 0))
    return out


def load_fbx_meshes(path):
    version, root = parse_fbx(path)
    return version, root, extract_meshes(root)
