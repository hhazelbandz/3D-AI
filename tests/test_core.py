import json, os, struct, sys, tempfile, unittest
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "core"))
from threedai_core.glb import write_glb, read_glb_header, compute_normals, to_y_up
from threedai_core.texturing import paint_batmobile, orient_axes
from threedai_core.fbx_reader import _triangulate_fast

CUBE_V = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], np.float32)
CUBE_F = np.array([[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]], np.int32)

class Core(unittest.TestCase):
    def test_triangulate_quads_and_tris(self):
        # one triangle (0,1,~2) + one quad (3,4,5,~6)
        v, c = _triangulate_fast(np.array([0, 1, ~2, 3, 4, 5, ~6]))
        self.assertEqual(v.tolist(), [[0,1,2],[3,4,5],[3,5,6]])
    def test_glb_roundtrip_header(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.glb")
            col = np.random.rand(8, 3).astype(np.float32)
            write_glb(p, CUBE_V, CUBE_F, colors=col)
            g = read_glb_header(p)
            prim = g["meshes"][0]["primitives"][0]
            self.assertIn("COLOR_0", prim["attributes"])
            self.assertEqual(g["accessors"][prim["indices"]]["count"], CUBE_F.size)
            self.assertEqual(os.path.getsize(p) % 4, 0)
    def test_up_axis_auto_is_flattest(self):
        v = CUBE_V * np.array([4, 2, 1], np.float32)
        self.assertEqual(orient_axes(v)[2], 2)
        self.assertEqual(orient_axes(v, 1)[2], 1)
    def test_to_y_up(self):
        v = np.array([[0, 0, 1]], np.float32)
        out, _ = to_y_up(v, v.copy(), 2)
        self.assertTrue(np.allclose(out, [[0, 1, 0]]))
    def test_paint_range_and_shape(self):
        c = paint_batmobile(CUBE_V * np.array([4, 2, 1], np.float32), CUBE_F)
        self.assertEqual(c.shape, (8, 3)); self.assertTrue((c >= 0).all() and (c <= 1).all())
    def test_normals_unit(self):
        n = compute_normals(CUBE_V, CUBE_F)
        self.assertTrue(np.allclose(np.linalg.norm(n, axis=1), 1, atol=1e-5))

if __name__ == "__main__":
    unittest.main(verbosity=2)
