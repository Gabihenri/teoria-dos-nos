#!/usr/bin/env python3
"""AH.7.502: conditional information lower bound for symmetry-orbit multiplicities."""
import importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7501", HERE / "verify_stage583cz3ah7_501_reversal_compression.py"
)
AH501 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH501)


def verify():
    summary, encoded = AH501.verify()
    independent_counts = 0
    fixed_coordinate_orbits = 0
    paired_full_coordinates = 0
    for item in encoded["classes"]:
        if item["mode"] == "symmetric-upper-triangle":
            # Every stored coordinate represents one orbit under (x,y)<->(y,x).
            fixed_coordinate_orbits += len(item["terms"])
        elif item["mode"] == "paired-full":
            paired_full_coordinates += len(item["terms"])
        else:
            raise AssertionError("Unknown orbit encoding mode")
    independent_counts = fixed_coordinate_orbits + paired_full_coordinates
    if independent_counts != summary["stored_terms"] or independent_counts != 183:
        raise AssertionError("Independent multiplicity count disagrees with AH.501")
    # Conditional bound: if every stored multiplicity is an independent scalar
    # taking q possible values, an injective fixed-width code needs at least
    # ceil(log2(q**N)) = ceil(N*log2(q)) bits.
    return {
        "stored_coordinate_orbits": fixed_coordinate_orbits,
        "paired_class_coordinates": paired_full_coordinates,
        "independent_multiplicity_scalars": independent_counts,
        "original_scalar_entries": summary["original_support_terms"],
        "scalar_entry_reduction": summary["original_support_terms"] - independent_counts,
        "conditional_lower_bound": "ceil(N*log2(q)) bits for N independent multiplicities each with q possible values",
        "N": independent_counts,
        "assumption": "Known support coordinates and class-orbit metadata; each stored multiplicity can vary independently over the same q-value alphabet.",
        "scope": "Conditional information bound for the AH.501 representation model, not a lower bound for arbitrary encodings of the finite dataset and not a knot/link invariant."
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), sort_keys=True))
