#!/usr/bin/env python3
"""AH.7.486: count and verify an independent mixed-moment basis under reversal."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7484", HERE / "verify_stage583cz3ah7_484_boundary_moment_reconstruction.py"
)
AH484 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH484)

DEGREES = (2, 4, 6, 8)


def verify():
    base = AH484.verify()
    classes = base["class_results"]
    representatives = {}
    independent_count = 0
    total_moment_slots = 0
    verified_redundancies = 0
    class_basis = {}

    for signature, row in sorted(classes.items()):
        a, b, c, u = map(int, signature.split(","))
        reverse_signature = f"{b},{a},{c},{u}"
        if reverse_signature not in classes:
            raise AssertionError(f"Missing reversal partner {reverse_signature}")
        is_self = signature == reverse_signature
        pair_key = min(signature, reverse_signature)
        representative = signature == pair_key
        mixed = row["mixed_raw_boundary_moments"]
        reverse = classes[reverse_signature]["mixed_raw_boundary_moments"]
        slots = []
        for degree in DEGREES:
            for q in range(degree + 1):
                p = degree - q
                key = f"{p},{q}"
                transpose_key = f"{q},{p}"
                total_moment_slots += 1
                if mixed[key] != reverse[transpose_key]:
                    raise AssertionError(
                        f"Reversal relation failed at class={signature}, ({p},{q})"
                    )
                if is_self:
                    if q > p:
                        verified_redundancies += 1
                    else:
                        slots.append(key)
                elif representative:
                    slots.append(key)
                else:
                    verified_redundancies += 1
        if slots:
            independent_count += len(slots)
            class_basis[signature] = {
                "reverse_class": reverse_signature,
                "class_size": row["count"],
                "self_reversing": is_self,
                "independent_monomials": slots,
                "independent_count": len(slots),
            }
        else:
            class_basis[signature] = {
                "reverse_class": reverse_signature,
                "class_size": row["count"],
                "self_reversing": is_self,
                "independent_monomials": [],
                "independent_count": 0,
                "reconstructed_by_transposition": True,
            }

    if total_moment_slots != 192:
        raise AssertionError(f"Expected 192 raw moment slots, got {total_moment_slots}")
    if independent_count != 104 or verified_redundancies != 88:
        raise AssertionError(
            f"Expected 104 independent and 88 redundant slots; got {independent_count}, {verified_redundancies}"
        )
    return {
        "incidence_class_count": len(classes),
        "degrees": list(DEGREES),
        "total_mixed_moment_slots": total_moment_slots,
        "independent_mixed_moments": independent_count,
        "reconstructed_or_redundant_slots": verified_redundancies,
        "compression_ratio": f"{independent_count}/{total_moment_slots}",
        "reduction_percent": round(100 * verified_redundancies / total_moment_slots, 6),
        "class_basis": class_basis,
        "all_redundancies_certified_by_reversal": True,
        "interpretation_limit": "Exact bookkeeping reduction for the finite auxiliary spanning-tree exchange census; not a knot/link invariant or a probability law."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
