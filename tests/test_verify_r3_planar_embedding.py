import unittest
import itertools
import math
from scripts.verify_r3_planar_embedding import (
    RotationState, PlanarR3Certificate, validate_planar_r3, _crossing_order_along_strand, _oriented_crossing_sign, _determinant_sign_from_cyclic_order, _forward_dart_at_crossings, _inspect, _boundary_order,
)

def make_state(swapped=False):
    rotation = (
        ("vAB", ("aAB", "bAB", "aABp", "bABp")),
        # This cyclic orientation is chosen so all six leaves are incident
        # to the same face in the planar embedding.
        ("vAC", ("aAC", "cACp", "aACp", "cAC")),
        ("vBC", ("bBC", "cBC", "bBCp", "cBCp")),
        ("pA0", ("pA0d",)), ("pA1", ("pA1d",)),
        ("pB0", ("pB0d",)), ("pB1", ("pB1d",)),
        ("pC0", ("pC0d",)), ("pC1", ("pC1d",)),
    )
    pairs = [("aAB", "aAC"), ("bAB", "bBC"), ("cAC", "cBC")]
    endpoint_edges = {
        "A": [("aABp", "pA0d"), ("aACp", "pA1d")],
        "B": [("bABp", "pB0d"), ("bBCp", "pB1d")],
        "C": [("cACp", "pC0d"), ("cBCp", "pC1d")],
    }
    if swapped:
        endpoint_edges = {
            strand: [(dart, f"p{strand}{1-i}d")
                     for i, (dart, _) in enumerate(edges)]
            for strand, edges in endpoint_edges.items()
        }
    pairs.extend(edge for edges in endpoint_edges.values() for edge in edges)
    strand_by_dart = {}
    for dart in ("aAB", "aAC", "aABp", "aACp"): strand_by_dart[dart] = "A"
    for dart in ("bAB", "bBC", "bABp", "bBCp"): strand_by_dart[dart] = "B"
    for dart in ("cAC", "cBC", "cACp", "cBCp"): strand_by_dart[dart] = "C"
    for strand in "ABC":
        for i in range(2): strand_by_dart[f"p{strand}{i}d"] = strand
    return RotationState(
        ("vAB", "vAC", "vBC"),
        ("pA0", "pA1", "pB0", "pB1", "pC0", "pC1"),
        tuple((p, p[1]) for p in ("pA0", "pA1", "pB0", "pB1", "pC0", "pC1")),
        tuple((p, 1 if p.endswith("0") else -1)
              for p in ("pA0", "pA1", "pB0", "pB1", "pC0", "pC1")),
        rotation, tuple(pairs), tuple(strand_by_dart.items())
    )

def fixture():
    return PlanarR3Certificate(
        make_state(False), make_state(True), ("A", "B", "C"),
        (("vAB", "A"), ("vAC", "A"), ("vBC", "B")),
        (("vAB", 1), ("vAC", 1), ("vBC", 1)),
    )

class PlanarR3Tests(unittest.TestCase):
    def test_planar_fixture_before_and_after(self):
        self.assertEqual(validate_planar_r3(fixture()), [])

    def test_crossing_order_is_derived_from_oriented_strand_paths(self):
        cert = fixture()
        self.assertEqual(_crossing_order_along_strand(cert.before, "A"), ("AB", "AC"))
        self.assertEqual(_crossing_order_along_strand(cert.before, "B"), ("AB", "BC"))
        self.assertEqual(_crossing_order_along_strand(cert.before, "C"), ("AC", "BC"))
        self.assertEqual(_crossing_order_along_strand(cert.after, "A"), ("AC", "AB"))
        self.assertEqual(_crossing_order_along_strand(cert.after, "B"), ("BC", "AB"))
        self.assertEqual(_crossing_order_along_strand(cert.after, "C"), ("BC", "AC"))


    def test_cyclic_sign_rule_matches_explicit_determinants_exhaustively(self):
        rays = ("O+", "O-", "U+", "U-")
        cyclic_orders = []
        for order in itertools.permutations(rays):
            if ((order.index("O-") - order.index("O+")) % 4 == 2
                    and (order.index("U-") - order.index("U+")) % 4 == 2):
                cyclic_orders.append(order)
        self.assertEqual(len(cyclic_orders), 8)
        checked = 0
        for order in cyclic_orders:
            angles = {ray: 2 * math.pi * i / 4 for i, ray in enumerate(order)}
            for forward_over in ("O+", "O-"):
                for forward_under in ("U+", "U-"):
                    expected = math.sin(angles[forward_under] - angles[forward_over])
                    determinant_sign = 1 if expected > 0 else -1
                    computed = _determinant_sign_from_cyclic_order(
                        order, forward_over, forward_under)
                    self.assertEqual(computed, determinant_sign)
                    checked += 1
        self.assertEqual(checked, 32)

    def test_cyclic_sign_rule_rejects_nontransverse_forward_rays(self):
        with self.assertRaises(ValueError):
            _determinant_sign_from_cyclic_order(
                ("O+", "U+", "O-", "U-"), "O+", "O-")


    def test_cyclic_rotation_of_each_vertex_order_preserves_signs(self):
        cert = fixture()
        state = cert.before
        for crossing, over in cert.over_by_crossing:
            expected = _oriented_crossing_sign(state, crossing, over)
            original_rotation = dict(state.rotation)
            for shift in range(4):
                rotated = tuple(
                    (v, ds[shift:] + ds[:shift] if v == crossing else ds)
                    for v, ds in state.rotation)
                changed = RotationState(
                    state.crossing_vertices, state.port_ids, state.strand_by_port,
                    state.direction_by_port, rotated, state.edge_pairs,
                    state.strand_by_dart)
                self.assertEqual(_oriented_crossing_sign(changed, crossing, over), expected)

    def test_permuting_record_order_does_not_change_local_sign(self):
        cert = fixture()
        state = cert.before
        expected = {v: _oriented_crossing_sign(state, v, dict(cert.over_by_crossing)[v])
                    for v in state.crossing_vertices}
        permuted = RotationState(
            tuple(reversed(state.crossing_vertices)),
            tuple(reversed(state.port_ids)),
            tuple(reversed(state.strand_by_port)),
            tuple(reversed(state.direction_by_port)),
            tuple(reversed(state.rotation)),
            tuple(reversed(state.edge_pairs)),
            tuple(reversed(state.strand_by_dart)))
        for crossing, over in cert.over_by_crossing:
            self.assertEqual(_oriented_crossing_sign(permuted, crossing, over), expected[crossing])

    def test_renaming_strands_and_crossings_preserves_local_sign(self):
        cert = fixture()
        state = cert.before
        strand_map = {"A": "X", "B": "Y", "C": "Z"}
        crossing_map = {"vAB": "qXY", "vAC": "qXZ", "vBC": "qYZ"}
        renamed = RotationState(
            tuple(crossing_map[v] for v in state.crossing_vertices),
            state.port_ids,
            tuple((p, strand_map[s]) for p, s in state.strand_by_port),
            state.direction_by_port,
            tuple((crossing_map.get(v, v), ds) for v, ds in state.rotation),
            state.edge_pairs,
            tuple((d, strand_map[s]) for d, s in state.strand_by_dart))
        over_map = {crossing_map[v]: strand_map[s] for v, s in cert.over_by_crossing}
        for old, new in crossing_map.items():
            self.assertEqual(
                _oriented_crossing_sign(renamed, new, over_map[new]),
                _oriented_crossing_sign(state, old, dict(cert.over_by_crossing)[old]))

    def test_oriented_determinant_signs_are_computed_as_positive(self):
        cert = fixture()
        for state in (cert.before, cert.after):
            for crossing, over in cert.over_by_crossing:
                self.assertEqual(_oriented_crossing_sign(state, crossing, over), 1)

    def test_reversing_one_strand_flips_its_two_crossing_signs(self):
        cert = fixture()
        state = cert.before
        directions = dict(state.direction_by_port)
        directions["pA0"] *= -1
        directions["pA1"] *= -1
        reversed_state = RotationState(
            state.crossing_vertices, state.port_ids, state.strand_by_port,
            tuple(directions.items()), state.rotation, state.edge_pairs,
            state.strand_by_dart)
        original = {v: _oriented_crossing_sign(state, v, dict(cert.over_by_crossing)[v])
                    for v in state.crossing_vertices}
        changed = {v: _oriented_crossing_sign(reversed_state, v, dict(cert.over_by_crossing)[v])
                   for v in state.crossing_vertices}
        self.assertEqual(changed["vAB"], -original["vAB"])
        self.assertEqual(changed["vAC"], -original["vAC"])
        self.assertEqual(changed["vBC"], original["vBC"])

    def test_mirroring_rotation_reverses_all_crossing_signs(self):
        cert = fixture()
        state = cert.before
        mirrored_rotation = tuple((v, tuple(reversed(ds)) if v in state.crossing_vertices else ds)
                                  for v, ds in state.rotation)
        mirrored = RotationState(
            state.crossing_vertices, state.port_ids, state.strand_by_port,
            state.direction_by_port, mirrored_rotation, state.edge_pairs,
            state.strand_by_dart)
        for crossing, over in cert.over_by_crossing:
            self.assertEqual(
                _oriented_crossing_sign(mirrored, crossing, over),
                -_oriented_crossing_sign(state, crossing, over))

    def test_reversing_two_strands_preserves_their_mutual_sign(self):
        cert = fixture()
        state = cert.before
        directions = dict(state.direction_by_port)
        for port in ("pA0", "pA1", "pB0", "pB1"):
            directions[port] *= -1
        reversed_state = RotationState(
            state.crossing_vertices, state.port_ids, state.strand_by_port,
            tuple(directions.items()), state.rotation, state.edge_pairs,
            state.strand_by_dart)
        original = {v: _oriented_crossing_sign(state, v, dict(cert.over_by_crossing)[v])
                    for v in state.crossing_vertices}
        changed = {v: _oriented_crossing_sign(reversed_state, v, dict(cert.over_by_crossing)[v])
                   for v in state.crossing_vertices}
        self.assertEqual(changed["vAB"], original["vAB"])
        self.assertEqual(changed["vAC"], -original["vAC"])
        self.assertEqual(changed["vBC"], -original["vBC"])

    def test_reversing_all_strands_preserves_all_signs(self):
        cert = fixture()
        state = cert.before
        directions = {p: -d for p, d in state.direction_by_port}
        reversed_state = RotationState(
            state.crossing_vertices, state.port_ids, state.strand_by_port,
            tuple(directions.items()), state.rotation, state.edge_pairs,
            state.strand_by_dart)
        for crossing, over in cert.over_by_crossing:
            self.assertEqual(
                _oriented_crossing_sign(reversed_state, crossing, over),
                _oriented_crossing_sign(state, crossing, over))

    def test_swapping_over_and_under_reverses_sign(self):
        cert = fixture()
        state = cert.before
        for crossing, over in cert.over_by_crossing:
            strands = {dict(state.strand_by_dart)[d]
                       for d in dict(state.rotation)[crossing]}
            under = next(iter(strands - {over}))
            self.assertEqual(
                _oriented_crossing_sign(state, crossing, under),
                -_oriented_crossing_sign(state, crossing, over))

    def test_nonplanar_rotation_is_rejected(self):
        cert = fixture()
        state = cert.before
        rotation = tuple(
            (v, ("aAC", "cAC", "aACp", "cACp") if v == "vAC" else ds)
            for v, ds in state.rotation
        )
        bad = PlanarR3Certificate(
            RotationState(state.crossing_vertices, state.port_ids, state.strand_by_port,
                          state.direction_by_port, rotation, state.edge_pairs, state.strand_by_dart),
            cert.after, cert.height_order, cert.over_by_crossing, cert.sign_by_crossing)
        self.assertTrue(any("planar sphere embedding" in e or "common face" in e or "exactly one face" in e
                            for e in validate_planar_r3(bad)))

    def test_wrong_strand_label_on_edge_is_rejected(self):
        cert = fixture()
        state = cert.before
        labels = dict(state.strand_by_dart)
        labels["aAB"] = "C"
        bad_state = RotationState(state.crossing_vertices, state.port_ids, state.strand_by_port,
                                  state.direction_by_port, state.rotation, state.edge_pairs,
                                  tuple(labels.items()))
        bad = PlanarR3Certificate(bad_state, cert.after, cert.height_order,
                                  cert.over_by_crossing, cert.sign_by_crossing)
        self.assertTrue(any("different strand" in e or "opposite cyclic" in e
                            for e in validate_planar_r3(bad)))

    def test_port_incidence_must_change_for_r3(self):
        cert = fixture()
        bad = PlanarR3Certificate(cert.before, cert.before, cert.height_order,
                                  cert.over_by_crossing, cert.sign_by_crossing)
        self.assertTrue(any("must change" in e for e in validate_planar_r3(bad)))

    def test_each_strand_must_be_one_connected_path(self):
        cert = fixture()
        state = cert.before
        pairs = [pair for pair in state.edge_pairs
                 if not set(pair) <= {"aAB", "aAC", "aABp", "aACp", "pA0d", "pA1d"}]
        pairs.extend((("aAB", "aABp"), ("aAC", "aACp"), ("pA0d", "pA1d")))
        bad_state = RotationState(
            state.crossing_vertices, state.port_ids, state.strand_by_port,
            state.direction_by_port, state.rotation, tuple(pairs), state.strand_by_dart)
        bad = PlanarR3Certificate(bad_state, cert.after, cert.height_order,
                                  cert.over_by_crossing, cert.sign_by_crossing)
        self.assertTrue(any("one connected path" in e for e in validate_planar_r3(bad)))




    def test_full_certificate_orientation_reversal_obeys_incidence_parity(self):
        cert = fixture()
        strands = ("A", "B", "C")
        base_signs = dict(cert.sign_by_crossing)
        incidence = {"vAB": {"A", "B"}, "vAC": {"A", "C"}, "vBC": {"B", "C"}}

        def reverse_state(state, selected):
            directions = tuple((p, -d if s in selected else d)
                               for p, d in state.direction_by_port
                               for s in [dict(state.strand_by_port)[p]])
            return RotationState(state.crossing_vertices, state.port_ids,
                                 state.strand_by_port, directions, state.rotation,
                                 state.edge_pairs, state.strand_by_dart)

        for mask in range(8):
            selected = {strands[i] for i in range(3) if mask & (1 << i)}
            before = reverse_state(cert.before, selected)
            after = reverse_state(cert.after, selected)
            over = dict(cert.over_by_crossing)
            signs = tuple((v, base_signs[v] * (-1 if len(incidence[v] & selected) % 2 else 1))
                          for v in cert.before.crossing_vertices)
            transformed = PlanarR3Certificate(before, after, cert.height_order,
                                               cert.over_by_crossing, signs)
            self.assertEqual(validate_planar_r3(transformed), [], msg=f"reversed={selected}")
            for v in cert.before.crossing_vertices:
                expected = base_signs[v] * (-1 if len(incidence[v] & selected) % 2 else 1)
                self.assertEqual(dict(signs)[v], expected)

    def test_full_certificate_mirror_reverses_all_crossing_signs(self):
        cert = fixture()

        def mirror_state(state):
            rotation = tuple((v, tuple(reversed(ds)) if v in state.crossing_vertices else ds)
                             for v, ds in state.rotation)
            return RotationState(state.crossing_vertices, state.port_ids,
                                 state.strand_by_port, state.direction_by_port,
                                 rotation, state.edge_pairs, state.strand_by_dart)

        mirrored = PlanarR3Certificate(
            mirror_state(cert.before), mirror_state(cert.after), cert.height_order,
            cert.over_by_crossing,
            tuple((v, -sign) for v, sign in cert.sign_by_crossing))
        self.assertEqual(validate_planar_r3(mirrored), [])


    def test_orientation_reversal_and_mirror_form_commuting_involutions(self):
        cert = fixture()
        incidence = {"vAB": {"A", "B"}, "vAC": {"A", "C"}, "vBC": {"B", "C"}}

        def transform(state, selected, mirror):
            directions = tuple((p, -d if dict(state.strand_by_port)[p] in selected else d)
                               for p, d in state.direction_by_port)
            rotation = tuple((v, tuple(reversed(ds))
                              if mirror and v in state.crossing_vertices else ds)
                             for v, ds in state.rotation)
            return RotationState(state.crossing_vertices, state.port_ids,
                                 state.strand_by_port, directions, rotation,
                                 state.edge_pairs, state.strand_by_dart)

        def transform_certificate(source, selected, mirror):
            factor = -1 if mirror else 1
            signs = tuple((v, sign * factor *
                           (-1 if len(incidence[v] & selected) % 2 else 1))
                          for v, sign in source.sign_by_crossing)
            return PlanarR3Certificate(
                transform(source.before, selected, mirror),
                transform(source.after, selected, mirror),
                source.height_order, source.over_by_crossing, signs)

        for mask in range(8):
            selected = {("A", "B", "C")[i] for i in range(3) if mask & (1 << i)}
            reversed_then_mirrored = transform_certificate(
                transform_certificate(cert, selected, False), set(), True)
            mirrored_then_reversed = transform_certificate(
                transform_certificate(cert, set(), True), selected, False)
            self.assertEqual(reversed_then_mirrored, mirrored_then_reversed)
            self.assertEqual(validate_planar_r3(reversed_then_mirrored), [])
            self.assertEqual(
                transform_certificate(reversed_then_mirrored, selected, True),
                cert)


    def test_symmetry_orbit_and_stabilizer_of_full_certificate(self):
        cert = fixture()
        incidence = {"vAB": {"A", "B"}, "vAC": {"A", "C"}, "vBC": {"B", "C"}}

        def act(source, mask, mirror):
            selected = {("A", "B", "C")[i] for i in range(3) if mask & (1 << i)}

            def state_action(state):
                strand_of_port = dict(state.strand_by_port)
                directions = tuple((p, -d if strand_of_port[p] in selected else d)
                                   for p, d in state.direction_by_port)
                rotation = tuple((v, tuple(reversed(ds))
                                  if mirror and v in state.crossing_vertices else ds)
                                 for v, ds in state.rotation)
                return RotationState(state.crossing_vertices, state.port_ids,
                                     state.strand_by_port, directions, rotation,
                                     state.edge_pairs, state.strand_by_dart)

            signs = tuple((v, sign * (-1 if mirror else 1) *
                           (-1 if len(incidence[v] & selected) % 2 else 1))
                          for v, sign in source.sign_by_crossing)
            return PlanarR3Certificate(state_action(source.before),
                                       state_action(source.after),
                                       source.height_order, source.over_by_crossing,
                                       signs)

        orbit = {act(cert, mask, mirror)
                 for mask in range(8) for mirror in (False, True)}
        self.assertEqual(len(orbit), 16)
        stabilizer = [(mask, mirror) for mask in range(8) for mirror in (False, True)
                      if act(cert, mask, mirror) == cert]
        self.assertEqual(stabilizer, [(0, False)])
        self.assertTrue(all(validate_planar_r3(item) == [] for item in orbit))

    def test_crossing_sign_vector_has_eight_classes_under_symmetry_action(self):
        cert = fixture()
        incidence = {"vAB": {"A", "B"}, "vAC": {"A", "C"}, "vBC": {"B", "C"}}
        base = dict(cert.sign_by_crossing)
        vectors = set()
        for mask in range(8):
            selected = {("A", "B", "C")[i] for i in range(3) if mask & (1 << i)}
            for mirror in (False, True):
                vector = tuple(base[v] * (-1 if mirror else 1) *
                               (-1 if len(incidence[v] & selected) % 2 else 1)
                               for v in ("vAB", "vAC", "vBC"))
                vectors.add(vector)
        self.assertEqual(len(vectors), 8)
        self.assertEqual(len(vectors), 2 ** 3)


    def test_sign_vector_is_not_a_complete_certificate_invariant(self):
        cert = fixture()
        directions = {p: -d for p, d in cert.before.direction_by_port}
        reversed_before = RotationState(
            cert.before.crossing_vertices, cert.before.port_ids,
            cert.before.strand_by_port, tuple(directions.items()),
            cert.before.rotation, cert.before.edge_pairs, cert.before.strand_by_dart)
        directions_after = {p: -d for p, d in cert.after.direction_by_port}
        reversed_after = RotationState(
            cert.after.crossing_vertices, cert.after.port_ids,
            cert.after.strand_by_port, tuple(directions_after.items()),
            cert.after.rotation, cert.after.edge_pairs, cert.after.strand_by_dart)
        globally_reversed = PlanarR3Certificate(
            reversed_before, reversed_after, cert.height_order,
            cert.over_by_crossing, cert.sign_by_crossing)
        self.assertNotEqual(globally_reversed, cert)
        self.assertEqual(globally_reversed.sign_by_crossing, cert.sign_by_crossing)
        self.assertEqual(validate_planar_r3(globally_reversed), [])

    def test_reduced_descriptor_requires_oriented_port_data(self):
        cert = fixture()
        def reduced(state):
            return (state.crossing_vertices, state.rotation, state.edge_pairs,
                    state.strand_by_dart)
        directions = {p: -d for p, d in cert.before.direction_by_port}
        reversed_before = RotationState(
            cert.before.crossing_vertices, cert.before.port_ids,
            cert.before.strand_by_port, tuple(directions.items()),
            cert.before.rotation, cert.before.edge_pairs, cert.before.strand_by_dart)
        self.assertEqual(reduced(cert.before), reduced(reversed_before))

    def test_full_certificate_is_invariant_under_global_port_and_dart_relabeling(self):
        cert = fixture()
        strand_map = {"A": "omega", "B": "beta", "C": "alpha"}
        crossing_map = {"vAB": "cross_9", "vAC": "cross_2", "vBC": "cross_7"}
        port_map = {p: f"boundary_{i}" for i, p in enumerate(cert.before.port_ids)}
        dart_ids = [d for _, ds in cert.before.rotation for d in ds]
        dart_map = {d: f"halfedge_{17-i}" for i, d in enumerate(dart_ids)}

        def rename_state(state):
            return RotationState(
                tuple(crossing_map[v] for v in reversed(state.crossing_vertices)),
                tuple(port_map[p] for p in reversed(state.port_ids)),
                tuple((port_map[p], strand_map[s]) for p, s in reversed(state.strand_by_port)),
                tuple((port_map[p], direction) for p, direction in reversed(state.direction_by_port)),
                tuple((crossing_map.get(v, port_map.get(v, v)),
                       tuple(dart_map[d] for d in ds))
                      for v, ds in reversed(state.rotation)),
                tuple((dart_map[e], dart_map[d]) for d, e in reversed(state.edge_pairs)),
                tuple((dart_map[d], strand_map[s]) for d, s in reversed(state.strand_by_dart)))

        transformed = PlanarR3Certificate(
            rename_state(cert.before), rename_state(cert.after),
            tuple(strand_map[s] for s in cert.height_order),
            tuple((crossing_map[v], strand_map[s]) for v, s in cert.over_by_crossing),
            tuple((crossing_map[v], sign) for v, sign in cert.sign_by_crossing))
        self.assertEqual(validate_planar_r3(transformed), [])

    def test_full_validator_accepts_consistent_arbitrary_strand_and_crossing_labels(self):
        cert = fixture()
        strand_map = {"A": "X", "B": "Y", "C": "Z"}
        crossing_map = {"vAB": "qXY", "vAC": "qXZ", "vBC": "qYZ"}

        def rename_state(state):
            return RotationState(
                tuple(crossing_map[v] for v in state.crossing_vertices),
                state.port_ids,
                tuple((p, strand_map[s]) for p, s in state.strand_by_port),
                state.direction_by_port,
                tuple((crossing_map.get(v, v), ds) for v, ds in state.rotation),
                state.edge_pairs,
                tuple((d, strand_map[s]) for d, s in state.strand_by_dart))

        renamed = PlanarR3Certificate(
            rename_state(cert.before), rename_state(cert.after),
            ("X", "Y", "Z"),
            tuple((crossing_map[v], strand_map[s]) for v, s in cert.over_by_crossing),
            tuple((crossing_map[v], sign) for v, sign in cert.sign_by_crossing))
        self.assertEqual(validate_planar_r3(renamed), [])


    def test_joint_direction_and_rotation_signature_identifies_symmetry_orbit(self):
        cert = fixture()
        incidence = {"vAB": {"A", "B"}, "vAC": {"A", "C"}, "vBC": {"B", "C"}}

        def act(mask, mirror):
            selected = {("A", "B", "C")[i] for i in range(3) if mask & (1 << i)}

            def state_action(state):
                directions = tuple(
                    (p, -d if dict(state.strand_by_port)[p] in selected else d)
                    for p, d in state.direction_by_port)
                rotation = tuple(
                    (v, tuple(reversed(ds)) if mirror and v in state.crossing_vertices else ds)
                    for v, ds in state.rotation)
                return RotationState(state.crossing_vertices, state.port_ids,
                                     state.strand_by_port, directions, rotation,
                                     state.edge_pairs, state.strand_by_dart)

            signs = tuple((v, sign * (-1 if mirror else 1) *
                           (-1 if len(incidence[v] & selected) % 2 else 1))
                          for v, sign in cert.sign_by_crossing)
            return PlanarR3Certificate(state_action(cert.before), state_action(cert.after),
                                       cert.height_order, cert.over_by_crossing, signs)

        orbit = [(mask, mirror, act(mask, mirror))
                 for mask in range(8) for mirror in (False, True)]

        def direction_signature(item):
            transformed = item[2]
            return (transformed.before.direction_by_port,
                    transformed.after.direction_by_port)

        def rotation_signature(item):
            transformed = item[2]
            return (transformed.before.rotation, transformed.after.rotation)

        def joint_signature(item):
            return (direction_signature(item), rotation_signature(item))

        self.assertEqual(len({direction_signature(x) for x in orbit}), 8)
        self.assertEqual(len({rotation_signature(x) for x in orbit}), 2)
        self.assertEqual(len({joint_signature(x) for x in orbit}), 16)
        self.assertEqual(len({x[2] for x in orbit}), 16)
        for _, _, transformed in orbit:
            self.assertEqual(validate_planar_r3(transformed), [])


    def test_oriented_port_data_reconstructs_each_strand_path_uniquely(self):
        cert = fixture()
        expected_crossings = {
            "A": {"vAB", "vAC"},
            "B": {"vAB", "vBC"},
            "C": {"vAC", "vBC"},
        }
        expected_pairs = {
            "A": {"AB", "AC"},
            "B": {"AB", "BC"},
            "C": {"AC", "BC"},
        }
        for state in (cert.before, cert.after):
            for strand in ("A", "B", "C"):
                crossing_order = _crossing_order_along_strand(state, strand)
                forward = _forward_dart_at_crossings(state, strand)
                self.assertEqual(len(crossing_order), 2)
                self.assertEqual(set(crossing_order), expected_pairs[strand])
                self.assertEqual(set(forward), expected_crossings[strand])
                self.assertEqual(len(set(forward.values())), 2)
        for strand in ("A", "B", "C"):
            self.assertEqual(
                _crossing_order_along_strand(cert.before, strand),
                tuple(reversed(_crossing_order_along_strand(cert.after, strand))))


    def test_boundary_port_cycle_is_independent_of_storage_order(self):
        cert = fixture()

        def boundary(state):
            errors, faces = _inspect(state, "test")
            self.assertEqual(errors, [])
            return _boundary_order(state, faces)

        def permute_storage(state):
            return RotationState(
                tuple(reversed(state.crossing_vertices)),
                tuple(reversed(state.port_ids)),
                tuple(reversed(state.strand_by_port)),
                tuple(reversed(state.direction_by_port)),
                tuple((v, tuple(ds[1:] + ds[:1]) if len(ds) == 4 else ds)
                      for v, ds in reversed(state.rotation)),
                tuple(reversed(state.edge_pairs)),
                tuple(reversed(state.strand_by_dart)))

        for state in (cert.before, cert.after):
            original = boundary(state)
            permuted = boundary(permute_storage(state))
            self.assertIsNotNone(original)
            self.assertIsNotNone(permuted)

            def same_oriented_cycle(x, y):
                return len(x) == len(y) and any(
                    x == y[i:] + y[:i] for i in range(len(y)))

            self.assertTrue(same_oriented_cycle(original, permuted))
            self.assertEqual(set(original), set(state.port_ids))


    def test_reflection_reverses_oriented_boundary_cycle(self):
        cert = fixture()

        def reflect(state):
            return RotationState(
                state.crossing_vertices,
                state.port_ids,
                state.strand_by_port,
                state.direction_by_port,
                tuple((v, (ds[0], ds[3], ds[2], ds[1]) if len(ds) == 4 else ds)
                      for v, ds in state.rotation),
                state.edge_pairs,
                state.strand_by_dart)

        def boundary(state):
            errors, faces = _inspect(state, "reflection")
            self.assertEqual(errors, [])
            order = _boundary_order(state, faces)
            self.assertIsNotNone(order)
            self.assertEqual(set(order), set(state.port_ids))
            return order

        def same_cycle(x, y):
            return len(x) == len(y) and any(
                x == y[i:] + y[:i] for i in range(len(y)))

        for state in (cert.before, cert.after):
            original = boundary(state)
            reflected = boundary(reflect(state))
            self.assertTrue(same_cycle(tuple(reversed(original)), reflected))
            self.assertFalse(same_cycle(original, reflected))


    def test_boundary_face_is_unique_and_ambiguous_input_is_rejected(self):
        cert = fixture()
        for state in (cert.before, cert.after):
            errors, faces = _inspect(state, "uniqueness")
            self.assertEqual(errors, [])
            port_darts = {dict(state.rotation)[p][0] for p in state.port_ids}
            candidates = [face for face in faces if port_darts <= set(face)]
            self.assertEqual(len(candidates), 1)
            self.assertIsNotNone(_boundary_order(state, faces))
            # A duplicated candidate must not be silently resolved by
            # selecting whichever face happens to occur first.
            self.assertIsNone(_boundary_order(state, faces + [candidates[0]]))


    def test_port_reassignment_between_strands_is_rejected(self):
        cert = fixture()
        state = cert.before
        labels = dict(state.strand_by_port)
        labels["pA0"] = "B"
        bad_state = RotationState(
            state.crossing_vertices, state.port_ids,
            tuple(labels.items()), state.direction_by_port,
            state.rotation, state.edge_pairs, state.strand_by_dart)
        errors, _ = _inspect(bad_state, "port-reassignment")
        self.assertTrue(any("port dart strand label disagrees" in e
                            or "requires exactly one incoming" in e
                            or "strand must contain" in e for e in errors))

    def test_edge_rewiring_across_strands_is_rejected(self):
        cert = fixture()
        state = cert.before
        pairs = list(state.edge_pairs)
        # Replace the A-endpoint edge by a cross-strand connection,
        # retaining a matching with nine edges and 18 darts.
        pairs.remove(("aABp", "pA0d"))
        pairs.remove(("bABp", "pB0d"))
        pairs.extend((("aABp", "pB0d"), ("bABp", "pA0d")))
        bad_state = RotationState(
            state.crossing_vertices, state.port_ids, state.strand_by_port,
            state.direction_by_port, state.rotation, tuple(pairs),
            state.strand_by_dart)
        errors, _ = _inspect(bad_state, "edge-rewiring")
        self.assertTrue(any("different strand" in e for e in errors))


    def test_enumerate_strand_preserving_port_attachments(self):
        cert = fixture()
        state = cert.before
        base_pairs = [pair for pair in state.edge_pairs
                      if not any(d.startswith("p") and d.endswith("d") for d in pair)]
        terminal_darts = ("aABp", "aACp", "bABp", "bBCp", "cACp", "cBCp")
        ports_by_strand = {
            strand: tuple(p for p, label in state.strand_by_port if label == strand)
            for strand in "ABC"
        }
        dart_by_strand = {
            strand: tuple(d for d in terminal_darts
                          if dict(state.strand_by_dart)[d] == strand)
            for strand in "ABC"
        }
        accepted = []
        rejected = 0
        for choices in itertools.product((0, 1), repeat=3):
            pairs = list(base_pairs)
            for strand, swap in zip("ABC", choices):
                ports = ports_by_strand[strand]
                darts = dart_by_strand[strand]
                assigned = ports[::-1] if swap else ports
                pairs.extend((dart, f"{port}d") for dart, port in zip(darts, assigned))
            candidate = RotationState(
                state.crossing_vertices, state.port_ids, state.strand_by_port,
                state.direction_by_port, state.rotation, tuple(pairs),
                state.strand_by_dart)
            errors, faces = _inspect(candidate, "attachment-enumeration")
            if errors:
                rejected += 1
                continue
            boundary = _boundary_order(candidate, faces)
            self.assertIsNotNone(boundary)
            self.assertEqual(set(boundary), set(candidate.port_ids))
            accepted.append((choices, boundary))
        self.assertEqual(len(accepted) + rejected, 8)
        self.assertGreaterEqual(len(accepted), 1)
        # The original attachment is among the enumerated configurations.
        self.assertTrue(any(choices == (0, 0, 0) for choices, _ in accepted))

        def same_oriented_cycle(x, y):
            return len(x) == len(y) and any(
                x == y[i:] + y[:i] for i in range(len(y)))

        original = next(boundary for choices, boundary in accepted
                        if choices == (0, 0, 0))
        distinct_oriented = [
            choices for choices, boundary in accepted
            if not same_oriented_cycle(original, boundary)
        ]
        def same_unoriented_cycle(x, y):
            return (same_oriented_cycle(x, y)
                    or same_oriented_cycle(tuple(reversed(x)), y))

        oriented_representatives = []
        unoriented_representatives = []
        for _, boundary in accepted:
            if not any(same_oriented_cycle(boundary, rep)
                       for rep in oriented_representatives):
                oriented_representatives.append(boundary)
            if not any(same_unoriented_cycle(boundary, rep)
                       for rep in unoriented_representatives):
                unoriented_representatives.append(boundary)
        self.assertEqual(len(oriented_representatives), 4)
        self.assertEqual(len(unoriented_representatives), 4)
        self.assertEqual(len(accepted), 8)
        print("AH.7.647 attachment enumeration:",
              {"accepted": len(accepted), "rejected": rejected,
               "accepted_choices": [choices for choices, _ in accepted],
               "distinct_oriented_cycles": len(oriented_representatives),
               "distinct_unoriented_cycles": len(unoriented_representatives),
               "boundaries": [(choices, boundary) for choices, boundary in accepted]})


    def test_oriented_attachment_enumeration_preserves_reversed_R3_paths(self):
        cert = fixture()

        def reattach(state, choices):
            rot = dict(state.rotation)
            labels = dict(state.strand_by_dart)
            ports_by_strand = {
                strand: tuple(p for p in state.port_ids
                              if dict(state.strand_by_port)[p] == strand)
                for strand in "ABC"
            }
            terminal_darts = {
                strand: tuple(d for v in state.crossing_vertices
                              for d in rot[v]
                              if d.endswith("p") and labels[d] == strand)
                for strand in "ABC"
            }
            endpoint_darts = {f"{p}d" for p in state.port_ids}
            pairs = [pair for pair in state.edge_pairs
                     if not (pair[0] in endpoint_darts or pair[1] in endpoint_darts)]
            current = {}
            for d, e in state.edge_pairs:
                if d in endpoint_darts:
                    d, e = e, d
                if e in endpoint_darts:
                    current[d] = e[:-1]
            for strand, swap in zip("ABC", choices):
                ports = [current[d] for d in terminal_darts[strand]]
                if swap:
                    ports.reverse()
                pairs.extend((d, f"{p}d")
                             for d, p in zip(terminal_darts[strand], ports))
            return RotationState(
                state.crossing_vertices, state.port_ids, state.strand_by_port,
                state.direction_by_port, state.rotation, tuple(pairs),
                state.strand_by_dart)

        reverse_crossing = {
            "A": (("AB", "AC"), ("AC", "AB")),
            "B": (("AB", "BC"), ("BC", "AB")),
            "C": (("AC", "BC"), ("BC", "AC")),
        }
        for choices in itertools.product((0, 1), repeat=3):
            before = reattach(cert.before, choices)
            after = reattach(cert.after, choices)
            for label, state in (("before", before), ("after", after)):
                errors, faces = _inspect(state, f"oriented-{label}-{choices}")
                self.assertEqual(errors, [])
                self.assertIsNotNone(_boundary_order(state, faces))
                for strand in "ABC":
                    forward = _forward_dart_at_crossings(state, strand)
                    self.assertEqual(len(forward), 2)
                    self.assertEqual(
                        set(forward),
                        {v for v in state.crossing_vertices
                         if strand in {dict(state.strand_by_dart)[d]
                                       for d in dict(state.rotation)[v]}})
            for strand in "ABC":
                before_order = _crossing_order_along_strand(before, strand)
                after_order = _crossing_order_along_strand(after, strand)
                self.assertEqual(after_order, tuple(reversed(before_order)))


    def test_oriented_crossing_sign_compatibility_under_port_reattachments(self):
        cert = fixture()

        def reattach(state, choices):
            rot = dict(state.rotation)
            labels = dict(state.strand_by_dart)
            endpoint_darts = {f"{p}d" for p in state.port_ids}
            pairs = [pair for pair in state.edge_pairs
                     if pair[0] not in endpoint_darts and pair[1] not in endpoint_darts]
            current = {}
            for d, e in state.edge_pairs:
                if d in endpoint_darts:
                    d, e = e, d
                if e in endpoint_darts:
                    current[d] = e[:-1]
            for strand, swap in zip("ABC", choices):
                darts = tuple(d for v in state.crossing_vertices for d in rot[v]
                              if d.endswith("p") and labels[d] == strand)
                ports = [current[d] for d in darts]
                if swap:
                    ports.reverse()
                pairs.extend((d, f"{p}d") for d, p in zip(darts, ports))
            return RotationState(
                state.crossing_vertices, state.port_ids, state.strand_by_port,
                state.direction_by_port, state.rotation, tuple(pairs),
                state.strand_by_dart)

        compatible = []
        certificate_valid = []
        details = []
        over = dict(cert.over_by_crossing)
        declared_signs = dict(cert.sign_by_crossing)
        for choices in itertools.product((0, 1), repeat=3):
            before, after = (reattach(cert.before, choices),
                             reattach(cert.after, choices))
            try:
                signs_before = {
                    v: _oriented_crossing_sign(before, v, over[v])
                    for v in before.crossing_vertices
                }
                signs_after = {
                    v: _oriented_crossing_sign(after, v, over[v])
                    for v in after.crossing_vertices
                }
            except (KeyError, ValueError):
                details.append((choices, "undefined"))
                continue
            matches = signs_before == signs_after
            declared_match = signs_before == declared_signs
            candidate = PlanarR3Certificate(
                before, after, cert.height_order,
                cert.over_by_crossing, cert.sign_by_crossing)
            certificate_errors = validate_planar_r3(candidate)
            if not certificate_errors:
                certificate_valid.append(choices)
            details.append((choices, signs_before, signs_after, matches,
                            declared_match, certificate_errors))
            if matches:
                compatible.append(choices)
        print("AH.7.649 oriented sign compatibility:",
              {"same_before_after": compatible,
               "declared_sign_match": [x[0] for x in details
                                       if len(x) > 4 and x[4]],
               "full_certificate_valid": certificate_valid,
               "details": details})
        self.assertEqual(len(compatible) + sum(
            item[1] == "undefined" for item in details), 8)
        self.assertEqual(len(certificate_valid), 2)
        self.assertEqual(set(certificate_valid), {(0, 0, 0), (1, 1, 1)})


    def test_all_realizable_oriented_sign_vectors_and_boundary_classes(self):
        cert = fixture()

        def reattach(state, choices):
            rot = dict(state.rotation)
            labels = dict(state.strand_by_dart)
            endpoint_darts = {f"{p}d" for p in state.port_ids}
            pairs = [pair for pair in state.edge_pairs
                     if pair[0] not in endpoint_darts and pair[1] not in endpoint_darts]
            current = {}
            for d, e in state.edge_pairs:
                if d in endpoint_darts:
                    d, e = e, d
                if e in endpoint_darts:
                    current[d] = e[:-1]
            for strand, swap in zip("ABC", choices):
                darts = tuple(d for v in state.crossing_vertices for d in rot[v]
                              if d.endswith("p") and labels[d] == strand)
                ports = [current[d] for d in darts]
                if swap:
                    ports.reverse()
                pairs.extend((d, f"{p}d") for d, p in zip(darts, ports))
            return RotationState(
                state.crossing_vertices, state.port_ids, state.strand_by_port,
                state.direction_by_port, state.rotation, tuple(pairs),
                state.strand_by_dart)

        def canonical_cycle(cycle, unoriented=False):
            variants = []
            seqs = [tuple(cycle)]
            if unoriented:
                seqs.append(tuple(reversed(cycle)))
            for seq in seqs:
                variants.extend(seq[i:] + seq[:i] for i in range(len(seq)))
            return min(variants)

        by_sign = {}
        boundary_by_sign = {}
        all_valid = []
        over = dict(cert.over_by_crossing)
        for choices in itertools.product((0, 1), repeat=3):
            before = reattach(cert.before, choices)
            after = reattach(cert.after, choices)
            signs_before = {
                v: _oriented_crossing_sign(before, v, over[v])
                for v in before.crossing_vertices
            }
            signs_after = {
                v: _oriented_crossing_sign(after, v, over[v])
                for v in after.crossing_vertices
            }
            self.assertEqual(signs_before, signs_after)
            sign_vector = tuple(signs_before[v] for v in ("vAB", "vAC", "vBC"))
            candidate = PlanarR3Certificate(
                before, after, cert.height_order, cert.over_by_crossing,
                tuple((v, signs_before[v]) for v in ("vAB", "vAC", "vBC")))
            errors = validate_planar_r3(candidate)
            self.assertEqual(errors, [], msg=f"{choices}: {errors}")
            all_valid.append(choices)
            by_sign.setdefault(sign_vector, []).append(choices)
            errors_b, faces_b = _inspect(before, "all-signs-before")
            errors_a, faces_a = _inspect(after, "all-signs-after")
            self.assertEqual(errors_b + errors_a, [])
            ob = _boundary_order(before, faces_b)
            oa = _boundary_order(after, faces_a)
            self.assertIsNotNone(ob)
            self.assertIsNotNone(oa)
            self.assertEqual(canonical_cycle(ob), canonical_cycle(oa))
            boundary_by_sign.setdefault(sign_vector, set()).add(
                canonical_cycle(ob, unoriented=True))
        print("AH.7.650 all sign vectors:",
              {"valid": all_valid, "by_sign": by_sign,
               "boundary_classes_by_sign": {
                   k: sorted(v) for k, v in boundary_by_sign.items()}})
        self.assertEqual(len(all_valid), 8)
        self.assertEqual(len(by_sign), 4)
        self.assertEqual(sorted(len(v) for v in by_sign.values()), [2, 2, 2, 2])
        self.assertTrue(all(len(v) == 1 for v in boundary_by_sign.values()))


    def test_all_height_orders_against_attachment_sign_classification(self):
        base = fixture()

        def reattach(state, choices):
            rot = dict(state.rotation)
            labels = dict(state.strand_by_dart)
            endpoint_darts = {f"{p}d" for p in state.port_ids}
            pairs = [pair for pair in state.edge_pairs
                     if pair[0] not in endpoint_darts and pair[1] not in endpoint_darts]
            current = {}
            for d, e in state.edge_pairs:
                if d in endpoint_darts:
                    d, e = e, d
                if e in endpoint_darts:
                    current[d] = e[:-1]
            for strand, swap in zip("ABC", choices):
                darts = tuple(d for v in state.crossing_vertices for d in rot[v]
                              if d.endswith("p") and labels[d] == strand)
                ports = [current[d] for d in darts]
                if swap:
                    ports.reverse()
                pairs.extend((d, f"{p}d") for d, p in zip(darts, ports))
            return RotationState(
                state.crossing_vertices, state.port_ids, state.strand_by_port,
                state.direction_by_port, state.rotation, tuple(pairs),
                state.strand_by_dart)

        def canonical_cycle(cycle):
            seq = tuple(cycle)
            return min(seq[i:] + seq[:i] for i in range(len(seq)))

        results = {}
        for height in itertools.permutations("ABC"):
            height_rank = {strand: i for i, strand in enumerate(height)}
            over = tuple(
                (v, min({dict(base.before.strand_by_dart)[d]
                         for d in dict(base.before.rotation)[v]},
                        key=height_rank.get))
                for v in base.before.crossing_vertices)
            by_sign = {}
            for choices in itertools.product((0, 1), repeat=3):
                before = reattach(base.before, choices)
                after = reattach(base.after, choices)
                signs_b = {
                    v: _oriented_crossing_sign(before, v, dict(over)[v])
                    for v in before.crossing_vertices}
                signs_a = {
                    v: _oriented_crossing_sign(after, v, dict(over)[v])
                    for v in after.crossing_vertices}
                self.assertEqual(signs_b, signs_a,
                                 msg=f"height={height}, choices={choices}")
                sign_vector = tuple(signs_b[v] for v in ("vAB", "vAC", "vBC"))
                candidate = PlanarR3Certificate(
                    before, after, tuple(height), over,
                    tuple((v, signs_b[v]) for v in ("vAB", "vAC", "vBC")))
                errors = validate_planar_r3(candidate)
                self.assertEqual(errors, [],
                                 msg=f"height={height}, choices={choices}: {errors}")
                by_sign.setdefault(sign_vector, []).append(choices)
            results[height] = by_sign
        print("AH.7.651 height-order classification:", results)
        self.assertEqual(len(results), 6)
        for height, by_sign in results.items():
            self.assertEqual(len(by_sign), 4, msg=f"height={height}")
            self.assertEqual(sorted(len(v) for v in by_sign.values()),
                             [2, 2, 2, 2], msg=f"height={height}")
            inversion_count = sum(
                height[i] > height[j]
                for i in range(3) for j in range(i + 1, 3))
            expected_product = -1 if inversion_count % 2 else 1
            self.assertTrue(all(
                a * b * c == expected_product for a, b, c in by_sign),
                msg=f"height={height}, expected product={expected_product}")


    def test_height_parity_product_is_invariant_under_all_strand_reversals(self):
        cert = fixture()

        def reverse_strands(state, reversed_labels):
            directions = dict(state.direction_by_port)
            for port in state.port_ids:
                strand = dict(state.strand_by_port)[port]
                if strand in reversed_labels:
                    directions[port] *= -1
            return RotationState(
                state.crossing_vertices, state.port_ids, state.strand_by_port,
                tuple(directions.items()), state.rotation, state.edge_pairs,
                state.strand_by_dart)

        for height in itertools.permutations("ABC"):
            rank = {strand: i for i, strand in enumerate(height)}
            inversion_count = sum(
                height[i] > height[j]
                for i in range(3) for j in range(i + 1, 3))
            expected_product = -1 if inversion_count % 2 else 1
            for mask in itertools.product((0, 1), repeat=3):
                reversed_labels = {
                    strand for strand, reverse in zip("ABC", mask) if reverse}
                products = []
                for original_state in (cert.before, cert.after):
                    state = reverse_strands(original_state, reversed_labels)
                    product = 1
                    signs = {}
                    for crossing in state.crossing_vertices:
                        incident = {
                            dict(state.strand_by_dart)[d]
                            for d in dict(state.rotation)[crossing]
                        }
                        over = min(incident, key=rank.get)
                        signs[crossing] = _oriented_crossing_sign(
                            state, crossing, over)
                        product *= signs[crossing]
                    products.append((product, signs))
                self.assertEqual(products[0][0], expected_product,
                                 msg=f"height={height}, reversed={sorted(reversed_labels)}")
                self.assertEqual(products[1][0], expected_product,
                                 msg=f"after height={height}, reversed={sorted(reversed_labels)}")
                self.assertEqual(products[0][1], products[1][1],
                                 msg=f"before/after height={height}, reversed={sorted(reversed_labels)}")


    def test_abstract_k3_sign_product_identity_exhaustively(self):
        # Abstract edge-sign law: swapping over/under at one crossing
        # negates that crossing sign; reversing either incident strand
        # also negates it. No planar fixture data enter this enumeration.
        edges = (("A", "B"), ("A", "C"), ("B", "C"))
        for base_signs in itertools.product((-1, 1), repeat=3):
            for height in itertools.permutations("ABC"):
                rank = {strand: i for i, strand in enumerate(height)}
                inversions = sum(
                    height[i] > height[j]
                    for i in range(3) for j in range(i + 1, 3))
                permutation_sign = -1 if inversions % 2 else 1
                for mask in itertools.product((-1, 1), repeat=3):
                    orientation = dict(zip("ABC", mask))
                    resulting = []
                    for (u, v), base in zip(edges, base_signs):
                        swap_height = -1 if rank[u] > rank[v] else 1
                        resulting.append(
                            base * swap_height * orientation[u] * orientation[v])
                    self.assertEqual(
                        resulting[0] * resulting[1] * resulting[2],
                        base_signs[0] * base_signs[1] * base_signs[2]
                        * permutation_sign)

if __name__ == "__main__":
    unittest.main()
