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
    """Cubical planar pair of pants: a 5x3 cell rectangle with two holes."""
    cells = {(x, y) for x in range(5) for y in range(3)
             if (x, y) not in {(1, 1), (3, 1)}}
    vertices, edges, faces = set(), {}, []
    def vertex(x, y):
        return f"{prefix}v{x}_{y}"
    def edge(a, b):
        key = tuple(sorted((a, b)))
        eid = f"{prefix}e{len(edges)}"
        if key not in edge_lookup:
            edge_lookup[key] = eid
            edges[eid] = key
        return edge_lookup[key], 1 if edges[edge_lookup[key]] == (a, b) else -1
    edge_lookup = {}
    for x, y in sorted(cells):
        bl, br = vertex(x,y), vertex(x+1,y)
        tr, tl = vertex(x+1,y+1), vertex(x,y+1)
        vertices.update((bl, br, tr, tl))
        faces.append([edge(bl,br), edge(br,tr), edge(tr,tl), edge(tl,bl)])
    complex_data = {"vertices": sorted(vertices), "edges": edges, "faces": faces}
    complex_data["boundary_components"] = AH379.derive_boundary_components(complex_data)
    if len(complex_data["boundary_components"]) != 3:
        raise AssertionError("grid fixture must have exactly three boundary components")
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
