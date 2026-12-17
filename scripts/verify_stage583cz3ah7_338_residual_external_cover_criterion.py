#!/usr/bin/env python3
"""AH.7.338: residual external-cover criterion for fibre-slice saturation."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

MASK_322 = (399, 131, 896, 76, 753, 58, 689, 772, 290, 168)
MASK_335 = (9, 18, 36, 7, 216, 360, 512, 513, 514, 516)
CASES = (
    ("AH.7.322", MASK_322, 900, 40, 1022),
    ("AH.7.335", MASK_335, 15, 48, 511),
)


def union_of(generators, subset):
    result = 0
    for index, generator in enumerate(generators):
        if subset >> index & 1:
            result |= generator
    return result


def residual_external_cover_data(generators, internal, external_slice, upper):
    all_indices = (1 << len(generators)) - 1
    outside = all_indices ^ internal
    internal_union = union_of(generators, internal)
    residual = upper & ~internal_union
    admissible = tuple(
        index for index, generator in enumerate(generators)
        if (outside >> index & 1) and (generator & ~upper) == 0
    )
    admissible_mask = sum(1 << index for index in admissible)

    residual_covers = []
    for candidate in range(1 << len(generators)):
        if candidate & ~admissible_mask:
            continue
        if union_of(generators, candidate) & residual == residual:
            residual_covers.append(candidate)

    full_fibre = tuple(
        subset for subset in range(1 << len(generators))
        if union_of(generators, subset) == upper
    )
    external_parts = tuple(sorted({subset & outside for subset in full_fibre}))
    return {
        "internal_union": internal_union,
        "residual": residual,
        "admissible_external_indices": admissible,
        "residual_cover_subsets": tuple(residual_covers),
        "full_fibre_size": len(full_fibre),
        "external_parts_in_full_fibre": external_parts,
        "criterion_holds": tuple(residual_covers) == (external_slice,),
        "fibre_external_parts_equal_slice": external_parts == (external_slice,),
        "designated_slice_is_a_residual_cover": external_slice in residual_covers,
    }


def load_ah337_module():
    path = Path(__file__).resolve().parent / "verify_stage583cz3ah7_337_upper_fibre_decomposition.py"
    spec = spec_from_file_location("ah7337_for_ah7338", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def verify():
    outputs = {}
    for name, generators, internal, external_slice, upper in CASES:
        data = residual_external_cover_data(
            generators, internal, external_slice, upper
        )
        assert data["criterion_holds"], (name, data)
        assert data["fibre_external_parts_equal_slice"], (name, data)
        assert data["designated_slice_is_a_residual_cover"], (name, data)
        outputs[name] = data

    ah337 = load_ah337_module()
    prior_summary = ah337.enumerate_class()
    examined = prior_summary["families_examined"]
    coordinates = tuple(
        (generator_index, element_index)
        for generator_index in range(ah337.MUTABLE_GENERATORS)
        for element_index in range(ah337.ELEMENT_BITS)
    )
    survivors = []
    from itertools import combinations
    for radius in range(ah337.MAX_RADIUS + 1):
        mutations_iter = ((),) if radius == 0 else combinations(coordinates, radius)
        for mutations in mutations_iter:
            candidate = list(ah337.BASE)
            for generator_index, element_index in mutations:
                candidate[generator_index] ^= 1 << element_index
            inspected = ah337.inspect_family(tuple(candidate))
            if inspected is not None:
                survivors.append((tuple(candidate), inspected))
    assert examined == 36051 and len(survivors) == 26
    local_counts = {"families_examined": examined, "survivors": len(survivors)}
    for generators, _ in survivors:
        data = residual_external_cover_data(
            generators,
            ah337.INTERNAL,
            ah337.EXTERNAL_SLICE,
            ah337.UPPER,
        )
        assert data["criterion_holds"], data
        assert data["fibre_external_parts_equal_slice"], data
    local_counts["families_satisfying_unique_residual_external_cover"] = len(survivors)
    local_counts["all_26_saturate_the_same_external_slice"] = True

    return {
        "witnesses": outputs,
        "AH337_local_mutation_class": local_counts,
        "theorem_scope": (
            "The residual-cover criterion is an exact necessary-and-sufficient "
            "criterion for all representations of Z to have external part J, "
            "for fixed I and Z. Its hypotheses are checked exactly for AH.7.322, "
            "AH.7.335 and the 26 AH.7.336 survivors; this is not a claim that "
            "all admissible knot-theory families satisfy the criterion."
        ),
    }


if __name__ == "__main__":
    print(verify())
