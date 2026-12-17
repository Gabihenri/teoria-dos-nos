#!/usr/bin/env python3
"""AH.7.334 lift the incidence test into the complete AH.7.322 family."""
from itertools import combinations

GENERATORS = (399, 131, 896, 76, 753, 58, 689, 772, 290, 168)
N = len(GENERATORS)
ALL = (1 << N) - 1


def popcount(mask):
    return mask.bit_count()


def union_of(mask):
    result = 0
    for index, generator in enumerate(GENERATORS):
        if mask & (1 << index):
            result |= generator
    return result


def build_fibres():
    fibres = {}
    for subset in range(1 << N):
        fibres.setdefault(union_of(subset), []).append(subset)
    return fibres


def enumerate_lifted_transitions():
    fibres = build_fibres()
    candidates = []
    for internal in range(1 << N):
        if popcount(internal) != 4:
            continue
        for toggle in range(N):
            toggle_bit = 1 << toggle
            if not (internal & toggle_bit):
                continue
            if popcount(GENERATORS[toggle]) != 3:
                continue

            lower_internal = internal ^ toggle_bit
            lower_union = union_of(internal)
            if union_of(lower_internal) != lower_union:
                continue
            lower_fibre = tuple(fibres[lower_union])
            if set(lower_fibre) != {lower_internal, internal}:
                continue

            outside = ALL ^ internal
            for external_slice in _submasks(outside):
                upper_union = union_of(internal | external_slice)
                residual = upper_union & ~union_of(external_slice)
                if residual != GENERATORS[toggle]:
                    continue

                matching_slices = tuple(
                    candidate
                    for candidate in _submasks(outside)
                    if union_of(internal | candidate) == upper_union
                )
                if matching_slices != (external_slice,):
                    continue

                labels = []
                for lower_choice in _submasks(lower_internal):
                    label = upper_union & ~union_of(lower_choice | external_slice)
                    labels.append((lower_choice, label))

                essential = tuple((k, label) for k, label in labels if label)
                candidates.append({
                    "internal_mask": internal,
                    "toggle_index_zero_based": toggle,
                    "external_slice_mask": external_slice,
                    "lower_union": lower_union,
                    "upper_union": upper_union,
                    "lower_fibre": list(lower_fibre),
                    "matching_external_slices": list(matching_slices),
                    "labels": [
                        {"lower_choice": k, "residual_label": label}
                        for k, label in labels
                    ],
                    "essential_count": len(essential),
                    "distinct_residual_labels": len({label for _, label in essential}),
                })
    return candidates


def _submasks(mask):
    result = []
    submask = mask
    while True:
        result.append(submask)
        if submask == 0:
            break
        submask = (submask - 1) & mask
    return tuple(sorted(result))


def verify_lifted_transition_classification():
    candidates = enumerate_lifted_transitions()
    assert len(candidates) == 1
    candidate = candidates[0]
    assert candidate["internal_mask"] == 900
    assert candidate["toggle_index_zero_based"] == 2
    assert candidate["external_slice_mask"] == 40
    assert candidate["lower_union"] == 942
    assert candidate["upper_union"] == 1022
    assert candidate["lower_fibre"] == [896, 900]
    assert candidate["matching_external_slices"] == [40]
    assert candidate["essential_count"] == 6
    assert candidate["distinct_residual_labels"] == 5
    assert sum(1 for item in candidate["labels"] if item["residual_label"] == 0) == 2

    return {
        "generator_count": N,
        "four_generator_internal_choices_examined": 210,
        "toggle_candidates_examined": "all size-three generators inside each internal choice",
        "external_slices_examined_per_internal_choice": "all subsets of the six outside indices",
        "admissible_lifted_transitions_found": len(candidates),
        "candidate": candidate,
        "seven_essential_case_excluded_for_this_family": True,
        "scope": (
            "complete 10-generator AH.7.322 witness family, with exact two-element "
            "lower fibre, unique external slice, and residual set equal to the "
            "three-element toggle generator"
        ),
    }


if __name__ == "__main__":
    print(verify_lifted_transition_classification())
