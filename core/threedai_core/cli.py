"""3DAI command line: inspect / texture / convert. Pure Python 3.8+ + numpy (+Pillow for --reference)."""
import argparse, json, os, sys, time
import numpy as np
from .fbx_reader import load_fbx_meshes, describe
from .glb import write_glb, compute_normals, to_y_up
from .texturing import orient_axes
from .texturing import paint_batmobile


def cmd_inspect(a):
    ver, root, meshes = load_fbx_meshes(a.input)
    info = {"fbx_version": ver, "materials_textures": describe(root), "meshes": []}
    for m in meshes:
        lo, hi = m.bounds()
        info["meshes"].append({"name": m.name, "vertices": int(len(m.vertices)), "triangles": int(len(m.faces)),
                               "has_uvs": m.uvs is not None, "bounds_min": lo.tolist(), "bounds_max": hi.tolist()})
    print(json.dumps(info, indent=2))


def cmd_texture(a):
    ver, root, meshes = load_fbx_meshes(a.input)
    if not meshes:
        sys.exit("No mesh found")
    m = max(meshes, key=lambda x: len(x.faces))
    ref = None
    if a.reference:
        from PIL import Image
        ref = np.asarray(Image.open(a.reference).convert("RGB"))
    t = time.time()
    n = compute_normals(m.vertices, m.faces)
    up = a.up_axis if a.up_axis is not None else orient_axes(m.vertices)[2]
    colors = paint_batmobile(m.vertices, m.faces, n, ref, a.ref_blend, up_axis=up)
    verts, nrm = to_y_up(m.vertices, n, up)
    print("up axis:", "XYZ"[up], "(auto)" if a.up_axis is None else "(override)")
    size = write_glb(a.output, verts, m.faces, nrm, colors, metallic=0.6, roughness=0.25, name=m.name)
    print("wrote %s (%.1f MB) in %.1fs" % (a.output, size / 1e6, time.time() - t))


def main(argv=None):
    p = argparse.ArgumentParser(prog="threedai")
    s = p.add_subparsers(dest="cmd", required=True)
    i = s.add_parser("inspect"); i.add_argument("input"); i.set_defaults(fn=cmd_inspect)
    t = s.add_parser("texture"); t.add_argument("input"); t.add_argument("output")
    t.add_argument("--reference"); t.add_argument("--up-axis", type=int, choices=[0,1,2]); t.add_argument("--ref-blend", type=float, default=0.35)
    t.set_defaults(fn=cmd_texture)
    a = p.parse_args(argv); a.fn(a)


if __name__ == "__main__":
    main()
