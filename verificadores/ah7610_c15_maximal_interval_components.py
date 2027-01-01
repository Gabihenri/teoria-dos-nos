#!/usr/bin/env python3
"""AH.7.610-C15: finite exact audit of maximal interval components."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
classes = runpy.run_path(str(ROOT / "verificadores/ah7596_c15_support_class_interval_unions.py"))
quotient = runpy.run_path(str(ROOT / "verificadores/ah7594_c15_support_line_translation_quotient.py"))

MODELS = classes["MODELS"]
edges_fn = classes["edges_fn"]
canonical_direction = classes["canonical_direction"]
align = quotient["translation_alignment"]
dot = quotient["dot"]
merge_intervals = classes["merge_intervals"]


def interval(p, q, d):
    dd = dot(d, d)
    return tuple(sorted((dot(p, d) / dd, dot(q, d) / dd)))


def translate_interval(I, z, d):
    shift = dot(z, d) / dot(d, d)
    return I[0] + shift, I[1] + shift


def build_support_classes(H):
    segments = []
    for p, q in edges_fn(H):
        d = canonical_direction(tuple(Q(q[i]) - Q(p[i]) for i in range(4)))
        I = interval(p, q, d)
        assert I[0] < I[1], ("degenerate segment", p, q)
        segments.append((p, q, d, I))

    groups = []
    for seg in segments:
        p, q, d, I = seg
        target = None
        for index, group in enumerate(groups):
            rp, _, rd, _ = group[0]
            if d == rd and align(rp, p, d) is not None:
                target = index
                break
        if target is None:
            groups.append([seg])
        else:
            groups[target].append(seg)
    return segments, groups


def audit_group(group):
    rp, _, d, _ = group[0]
    lifted = []
    for p, q, direction, I in group:
        assert direction == d
        found = align(rp, p, d)
        assert found is not None, ("class alignment disappeared", rp, p, d)
        z, _ = found
        lifted.append(translate_interval(I, z, d))

    components, gaps = merge_intervals(lifted)
    assert components, "nonempty support class produced no components"
    assert all(lo < hi for lo, hi in components)
    assert all(components[i][1] < components[i + 1][0]
               for i in range(len(components) - 1))
    assert all(gap[0] < gap[1] for gap in gaps)

    component_witnesses = []
    for clo, chi in components:
        containing = [(lo, hi) for lo, hi in lifted
                      if clo <= lo and hi <= chi]
        assert containing, ("component without input interval", clo, chi)
        left_witnesses = sum(1 for lo, hi in lifted if lo == clo)
        right_witnesses = sum(1 for lo, hi in lifted if hi == chi)
        assert left_witnesses > 0 and right_witnesses > 0, (
            "component endpoint lacks an extremal input witness",
            clo, chi, left_witnesses, right_witnesses)
        # No input interval may cross a positive gap or belong to two components.
        memberships = sum(1 for a, b in components if a <= lo and hi <= b
                          for lo, hi in lifted)
        assert memberships == len(lifted), (
            "an input interval is not assigned to exactly one component",
            memberships, len(lifted))
        component_witnesses.append((left_witnesses, right_witnesses,
                                    len(containing)))
    return lifted, components, gaps, component_witnesses


def main():
    total_segments = 0
    total_classes = 0
    total_components = 0
    total_gaps = 0

    for name, (H, a) in MODELS.items():
        segments, groups = build_support_classes(H)
        model_components = 0
        model_gaps = 0
        largest_class = 0
        for group in groups:
            lifted, components, gaps, witnesses = audit_group(group)
            model_components += len(components)
            model_gaps += len(gaps)
            largest_class = max(largest_class, len(group))
            # Components are maximal connected subsets of this finite interval union:
            # every input interval is contained in one component, and all gaps are strict.
            assert len(components) == len(gaps) + 1
        total_segments += len(segments)
        total_classes += len(groups)
        total_components += model_components
        total_gaps += model_gaps
        print(
            f"{name}: {len(segments)} segments; {len(groups)} support classes; "
            f"{model_components} maximal finite-union components; "
            f"{model_gaps} strict gaps; largest class={largest_class}."
        )

    print(
        f"PASS: {total_segments} segments in {total_classes} translated-support "
        f"classes yield {total_components} connected components separated by "
        f"{total_gaps} strict gaps."
    )
    print("PASS: every component endpoint has an exact rational extremal-interval witness.")
    print(
        "Scope: maximality is only relative to the finite interval family enumerated "
        "by AH.7.583/AH.7.596; no global torus-edge or CW-completeness claim."
    )


if __name__ == "__main__":
    main()
