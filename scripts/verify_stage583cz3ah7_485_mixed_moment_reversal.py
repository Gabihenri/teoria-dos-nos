#!/usr/bin/env python3
"""AH.7.485: audit transpose symmetry of mixed raw-boundary moments under reversal."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7484", HERE / "verify_stage583cz3ah7_484_boundary_moment_reconstruction.py"
)
AH484 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH484)

ORDERS = (2, 4, 6, 8)


def verify():
    base = AH484.verify()
    classes = base["class_results"]
    checks = 0
    self_reversing_checks = 0
    paired_checks = 0
    class_rows = {}

    for signature, row in sorted(classes.items()):
        a, b, c, u = map(int, signature.split(","))
        reverse_signature = f"{b},{a},{c},{u}"
        reverse_row = classes.get(reverse_signature)
        if reverse_row is None:
            raise AssertionError(f"Missing reversal class {reverse_signature}")
        moments = row["mixed_raw_boundary_moments"]
        reverse_moments = reverse_row["mixed_raw_boundary_moments"]
        local = 0
        for degree in ORDERS:
            for q in range(degree + 1):
                p = degree - q
                key = f"{p},{q}"
                transposed_key = f"{q},{p}"
                left = moments[key]
                right = reverse_moments[transposed_key]
                if left != right:
                    raise AssertionError(
                        f"Mixed-moment reversal failed: class {signature}, "
                        f"monomial X^{p}Y^{q}: {left} != reverse {right}"
                    )
                checks += 1
                local += 1
                if signature == reverse_signature:
                    self_reversing_checks += 1
                else:
                    paired_checks += 1
        class_rows[signature] = {
            "reverse_class": reverse_signature,
            "class_size": row["count"],
            "reverse_class_size": reverse_row["count"],
            "transpose_moment_checks": local,
            "self_reversing": signature == reverse_signature,
            "all_transpose_equalities_verified": True,
        }
        if row["count"] != reverse_row["count"]:
            raise AssertionError("Reversal-related classes must have equal cardinality")

    return {
        "valid_directed_exchanges": base["valid_directed_exchanges"],
        "incidence_class_count": len(classes),
        "mixed_moment_transpose_equalities": checks,
        "self_reversing_class_equalities": self_reversing_checks,
        "paired_reverse_class_equalities": paired_checks,
        "all_reversal_transpose_identities_verified": True,
        "class_audit": class_rows,
        "identity": "For the reversal involution, X and Y exchange roles; hence S_(b,a,c,u)(p,q)=S_(a,b,c,u)(q,p) for every audited even total degree.",
        "interpretation_limit": "Finite combinatorial identity for raw cut-boundary moments in the auxiliary spanning-tree exchange census; not a knot/link invariant or a probability law."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
