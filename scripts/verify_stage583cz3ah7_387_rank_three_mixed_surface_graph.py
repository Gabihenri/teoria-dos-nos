#!/usr/bin/env python3
"""AH.7.387: rank-three graph with mixed vertex-surface types."""
import importlib.util
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent

def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

AH386 = _load("verify_stage583cz3ah7_386_two_cycle_graph_of_pants.py", "ah7387_386")
AH385 = AH386.AH385


def _triangular_annulus(prefix):
    outer = [f"{prefix}o{i}" for i in range(3)]
    inner = [f"{prefix}i{i}" for i in range(3)]
    edges, faces = {}, []
    for i in range(3):
        j = (i + 1) % 3
        edges[f"{prefix}oe{i}"] = (outer[i], outer[j])
        edges[f"{prefix}ie{i}"] = (inner[i], inner[j])
        edges[f"{prefix}r{i}"] = (outer[i], inner[i])
        faces.append([
            (f"{prefix}oe{i}", 1), (f"{prefix}r{j}", 1),
            (f"{prefix}ie{i}", -1), (f"{prefix}r{i}", -1),
        ])
    return {
        "vertices": outer + inner, "edges": edges, "faces": faces,
        "boundary_components": [
            {"vertices": outer, "edges": [f"{prefix}oe{i}" for i in range(3)]},
            {"vertices": inner, "edges": [f"{prefix}ie{i}" for i in range(3)]},
        ],
    }


def _graph_fixture():
    surfaces = [AH386._pair_of_pants(f"Q{i}_") for i in range(4)]
    surfaces.append(_triangular_annulus("A_"))
    # 5-cycle plus two chords: V=5, E=7, beta_1=3.
    # Vertex degrees (3,3,3,3,2) match boundary counts (3,3,3,3,2).
    pairs = [(0,1),(1,2),(2,3),(3,4),(4,0),(0,2),(1,3)]
    used = [0] * len(surfaces)
    gluings = []
    for u,v in pairs:
        gluings.append({"left":u,"right":v,
                        "left_boundary":used[u],"right_boundary":used[v]})
        used[u] += 1
        used[v] += 1
    assert used == [3,3,3,3,2]
    return surfaces, gluings


def _cyclic_relator_key(relator):
    word = tuple(relator)
    if not word:
        return ()
    inverse = tuple((name, -exponent) for name, exponent in reversed(word))
    variants = []
    for candidate in (word, inverse):
        variants.extend(candidate[i:] + candidate[:i] for i in range(len(candidate)))
    return min(variants)


def _compare_relators_up_to_conjugacy(geometric, algebraic):
    if geometric["generator_count"] != algebraic["generator_count"]:
        return False
    if geometric["relator_count"] != algebraic["relator_count"]:
        return False
    if geometric["abelianized_rank"] != algebraic["abelianized_rank"]:
        return False
    if geometric["relator_count"] != 1:
        return geometric["relators"] == algebraic["relators"]
    return _cyclic_relator_key(geometric["relators"][0]) == _cyclic_relator_key(algebraic["relators"][0])

def verify():
    surfaces, gluings = _graph_fixture()
    offsets = [0] * len(gluings)
    orientation = None
    for candidate in product((1,-1), repeat=len(gluings)):
        q = AH385.quotient_graph_of_surfaces(surfaces, gluings, offsets, list(candidate))
        if q["classification"]["classification"] == {"type":"orientable","genus":3}:
            orientation = list(candidate)
            break
    if orientation is None:
        raise AssertionError("no orientation assignment yields the predicted closed orientable genus-three surface")
    result = AH385.compare_graph(surfaces, gluings, offsets, orientation)
    result["same_relator_up_to_conjugacy_and_inversion"] = _compare_relators_up_to_conjugacy(result["geometric"], result["graph_of_spaces"])
    result["boundary_map_degrees"] = orientation
    assert result["graph"] == {"vertices":5,"edges":7,"cycle_rank":3}, result
    assert len(result["stable_letters"]) == 3, result
    assert result["surface_classification"] == {"type":"orientable","genus":3}, result
    assert result["euler_characteristic"] == -4, result
    assert result["abelianized_rank"] == 6, result
    result["exact_presentation_comparison_open"] = not result["same_relator_up_to_conjugacy_and_inversion"]
    return {"mixed_five_vertex_graph":result,
            "status":"graph rank, stable-letter count, topology and abelianization verified; word-level presentation comparison remains open",
            "scope":"four cubical pairs of pants and one triangular annulus, joined along seven boundary circles"}

if __name__ == "__main__":
    print(verify())
