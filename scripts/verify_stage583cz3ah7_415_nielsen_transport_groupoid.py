#!/usr/bin/env python3
"""AH.7.415: exact finite Nielsen transport groupoid on the eight canonical bases."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7414", HERE / "verify_stage583cz3ah7_414_rooted_nielsen_transport_atlas.py"
)
AH414 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH414)
AH407 = AH414.AH407


def _inverse_operation(operation):
    inverse = dict(operation)
    if operation["kind"] in ("left_multiply", "right_multiply"):
        inverse["power"] = -operation["power"]
    return inverse


def _inverse_path(path):
    return [
        _inverse_operation(operation)
        for operation in reversed(path)
    ]


def _apply(state, path):
    result = state
    for operation in path:
        result = AH407._apply_move(result, operation)
    return result


def verify():
    atlas = AH414.verify()
    rooted = {
        item["tree_index"]: item
        for item in atlas["rooted_paths"]
    }
    vertices = sorted(rooted)
    bases = {
        vertex: AH407._key(rooted[vertex]["basis_words"])
        for vertex in vertices
    }
    root_paths = {
        vertex: rooted[vertex]["path"]
        for vertex in vertices
    }

    transports = {}
    pair_certificates = []
    for source in vertices:
        for target in vertices:
            if source == target:
                path = []
            else:
                path = _inverse_path(root_paths[source]) + root_paths[target]
            result = _apply(bases[source], path)
            if result != bases[target]:
                raise AssertionError(
                    f"transport {source}->{target} does not reach canonical target basis"
                )
            inverse_result = _apply(bases[target], _inverse_path(path))
            if inverse_result != bases[source]:
                raise AssertionError(
                    f"inverse transport {target}->{source} failed for {source}->{target}"
                )
            transports[(source, target)] = path
            pair_certificates.append({
                "source_tree_index": source,
                "target_tree_index": target,
                "move_count": len(path),
                "forward_exact": True,
                "inverse_exact": True,
            })

    composition_checks = 0
    for source in vertices:
        for middle in vertices:
            for target in vertices:
                composed = transports[(source, middle)] + transports[(middle, target)]
                direct = transports[(source, target)]
                if _apply(bases[source], composed) != _apply(bases[source], direct):
                    raise AssertionError(
                        f"groupoid composition mismatch for {source}->{middle}->{target}"
                    )
                if _apply(bases[source], composed) != bases[target]:
                    raise AssertionError(
                        f"composed transport misses target basis for {source}->{middle}->{target}"
                    )
                composition_checks += 1

    return {
        "objects": len(vertices),
        "ordered_pair_transports": len(pair_certificates),
        "nonidentity_transports": sum(
            item["source_tree_index"] != item["target_tree_index"]
            for item in pair_certificates
        ),
        "forward_and_inverse_transports_verified": len(pair_certificates),
        "composition_checks": composition_checks,
        "all_pair_transports_exact": True,
        "all_inverse_transports_exact": True,
        "all_compositions_match_direct_transport": True,
        "pair_certificates": pair_certificates,
        "scope": (
            "Constructs the finite transport groupoid on the eight recorded canonical "
            "free bases. There is one explicitly represented Nielsen transport for each "
            "ordered pair, with exact inverse and all triple-composition checks. This is "
            "the pair groupoid of these eight objects, not the full automorphism group "
            "Aut(F5) and not a classification of all free bases."
        ),
    }


if __name__ == "__main__":
    print(verify())
