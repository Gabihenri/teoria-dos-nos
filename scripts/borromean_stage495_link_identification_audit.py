#!/usr/bin/env python3
"""Stage 495: audit whether the braid experiments identify Borromean rings."""
from __future__ import annotations
import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE470 = ROOT / "scripts/borromean_stage470_adversarial_laurent_search.py"

# Exact four-strand base word recorded in experimental Stage 494 commit
# cd373424dd70f6d58026837fd05ba30a05458d75.
BASE4 = (
    (0, 1), (1, 1), (2, -1), (1, 1),
    (0, 1), (0, 1), (2, 1), (1, -1),
    (0, -1), (0, 1), (1, -1), (0, 1),
    (2, 1), (0, 1), (1, 1), (0, -1),
)


def closure_components(strands: int, word: tuple[tuple[int, int], ...]) -> int:
    # A closed braid has one component for each cycle of its strand permutation.
    # Crossing signs do not affect that permutation.
    permutation = list(range(strands))
    for generator, sign in word:
        if not 0 <= generator < strands - 1 or sign not in (-1, 1):
            raise ValueError("invalid braid letter")
        permutation[generator], permutation[generator + 1] = (
            permutation[generator + 1], permutation[generator]
        )
    seen: set[int] = set()
    cycles = 0
    for start in range(strands):
        if start in seen:
            continue
        cycles += 1
        current = start
        while current not in seen:
            seen.add(current)
            current = permutation[current]
    return cycles


def main() -> None:
    source = STAGE470.read_text(encoding="utf-8")
    tree = ast.parse(source)
    functions = {node.name for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
    # Stage 470 optimizes algebraic/DP workload only. Its implementation has
    # no closure-component, linking-number, Milnor-invariant, or link-type test.
    forbidden_topological_checks = {
        "closure_components", "linking_number", "milnor_invariant",
        "borromean_test", "is_borromean", "component_count"
    }
    called_names = {
        node.func.id for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    no_link_identification = not (called_names & forbidden_topological_checks)
    assert "mutate" in functions and "profile" in functions
    assert no_link_identification

    base_components = closure_components(4, BASE4)
    assert base_components == 2, base_components

    payload = {
        "stage": 495,
        "status": "link_identification_scope_corrected",
        "stage470": {
            "classification": "generic seeded braid-word stress search; not a Borromean-link experiment",
            "seed": 20261216,
            "configurations": [
                {"strands": 2, "word_length": 32, "mutation_steps": 60},
                {"strands": 3, "word_length": 24, "mutation_steps": 80},
                {"strands": 4, "word_length": 16, "mutation_steps": 80}
            ],
            "topological_identification_present": False,
            "reason": "The search scores Laurent support/coefficient and DP state metrics and cross-checks bracket computations; it does not constrain or certify the closure as the Borromean rings.",
            "scope": "This audit does not claim that no individual generated closure could coincidentally be Borromean; it establishes that Stage 470 did not identify or certify such a link type."
        },
        "stage494_experimental_commit": {
            "commit": "cd373424dd70f6d58026837fd05ba30a05458d75",
            "base_word_strands": 4,
            "base_word_length": len(BASE4),
            "closure_component_count": base_components,
            "is_borromean_rings": False,
            "reason": "The Borromean rings have three components, whereas this closed four-strand braid has two components (cycles of its strand permutation)."
        },
        "conclusions": [
            "The Stage 470 name/prefix borromean_ must not be read as a link-type certificate.",
            "Stage 470 is retained only as a generic computational stress test for braid words and the bracket DP.",
            "The Stage 494 width experiment is about a two-component closure, not the Borromean rings.",
            "Neither Laurent support nor frontier-DP width is a topological invariant; no global optimum follows from these finite searches."
        ],
        "checks": {
            "stage470_source_parsed": True,
            "stage470_has_no_link_type_test": no_link_identification,
            "stage494_base_closure_has_two_components": base_components == 2
        },
        "verifier": "scripts/borromean_stage495_link_identification_audit.py"
    }
    assert all(payload["checks"].values())
    output = ROOT / "certificados/borromean_stage495_link_identification_audit.json"
    output.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    print("Stage 495: PASS")


if __name__ == "__main__":
    main()

# CI rerun marker: verifier remains read-only and regenerates the committed certificate.

# Trigger a clean CI comparison after canonical JSON serialization.
