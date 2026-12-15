#!/usr/bin/env python3
"""Local oriented crossing audit for the declared Wirtinger convention.

Convention:
- the oriented projection plane is positive;
- t_O and t_U are the oriented over/under tangent vectors;
- positive meridians use the right-hand normal convention;
- the under-strand is traversed from U_in to U_out;
- epsilon=+1 is defined by u_out=o*u_in*o^{-1}.

The script computes the local rotation from actual rays and checks all
orientation reversals. It does NOT identify epsilon with writhe.
"""
from itertools import product
from math import atan2, pi


def local_data(over_orientation, under_orientation, plane_orientation):
    """Return determinant sign, cyclic order from U_in, and conjugation form."""
    assert over_orientation in (-1, 1)
    assert under_orientation in (-1, 1)
    assert plane_orientation in (-1, 1)

    t_o = (over_orientation, 0)
    t_u = (0, under_orientation)
    determinant = t_o[0] * t_u[1] - t_o[1] * t_u[0]
    epsilon = plane_orientation * (1 if determinant > 0 else -1)

    rays = {
        "O_out": t_o,
        "O_in": (-t_o[0], -t_o[1]),
        "U_out": t_u,
        "U_in": (-t_u[0], -t_u[1]),
    }

    def oriented_angle(item):
        x, y = item[1]
        return (plane_orientation * atan2(y, x)) % (2 * pi)

    cyclic = [name for name, _ in sorted(rays.items(), key=oriented_angle)]
    start = cyclic.index("U_in")
    cyclic = cyclic[start:] + cyclic[:start]
    expected = ("U_in", "O_out", "U_out", "O_in") if epsilon == 1 else (
        "U_in", "O_in", "U_out", "O_out"
    )
    assert tuple(cyclic) == expected

    relation = (
        "u_out = o*u_in*o^-1" if epsilon == 1
        else "u_out = o^-1*u_in*o"
    )
    return {
        "over_orientation": over_orientation,
        "under_orientation": under_orientation,
        "plane_orientation": plane_orientation,
        "determinant_sign": 1 if determinant > 0 else -1,
        "wirtinger_epsilon": epsilon,
        "cyclic_order_from_U_in": cyclic,
        "rotation_bit": 1 if epsilon == 1 else 0,
        "relation": relation,
    }


def main():
    rows = [
        local_data(o, u, p)
        for p, o, u in product((-1, 1), repeat=3)
    ]
    assert len(rows) == 8
    for row in rows:
        for changed in (
            local_data(-row["over_orientation"], row["under_orientation"],
                       row["plane_orientation"]),
            local_data(row["over_orientation"], -row["under_orientation"],
                       row["plane_orientation"]),
            local_data(row["over_orientation"], row["under_orientation"],
                       -row["plane_orientation"]),
        ):
            assert changed["wirtinger_epsilon"] == -row["wirtinger_epsilon"]
            assert changed["rotation_bit"] == 1 - row["rotation_bit"]

    for p in (-1, 1):
        for o, u in product((-1, 1), repeat=2):
            a = local_data(o, u, p)
            b = local_data(-o, -u, p)
            assert a["wirtinger_epsilon"] == b["wirtinger_epsilon"]
            assert a["cyclic_order_from_U_in"] == b["cyclic_order_from_U_in"]

    print("Local oriented Wirtinger/rotation truth table: PASS (8 cases)")
    for row in rows:
        print(
            f"plane={row['plane_orientation']:+d} "
            f"O={row['over_orientation']:+d} "
            f"U={row['under_orientation']:+d} "
            f"det={row['determinant_sign']:+d} "
            f"epsilon={row['wirtinger_epsilon']:+d} "
            f"bit={row['rotation_bit']} "
            f"order={','.join(row['cyclic_order_from_U_in'])}"
        )
    print("Single reversals flip epsilon and local rotation; double reversal preserves them.")
    print("No writhe signs are inferred.")


if __name__ == "__main__":
    main()
