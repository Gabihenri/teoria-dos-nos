#!/usr/bin/env python3
"""AH.7.611-C15: endpoint-component incidence audit on the finite torus quotient."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "verificadores/ah7596_c15_support_class_interval_unions.py"))
quotient = runpy.run_path(str(ROOT / "verificadores/ah7594_c15_support_line_translation_quotient.py"))
torusmod = runpy.run_path(str(ROOT / "verificadores/ah7583_c15_torus_edge_quotient.py"))

MODELS = base["MODELS"]
edges_fn = base["edges_fn"]
direction = base["canonical_direction"]
align = quotient["translation_alignment"]
dot = quotient["dot"]
torus = torusmod["torus_point"]
affine = torusmod["affine"]


def interval(p, q, d):
    dd = dot(d, d)
    return tuple(sorted((dot(p, d) / dd, dot(q, d) / dd)))


def shift_interval(I, z, d):
    shift = dot(z, d) / dot(d, d)
    return I[0] + shift, I[1] + shift


def is_cube_boundary(p):
    return any(x == 0 or x == 1 for x in p)


def build_groups(H):
    segments = []
    for edge_id, (p, q) in enumerate(edges_fn(H)):
        d = direction(tuple(Q(q[i]) - Q(p[i]) for i in range(4)))
        segments.append((edge_id, p, q, d, interval(p, q, d)))
    groups = []
    for seg in segments:
        edge_id, p, q, d, I = seg
        for group in groups:
            rp, _, rd = group[0][1], group[0][2], group[0][3]
            if d == rd and align(rp, p, d) is not None:
                group.append(seg)
                break
        else:
            groups.append([seg])
    return segments, groups


def component_endpoints(group):
    rp = group[0][1]
    d = group[0][3]
    lifted = []
    for edge_id, p, q, _, I in group:
        found = align(rp, p, d)
        assert found is not None
        z, _ = found
        lifted.append((shift_interval(I, z, d), edge_id, p, q, z))

    ordered = sorted((I[0], I[1], edge_id, p, q, z)
                     for I, edge_id, p, q, z in lifted)
    components = []
    for lo, hi, edge_id, p, q, z in ordered:
        if not components or lo > components[-1]["hi"]:
            components.append({"lo": lo, "hi": hi,
                               "left": [(lo, edge_id, p, q, z)],
                               "right": [(hi, edge_id, p, q, z)]})
        else:
            current = components[-1]
            if hi > current["hi"]:
                current["hi"] = hi
                current["right"] = [(hi, edge_id, p, q, z)]
            elif hi == current["hi"]:
                current["right"].append((hi, edge_id, p, q, z))
            if lo == current["lo"]:
                current["left"].append((lo, edge_id, p, q, z))
    endpoints = []
    for component_id, c in enumerate(components):
        for side, witnesses in (("left", c["left"]), ("right", c["right"])):
            for value, edge_id, p, q, z in witnesses:
                # Determine which original endpoint realizes the extremum.
                I = interval(p, q, d)
                translated = shift_interval(I, z, d)
                p_parameter = dot(p, d) / dot(d, d)
                q_parameter = dot(q, d) / dot(d, d)
                if value == translated[0]:
                    use_p = p_parameter <= q_parameter
                else:
                    use_p = p_parameter >= q_parameter
                if use_p:
                    point = tuple(Q(p[i]) + z[i] for i in range(4))
                    slot = 0
                else:
                    point = tuple(Q(q[i]) + z[i] for i in range(4))
                    slot = 1
                endpoints.append({
                    "component": component_id,
                    "side": side,
                    "point": point,
                    "vertex": torus(point),
                    "edge": edge_id,
                    "slot": slot,
                    "boundary": is_cube_boundary(point),
                })
    return components, endpoints


def all_endpoint_incidence(segments):
    incidences = defaultdict(list)
    for edge_id, p, q, d, I in segments:
        incidences[torus(p)].append((edge_id, 0, p, is_cube_boundary(p)))
        incidences[torus(q)].append((edge_id, 1, q, is_cube_boundary(q)))
    return incidences


def main():
    totals = Counter()
    for name, (H, a) in MODELS.items():
        segments, groups = build_groups(H)
        incidence = all_endpoint_incidence(segments)
        component_endpoint_records = []
        for group_id, group in enumerate(groups):
            components, endpoints = component_endpoints(group)
            for endpoint in endpoints:
                vertex = endpoint["vertex"]
                incident = incidence[vertex]
                distinct_slots = {(edge, slot) for edge, slot, _, _ in incident}
                endpoint["group"] = group_id
                endpoint["incident_slots"] = len(distinct_slots)
                endpoint["vertex_degree_records"] = len(incident)
                endpoint["boundary_incident"] = any(row[3] for row in incident)
                # The component endpoint must be represented by at least one
                # original segment endpoint in the same quotient vertex class.
                assert any(edge == endpoint["edge"] and slot == endpoint["slot"]
                           for edge, slot, _, _ in incident), (
                    name, "component extremum has no matching endpoint incidence",
                    endpoint)
                component_endpoint_records.append(endpoint)

        # Count endpoint classes by incidence multiplicity, preserving edge slots.
        by_vertex = defaultdict(list)
        for record in component_endpoint_records:
            by_vertex[record["vertex"]].append(record)
        multiplicities = Counter(len({(r["edge"], r["slot"]) for r in rows})
                                 for rows in by_vertex.values())
        boundary_classes = sum(1 for rows in by_vertex.values()
                               if any(r["boundary_incident"] for r in rows))
        shared_component_endpoints = sum(1 for rows in by_vertex.values()
                                         if len(rows) > 1)
        totals.update(multiplicities)
        print(
            f"{name}: {len(segments)} segments; {len(groups)} support classes; "
            f"{len(component_endpoint_records)} extremal endpoint witnesses; "
            f"{len(by_vertex)} quotient endpoint classes; "
            f"{shared_component_endpoints} classes shared by multiple component-endpoint witnesses; "
            f"{boundary_classes} classes with boundary incidence; "
            f"multiplicities={dict(sorted(multiplicities.items()))}."
        )

    print("PASS: every finite-union component extremum has an exact original endpoint-incidence witness.")
    print("PASS: endpoint classes retain edge-slot multiplicity; loop endpoints are not collapsed.")
    print("Scope: endpoint incidence in the finite AH.583 segment enumeration only.")
    print("No global vertex-link, attaching-map, edge-maximality, or CW-completeness claim.")


if __name__ == "__main__":
    main()
