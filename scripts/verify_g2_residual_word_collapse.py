#!/usr/bin/env python3
"""Finite-state audit of the G2 exceptional-collapse bookkeeping.

This verifies only the signed residual-word transformation stated in the
paper: remove the two distinct endpoint crossings, then insert an RII pair
(s, -s). It does NOT certify any Reidemeister move or planar isotopy.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class G2Collapse:
    sign: str
    residual: tuple[str, ...]

    def __post_init__(self):
        if self.sign not in {"+", "-"}:
            raise ValueError("sign must be '+' or '-'")
        if len(self.residual) < 3 or len(self.residual) % 2 == 0:
            raise ValueError("L must be odd and at least 3")
        if any(x != self.sign for x in self.residual):
            raise ValueError("exceptional input residual must be homogeneous")

    def apply_endpoint_removals(self):
        # L >= 3 ensures the left and right endpoint crossings are distinct.
        if self.residual[0] == self.residual[-1] and len(self.residual) == 1:
            raise AssertionError("endpoint crossings must be distinct")
        return self.residual[1:-1]

    def restore_with_rii_pair(self):
        middle = self.apply_endpoint_removals()
        opposite = "-" if self.sign == "+" else "+"
        # An RII pair contributes opposite signs; the bookkeeping records
        # the new opposite-sign crossing in the residual word.
        restored = middle + (self.sign, opposite)
        return restored

    def verify(self):
        reduced = self.apply_endpoint_removals()
        restored = self.restore_with_rii_pair()
        opposite = "-" if self.sign == "+" else "+"
        assert len(reduced) == len(self.residual) - 2
        assert len(restored) == len(self.residual)
        assert restored.count(opposite) == 1
        assert restored.count(self.sign) == len(self.residual) - 1
        assert restored != self.residual
        assert len(set(restored)) == 2
        return {
            "L": len(self.residual),
            "endpoint_crossings_removed": 2,
            "length_after_R3_R1_bookkeeping": len(reduced),
            "RII_pair_inserted": 2,
            "final_length": len(restored),
            "opposite_sign_count": restored.count(opposite),
            "non_extreme": True,
            "residual_word": "".join(restored),
        }


def verify_both_signs():
    results = []
    for sign in ("+", "-"):
        for length in (3, 5, 7, 9):
            result = G2Collapse(sign, (sign,) * length).verify()
            results.append(result)
    return results


if __name__ == "__main__":
    import json
    print(json.dumps(verify_both_signs(), indent=2))
