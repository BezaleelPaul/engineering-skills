"""Tests for stl_check.py: binary/ASCII parsing, volume and watertightness."""
import importlib.util
import struct
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "stl_check.py"
spec = importlib.util.spec_from_file_location("stl_check", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

CUBE_VERTICES = [
    (0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0),
    (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1),
]
CUBE_FACES = [
    (0, 2, 1), (0, 3, 2),      # bottom
    (4, 5, 6), (4, 6, 7),      # top
    (0, 1, 5), (0, 5, 4),      # front
    (1, 2, 6), (1, 6, 5),      # right
    (2, 3, 7), (2, 7, 6),      # back
    (3, 0, 4), (3, 4, 7),      # left
]


def cube_triangles():
    return [tuple(CUBE_VERTICES[i] for i in face) for face in CUBE_FACES]


def write_binary(path: Path, triangles) -> None:
    payload = [b"\0" * 80, struct.pack("<I", len(triangles))]
    for tri in triangles:
        payload.append(struct.pack("<3f", 0, 0, 0))
        for vertex in tri:
            payload.append(struct.pack("<3f", *vertex))
        payload.append(struct.pack("<H", 0))
    path.write_bytes(b"".join(payload))


def write_ascii(path: Path, triangles) -> None:
    lines = ["solid test"]
    for tri in triangles:
        lines += ["  facet normal 0 0 0", "    outer loop"]
        for vertex in tri:
            lines.append("      vertex %g %g %g" % vertex)
        lines += ["    endloop", "  endfacet"]
    lines.append("endsolid test")
    path.write_text("\n".join(lines))


class StlTests(unittest.TestCase):
    def test_binary_cube(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cube.stl"
            write_binary(path, cube_triangles())
            r = mod.analyse(path)
            self.assertEqual(r["format"], "binary")
            self.assertEqual(r["triangles"], 12)
            self.assertEqual(r["vertices"], 8)
            self.assertAlmostEqual(r["volume"], 1.0, places=5)
            self.assertTrue(r["watertight"])

    def test_ascii_cube(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cube.stl"
            write_ascii(path, cube_triangles())
            r = mod.analyse(path)
            self.assertEqual(r["format"], "ascii")
            self.assertTrue(r["watertight"])

    def test_open_mesh_not_watertight(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "open.stl"
            write_binary(path, cube_triangles()[:-2])
            r = mod.analyse(path)
            self.assertFalse(r["watertight"])
            self.assertGreater(r["boundary_edges"], 0)

    def test_degenerate_triangle_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "deg.stl"
            write_binary(path, [((0, 0, 0), (1, 0, 0), (2, 0, 0))])
            r = mod.analyse(path)
            self.assertEqual(r["degenerate"], 1)

    def test_bbox(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cube.stl"
            write_binary(path, cube_triangles())
            r = mod.analyse(path)
            self.assertEqual(r["bbox"]["min"], [0, 0, 0])
            self.assertEqual(r["bbox"]["max"], [1, 1, 1])

    def test_garbage_file_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.stl"
            path.write_text("not a mesh")
            with self.assertRaises(mod.StlError):
                mod.analyse(path)

    def test_truncated_binary_falls_back_then_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trunc.stl"
            path.write_bytes(b"\0" * 80 + struct.pack("<I", 100) + b"x" * 10)
            with self.assertRaises(mod.StlError):
                mod.analyse(path)


if __name__ == "__main__":
    unittest.main()
