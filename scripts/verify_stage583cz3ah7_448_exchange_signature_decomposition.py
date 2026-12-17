#!/usr/bin/env python3
"""AH.7.448: decompose pair-class transitions by exchanged-edge incidence signature."""
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "ah7448_ah7446", HERE / "verify_stage583cz3ah7_446_pair_class_transitions.py"
)
AH446 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AH446)

def _edge(edge):
    a, b = edge
    return tuple(sorted((int(a), int(b))))

def verify():
    result = AH446.verify()
    selected = {_edge(e) for e in result["selected_tree"]}
    alternative = {_edge(e) for e in result["alternative_tree"]}
    exchange = selected ^ alternative
    expected_exchange = {(0, 1), (2, 3)}
    if exchange != expected_exchange:
        raise AssertionError(f"unexpected exchange edges: {sorted(exchange)}")

    labels = {
        (0, 1): "edge_01",
        (2, 3): "edge_23",
    }
    signatures = Counter()
    changed_signatures = Counter()
    transition_by_signature = defaultdict(Counter)
    rows = result["pair_records"]
    seen = set()
    for row in rows:
        pair = tuple(sorted(_edge(e) for e in row["edges"]))
        if pair in seen:
            raise AssertionError(f"duplicate pair record: {pair}")
        seen.add(pair)
        present = set(pair) & exchange
        signature = "both" if len(present) == 2 else labels[next(iter(present))] if present else "neither"
        signatures[signature] += 1
        transition = f'{row["selected_class"]}->{row["alternative_class"]}'
        transition_by_signature[signature][transition] += 1
        if row["class_changed"]:
            changed_signatures[signature] += 1

    if len(rows) != 153 or sum(x["scenario_count"] for x in rows) != 578:
        raise AssertionError("pair/scenario conservation failed")
    if signatures["neither"] != 120 or signatures["both"] != 1:
        raise AssertionError("incidence-signature partition changed")
    if sum(signatures.values()) != 153:
        raise AssertionError("incidence signatures do not partition all pairs")
    if sum(changed_signatures.values()) != 32 or changed_signatures["neither"]:
        raise AssertionError("class-change decomposition disagrees with AH.447")
    if changed_signatures["both"]:
        raise AssertionError("the pair containing both exchanged edges must remain class-preserving")
    if sum(transition_by_signature.values(), Counter()) != Counter({
        f'{a}->{b}': 1 for a, b in []
    }) and sum(sum(c.values()) for c in transition_by_signature.values()) != 153:
        raise AssertionError("transition decomposition does not conserve pairs")

    return {
        "pair_count": len(rows),
        "scenario_count": sum(x["scenario_count"] for x in rows),
        "signature_pair_counts": dict(sorted(signatures.items())),
        "changed_pair_counts_by_signature": dict(sorted(changed_signatures.items())),
        "preserved_pair_counts_by_signature": {
            key: signatures[key] - changed_signatures[key] for key in sorted(signatures)
        },
        "transition_counts_by_signature": {
            key: dict(sorted(value.items())) for key, value in sorted(transition_by_signature.items())
        },
        "scope": "Descriptive decomposition for the two examined primary MSTs and fixed AH.429 census; no causal or universal claim."
    }

if __name__ == "__main__":
    print(verify())
