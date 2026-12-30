"""Check the closed, consistently wound edges of the original Spark STL exports."""

from collections import Counter
import math
from pathlib import Path
import struct


TRIANGLE = struct.Struct("<12fH")
EXPORT_COUNT = 11


def check_mesh(path):
    data = path.read_bytes()
    if len(data) < 84:
        raise ValueError(f"{path.name}: incomplete STL header")
    triangle_count = struct.unpack_from("<I", data, 80)[0]
    if not triangle_count or len(data) != 84 + triangle_count * TRIANGLE.size:
        raise ValueError(f"{path.name}: STL size does not match its header")

    directed_edges = Counter()
    for triangle in TRIANGLE.iter_unpack(data[84:]):
        if not all(math.isfinite(value) for value in triangle[3:12]):
            raise ValueError(f"{path.name}: non-finite vertex coordinates")
        a, b, c = triangle[3:6], triangle[6:9], triangle[9:12]
        if len({a, b, c}) != 3:
            raise ValueError(f"{path.name}: triangle with a repeated vertex")
        directed_edges.update(((a, b), (b, c), (c, a)))

    for (start, end), count in directed_edges.items():
        if count != 1 or directed_edges[end, start] != 1:
            raise ValueError(f"{path.name}: open edge or inconsistent winding")
    return triangle_count


def main():
    meshes = sorted(Path(__file__).resolve().parent.glob("*.stl"))
    if len(meshes) != EXPORT_COUNT:
        raise SystemExit(f"Expected {EXPORT_COUNT} STL exports, found {len(meshes)}.")
    try:
        for path in meshes:
            print(f"{path.name}: {check_mesh(path):,} triangles, closed and oriented edges")
    except ValueError as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
