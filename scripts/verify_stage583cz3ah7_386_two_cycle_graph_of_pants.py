#!/usr/bin/env python3
"""AH.7.386: two independent cycles in a four-vertex graph of pants."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent

def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH385 = _load("verify_stage583cz3ah7_385_finite_graph_of_surfaces.py", "ah7386_385")
AH381, AH382, AH383 = AH385.AH381, AH385.AH382, AH385.AH383
AH379, AH377 = AH385.AH379, AH385.AH377


def _pair_of_pants(prefix):
    """Triangulated tetrahedral sphere with three disjoint triangular vertex caps removed.

    A barycentric subdivision of each tetrahedron face uses edge-compatible
    global vertex labels. Removing the three small corner triangles around
    tetrahedron vertices 0, 1 and 2 creates three hexagonal boundary circles.
    """
    n = 3
    oriented_faces = [(0,2,1), (0,1,3), (0,3,2), (1,2,3)]
    vertices, edges, faces = set(), {}, []
    edge_lookup = {}

    def point(a, b, c, i, j):
        counts = [0, 0, 0, 0]
        counts[a] = n-i-j
        counts[b] = i
        counts[c] = j
        return tuple(counts)

    def directed_edge(u, v):
        key = tuple(sorted((u, v)))
        if key not in edge_lookup:
            eid = f"{prefix}e{len(edges)}"
            edge_lookup[key] = eid
            edges[eid] = key
        eid = edge_lookup[key]
        return eid, 1 if edges[eid] == (u, v) else -1

    for a, b, c in oriented_faces:
        for i in range(n+1):
            for j in range(n+1-i):
                vertices.add(point(a,b,c,i,j))
        for i in range(n):
            for j in range(n-i):
                lower = [
                    point(a,b,c,i,j),
                    point(a,b,c,i+1,j),
                    point(a,b,c,i,j+1),
                ]
                # Delete the corner triangle at a selected tetrahedron vertex.
                if not (lower[0] == point(a,b,c,n,0) and a in (0,1,2)):
                    faces.append([directed_edge(lower[k], lower[(k+1)%3]) for k in range(3)])
                if i+j <= n-2:
                    upper = [
                        point(a,b,c,i+1,j),
                        point(a,b,c,i+1,j+1),
                        point(a,b,c,i,j+1),
                    ]
                    # Corner caps at b or c are represented by the neighboring
                    # lower triangles in the same face; remove those too.
                    remove_upper = (
                        (upper[0] == point(a,b,c,0,n) and b in (0,1,2))
                        or (upper[2] == point(a,b,c,0,n) and c in (0,1,2))
                    )
                    if not remove_upper:
                        faces.append([directed_edge(upper[k], upper[(k+1)%3]) for k in range(3)])

    complex_data = {"vertices": sorted(vertices, key=repr), "edges": edges, "faces": faces}
    complex_data["boundary_components"] = AH379.derive_boundary_components(complex_data)
    if len(complex_data["boundary_components"]) != 3:
        raise AssertionError(f"pair-of-pants fixture has {len(complex_data['boundary_components'])} boundary components")
    lengths = {len(component["edges"]) for component in complex_data["boundary_components"]}
    if lengths != {6}:
        raise AssertionError(f"boundary cycles must all have six edges, got {lengths}")
    AH377.classify_surface(complex_data)
    return complex_data

def _graph_fixture():
    surfaces = [_pair_of_pants(f"P{i}_") for i in range(4)]
    # Degree sequence (3,3,2,2), five edges, connected and with cycle rank 2.
    gluings = [
        {"left":0,"right":1,"left_boundary":0,"right_boundary":0},
        {"left":1,"right":2,"left_boundary":1,"right_boundary":0},
        {"left":2,"right":0,"left_boundary":1,"right_boundary":1},
        {"left":0,"right":3,"left_boundary":2,"right_boundary":0},
        {"left":1,"right":3,"left_boundary":2,"right_boundary":1},
    ]
    return surfaces, gluings


def verify():
    surfaces, gluings = _graph_fixture()
    degrees = [-1, -1, -1, -1, -1]
    offsets = [0] * len(gluings)
    result = AH385.compare_graph(surfaces, gluings, offsets, degrees)
    assert result["graph"] == {"vertices":4,"edges":5,"cycle_rank":2}, result
    assert len(result["stable_letters"]) == 2, result
    assert result["surface_classification"] == {"type":"orientable","genus":2}, result
    assert result["euler_characteristic"] == -4, result
    assert result["abelianized_rank"] == 5, result
    assert result["same_reduced_signature"], result
    return {"four_pants_two_cycle_graph": result,
            "status":"two stable letters and genus-two quotient verified",
            "scope":"four cubical pair-of-pants spaces joined by five boundary-circle gluings"}


if __name__ == "__main__":
    print(verify())
