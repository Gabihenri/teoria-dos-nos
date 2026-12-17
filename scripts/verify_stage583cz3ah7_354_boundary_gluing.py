#!/usr/bin/env python3
"""AH.7.354: generic boundary gluing for two-strand local diagram patches.

This path-level interface glues a disk patch to fixed exterior arcs. It is
not yet a rotation-system surgery or a general Reidemeister recognizer.
"""

BOUNDARY = ["A0", "A1", "B0", "B1"]


def plain_patch():
    return {
        "boundary_order": BOUNDARY.copy(),
        "strands": {"A": ["A0", "A1"], "B": ["B0", "B1"]},
        "crossing_pairs": {},
        "over_strands": {},
    }


def r2_patch():
    return {
        "boundary_order": BOUNDARY.copy(),
        "strands": {"A": ["A0", "X", "Y", "A1"],
                    "B": ["B0", "X", "Y", "B1"]},
        "crossing_pairs": {"X": ("A", "B"), "Y": ("A", "B")},
        "over_strands": {"X": "A", "Y": "B"},
    }


def validate_patch(patch):
    if patch["boundary_order"] != BOUNDARY:
        raise ValueError("unexpected cyclic boundary order")
    strands = patch["strands"]
    if set(strands) != {"A", "B"}:
        raise ValueError("patch must contain exactly strands A and B")
    if strands["A"][0] != "A0" or strands["A"][-1] != "A1":
        raise ValueError("strand A has incorrect boundary endpoints")
    if strands["B"][0] != "B0" or strands["B"][-1] != "B1":
        raise ValueError("strand B has incorrect boundary endpoints")
    occurrences = {}
    for name, path in strands.items():
        if len(path) < 2 or len(path) != len(set(path)):
            raise ValueError(f"strand {name} path has repeated or missing events")
        for event in path[1:-1]:
            occurrences.setdefault(event, []).append(name)
    if set(occurrences) != set(patch["crossing_pairs"]):
        raise ValueError("crossing incidence keys do not match strand events")
    if set(patch["over_strands"]) != set(occurrences):
        raise ValueError("every crossing must have exactly one over-strand")
    for crossing, incident in occurrences.items():
        pair = tuple(patch["crossing_pairs"][crossing])
        if len(pair) != 2 or set(pair) != set(incident) or len(incident) != 2:
            raise ValueError("each crossing must join exactly strands A and B once")
        if patch["over_strands"][crossing] not in pair:
            raise ValueError("over-strand must be incident at its crossing")
    return {"crossings": len(occurrences), "strands": 2,
            "boundary_order": list(BOUNDARY)}


def validate_exterior(exterior):
    expected = {("A1", "A0"), ("B1", "B0")}
    actual = [tuple(arc) for arc in exterior]
    if len(actual) != 2 or set(actual) != expected:
        raise ValueError("exterior must pair A1-A0 and B1-B0 exactly once")
    return actual


def glue_patch(patch, exterior):
    stats = validate_patch(patch)
    arcs = validate_exterior(exterior)
    result = []
    for name, path in patch["strands"].items():
        start, end = path[0], path[-1]
        matches = [arc for arc in arcs if arc[0] == end and arc[-1] == start]
        if len(matches) != 1:
            raise ValueError(f"exterior does not uniquely close strand {name}")
        closed_path = list(path) + list(matches[0][1:])
        result.append({"strand": name, "closed_path": closed_path})
    if len({tuple(x["closed_path"]) for x in result}) != 2:
        raise ValueError("gluing merged or duplicated the two strand records")
    return {"closed_strands": result, "component_count": len(result),
            "crossing_count": stats["crossings"],
            "crossing_pairs": {k: list(v) for k, v in patch["crossing_pairs"].items()},
            "over_strands": dict(patch["over_strands"])}


def verify():
    exterior = [["A1", "A0"], ["B1", "B0"]]
    before_patch, after_patch = plain_patch(), r2_patch()
    before = glue_patch(before_patch, exterior)
    after = glue_patch(after_patch, exterior)
    assert before["component_count"] == after["component_count"] == 2
    assert before["crossing_count"] == 0 and after["crossing_count"] == 2
    assert before["closed_strands"][0]["closed_path"] == ["A0", "A1", "A0"]
    assert after["closed_strands"][0]["closed_path"] == ["A0", "X", "Y", "A1", "A0"]
    assert after["crossing_pairs"] == {"X": ["A", "B"], "Y": ["A", "B"]}
    assert after["over_strands"] == {"X": "A", "Y": "B"}
    return {"before": before, "after_r2": after,
            "preserved": ["four labelled boundary terminals", "two closed strand components",
                          "fixed exterior pairing", "crossing incidence and over/under decorations"],
            "scope": "Generic path-level gluing for this two-strand boundary interface; not a rotation-system surgery or general R2 recognizer."}


if __name__ == "__main__":
    print(verify())
