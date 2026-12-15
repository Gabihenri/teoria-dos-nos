#!/usr/bin/env python3
"""Stage 583-A: Stallings-fold audit of Stage 582 candidate maps in F_3."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "stage582_artifact" / "borromean_stage582_s4_conjugated_candidate_filter.json"
OUT = ROOT / "certificados" / "borromean_stage583a_stallings_basis_audit.json"
EXPECTED = (6406, 6348, 6406)


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word):
    return [-letter for letter in reversed(word)]


def candidate_images(signs, conjugators):
    images = []
    for i, conjugator in enumerate(conjugators, start=1):
        target = i % 3 + 1
        images.append(reduce_word(conjugator + [signs[i - 1] * target] + inverse_word(conjugator)))
    return images


def folded_core(words):
    """Fold the based bouquet of the three image words."""
    parent = [0]
    edges = []

    def new_vertex():
        parent.append(len(parent))
        return len(parent) - 1

    def find(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    def union(a, b):
        a, b = find(a), find(b)
        if a == b:
            return False
        parent[b] = a
        return True

    for word in words:
        vertex = 0
        for index, letter in enumerate(word):
            target = 0 if index == len(word) - 1 else new_vertex()
            edges.append((vertex, letter, target))
            edges.append((target, -letter, vertex))
            vertex = target
        assert vertex == 0

    changed = True
    while changed:
        changed = False
        transitions = {}
        for source, label, target in edges:
            source, target = find(source), find(target)
            key = (source, label)
            if key in transitions:
                changed |= union(transitions[key], target)
            else:
                transitions[key] = target

    vertices = {find(v) for v in range(len(parent))}
    positive_edges = {
        (find(source), label, find(target))
        for source, label, target in edges if label > 0
    }
    labels = {label for _, label, _ in positive_edges}
    full_rose = (
        len(vertices) == 1
        and len(positive_edges) == 3
        and labels == {1, 2, 3}
        and all(source == target for source, _, target in positive_edges)
    )
    return full_rose, len(vertices), len(positive_edges), labels


def self_tests():
    assert folded_core([[1], [2], [3]])[0]
    assert folded_core([[1, 2], [2], [3]])[0]
    assert not folded_core([[1, 1], [2], [3]])[0]
    assert not folded_core([[1], [2], [2]])[0]


def main():
    self_tests()
    raw = INPUT.read_bytes()
    source = json.loads(raw)
    assert source["stage"] == 582
    per_sign = []
    total = 0

    for shard, part in enumerate(source["per_sign_pattern"]):
        signs = part["signs"]
        candidates = part["survivor_generator_conjugators"]
        assert len(candidates) == EXPECTED[shard]
        automorphism_indices = []
        non_surjective_indices = []
        examples = []
        shapes = {}

        for index, conjugators in enumerate(candidates):
            images = candidate_images(signs, conjugators)
            full, vertices, edges, labels = folded_core(images)
            shape = (vertices, edges, tuple(sorted(labels)))
            shapes[str(shape)] = shapes.get(str(shape), 0) + 1
            if full:
                automorphism_indices.append(index)
            else:
                non_surjective_indices.append(index)
                if len(examples) < 5:
                    examples.append({
                        "candidate_index": index,
                        "generator_conjugators": conjugators,
                        "generator_images": images,
                        "folded_vertices": vertices,
                        "folded_positive_edges": edges,
                        "positive_labels": sorted(labels),
                    })

        per_sign.append({
            "signs": signs,
            "candidates_tested": len(candidates),
            "automorphisms_of_F3_certified": len(automorphism_indices),
            "non_surjective_endomorphisms": len(non_surjective_indices),
            "automorphism_candidate_indices": automorphism_indices,
            "non_surjective_candidate_indices": non_surjective_indices,
            "folded_core_graph_shapes": shapes,
            "non_surjective_examples": examples,
        })
        total += len(candidates)

    certified = sum(x["automorphisms_of_F3_certified"] for x in per_sign)
    rejected = total - certified
    assert total == 19160
    assert [x["automorphisms_of_F3_certified"] for x in per_sign] == [1184, 1258, 1184]
    assert [x["non_surjective_endomorphisms"] for x in per_sign] == [5222, 5090, 5222]

    certificate = {
        "stage": "583-A",
        "status": "complete_stallings_fold_audit_passed",
        "input": "borromean_stage582_s4_conjugated_candidate_filter.json",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "method": "Stallings folding of the core graph of the subgroup generated by the three candidate images",
        "criterion": "The folded core graph is the rank-three rose: one vertex and exactly one positive loop labelled 1, 2, and 3.",
        "theorem": "If the images generate F3, the induced endomorphism is surjective; every surjective endomorphism of the finitely generated free group F3 is injective (Hopfian), hence an automorphism.",
        "summary": {
            "candidate_maps_tested": total,
            "automorphisms_of_F3_certified": certified,
            "non_surjective_endomorphisms": rejected,
            "automorphism_rate": certified / total,
            "does_not_certify_descent_to_the_Borromean_presentation": True,
            "does_not_certify_peripheral_preservation_or_homeomorphism": True
        },
        "per_sign_pattern": per_sign,
        "limitations": [
            "The audit covers the complete Stage 582 candidate family.",
            "It certifies only automorphisms of the free group F3.",
            "It does not prove preservation of the normal closure of the Borromean relators.",
            "It does not classify peripheral structure or establish a homeomorphism of link complements."
        ]
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(certificate, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(certificate["summary"], indent=2))


if __name__ == "__main__":
    main()
