#!/usr/bin/env python3
"""Stage 318: conservative Tietze elimination on the semisimplicial pi1 presentation.

The target is the Stage 314 difference-loop word in the deterministic
spanning-tree basis. Every elimination uses a relator in which the eliminated
generator occurs exactly once; this is an elementary Tietze transformation.
A nonempty residual word is inconclusive, never evidence of nontriviality.
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/borromean_semisimplicial_pi1.py"
PRESENTATION = ROOT / "certificados/borromean_semisimplicial_pi1_presentation.json"
OUTPUT = ROOT / "certificados/borromean_stage318_tietze_loop_reduction.json"

# Stage 314: W_d W_a^{-1}, with the same deterministic generator names.
TARGET_INITIAL = [
    ("g181", -1), ("g141", 1), ("g142", -1),
    ("g52", 1), ("g51", -1), ("g581", -1), ("g185", 1)
]


def inverse(word):
    return [(name, -sign) for name, sign in reversed(word)]


def freely_reduce(word):
    result = []
    for letter in word:
        if result and result[-1][0] == letter[0] and result[-1][1] == -letter[1]:
            result.pop()
        else:
            result.append(letter)
    return result


def cyclic_reduce(word):
    word = freely_reduce(word)
    while len(word) > 1 and word[0][0] == word[-1][0] and word[0][1] == -word[-1][1]:
        word = freely_reduce(word[1:-1])
    return word


def substitute(word, generator, expression):
    replacement = expression
    replacement_inverse = inverse(expression)
    out = []
    for name, sign in word:
        if name == generator:
            out.extend(replacement if sign == 1 else replacement_inverse)
        else:
            out.append((name, sign))
    return freely_reduce(out)


def solve_for(relator, generator, sign):
    index = next(i for i, letter in enumerate(relator)
                 if letter == (generator, sign))
    prefix, suffix = relator[:index], relator[index+1:]
    if sign == 1:
        # P x S = 1  =>  x = P^{-1} S^{-1}
        return freely_reduce(inverse(prefix) + inverse(suffix))
    # P x^{-1} S = 1  =>  x = S P
    return freely_reduce(suffix + prefix)


def dehn_reduce(word, relators):
    """Apply only strictly length-decreasing consequences of relators."""
    word = cyclic_reduce(word)
    steps = []
    while word:
        changed = False
        for ri, relator in enumerate(relators):
            if len(relator) < 2:
                continue
            variants = []
            for inverse_flag, base in ((False, relator), (True, inverse(relator))):
                for rotation in range(len(base)):
                    rotated = base[rotation:] + base[:rotation]
                    variants.append((inverse_flag, rotation, rotated))
            for inverse_flag, rotation, relation in variants:
                length = len(relation)
                for split in range(length - 1, (length // 2), -1):
                    prefix, suffix = relation[:split], relation[split:]
                    replacement = inverse(suffix)
                    for start in range(0, len(word) - split + 1):
                        if word[start:start+split] != prefix:
                            continue
                        candidate = cyclic_reduce(
                            word[:start] + replacement + word[start+split:]
                        )
                        if len(candidate) < len(word):
                            steps.append({
                                "relator_index": ri,
                                "inverse_variant": inverse_flag,
                                "cyclic_rotation": rotation,
                                "matched_prefix": prefix,
                                "replacement": replacement,
                                "length_before": len(word),
                                "length_after": len(candidate)
                            })
                            word = candidate
                            changed = True
                            break
                    if changed:
                        break
                if changed:
                    break
            if changed:
                break
        if not changed:
            break
    return word, steps


def load_presentation():
    if not PRESENTATION.exists():
        spec = importlib.util.spec_from_file_location("semisimplicial_pi1", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.main()
    data = json.loads(PRESENTATION.read_text(encoding="utf-8"))
    relators = [cyclic_reduce([(name, int(sign)) for name, sign in row["word"]])
                for row in data["relators"]]
    relators = [r for r in relators if r]
    return data, relators


def main():
    presentation_data, relators = load_presentation()
    generators = {row["name"] for row in presentation_data["generators"]}
    target = freely_reduce(TARGET_INITIAL)
    assert all(name in generators for name, _ in target), (
        "Stage 314 target generator absent from current presentation",
        sorted(set(name for name, _ in target) - generators)
    )

    eliminations = []
    max_word_length = 20000
    max_eliminations = 10000
    while len(eliminations) < max_eliminations:
        candidates = []
        for ri, relator in enumerate(relators):
            if not relator:
                continue
            counts = {}
            for name, sign in relator:
                counts[name] = counts.get(name, 0) + 1
            for name, count in counts.items():
                if count == 1:
                    sign = next(sign for g, sign in relator if g == name)
                    expression = solve_for(relator, name, sign)
                    # Prefer short Tietze substitutions; favor generators in target.
                    score = (len(expression), 0 if any(g == name for g, _ in target) else 1,
                             len(relator), name, ri)
                    candidates.append((score, ri, name, sign, expression))
        if not candidates:
            break
        _, ri, name, sign, expression = min(candidates, key=lambda x: x[0])
        new_relators = []
        overflow = False
        for j, relator in enumerate(relators):
            if j == ri:
                continue
            updated = cyclic_reduce(substitute(relator, name, expression))
            if len(updated) > max_word_length:
                overflow = True
                break
            if updated:
                new_relators.append(updated)
        updated_target = freely_reduce(substitute(target, name, expression))
        if overflow or len(updated_target) > max_word_length:
            # Avoid an uncontrolled blow-up; retain the valid current presentation.
            break
        target = updated_target
        relators = new_relators
        generators.remove(name)
        eliminations.append({
            "generator": name,
            "eliminated_from_relator_index": ri,
            "occurrence_sign": sign,
            "substitution_length": len(expression),
            "expression": expression
        })
        if not target:
            break

    target_after_tietze = target[:]
    target, dehn_steps = dehn_reduce(target, relators)
    status = (
        "TARGET_TRIVIAL_BY_CERTIFIED_TIETZE_AND_DEHN_REDUCTIONS"
        if not target else "REDUCTION_INCONCLUSIVE"
    )
    payload = {
        "stage": 318,
        "status": status,
        "presentation_source": "certificados/borromean_semisimplicial_pi1_presentation.json",
        "target_source": "Etapa 314, W_d W_a^{-1}",
        "target_initial": TARGET_INITIAL,
        "target_after_tietze": target_after_tietze,
        "target_residual": target,
        "checks": {
            "initial_generators_present": True,
            "eliminations_are_single_occurrence_tietze_moves": True,
            "eliminations_performed": len(eliminations),
            "remaining_generators": len(generators),
            "remaining_relators": len(relators),
            "remaining_target_length": len(target),
            "dehn_reductions": len(dehn_steps)
        },
        "eliminations": eliminations,
        "dehn_reductions": dehn_steps,
        "remaining_relators": relators,
        "interpretation": (
            "The Stage 314 loop word is trivial in the presented group, as witnessed by the recorded elementary Tietze eliminations and strictly length-decreasing relator substitutions."
            if not target else
            "The chosen elementary Tietze elimination strategy did not reduce the target to the empty word. This is inconclusive and does not prove nontriviality."
        ),
        "limitations": [
            "The presentation is the unmarked semisimplicial presentation; no generator is identified with a named Wirtinger meridian.",
            "A nonempty residual word after this elimination strategy is not a nontriviality certificate.",
            "Any conclusion is relative to the correctness of the semisimplicial presentation certificate and the exact Stage 314 target word."
        ],
        "verifier": "scripts/borromean_stage318_tietze_loop_reduction.py"
    }
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Tietze eliminations:", len(eliminations))
    print("Remaining generators / relators:", len(generators), len(relators))
    print("Residual target length:", len(target))
    print("Stage 318:", status)


if __name__ == "__main__":
    main()
