#!/usr/bin/env python3
"""AH.7.383: compare geometric CW and van Kampen presentations.

Only elementary Tietze eliminations are implemented: a generator occurring
exactly once with exponent +/-1 in a relator can be eliminated by substitution.
No general presentation-equivalence or word-problem solver is claimed.
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(filename, name):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AH381 = _load("verify_stage583cz3ah7_381_fundamental_group_presentations.py", "ah7383_381")
AH382 = _load("verify_stage583cz3ah7_382_van_kampen_pushout.py", "ah7383_382")
AH379 = AH381.AH379


def _reduce(word):
    out = []
    for g, e in word:
        if not e:
            continue
        if out and out[-1][0] == g:
            total = out[-1][1] + e
            out.pop()
            if total:
                out.append((g, total))
        else:
            out.append((g, e))
    return out


def _inverse(word):
    return [(g, -e) for g, e in reversed(word)]


def _substitute(word, generator, replacement):
    out = []
    for g, exponent in word:
        if g == generator:
            out.extend(replacement if exponent == 1 else _inverse(replacement))
        else:
            out.append((g, exponent))
    return _reduce(out)


def _eliminate_once(generators, relators):
    for ri, relator in enumerate(relators):
        word = relator["word"]
        for pos, (generator, exponent) in enumerate(word):
            if exponent not in (-1, 1):
                continue
            occurrences = sum(1 for g, _ in word if g == generator)
            if occurrences != 1:
                continue
            before, after = word[:pos], word[pos + 1:]
            if exponent == 1:
                replacement = _reduce(_inverse(before) + _inverse(after))
            else:
                replacement = _reduce(after + before)
            remaining = []
            for j, other in enumerate(relators):
                if j != ri:
                    remaining.append({
                        **other,
                        "word": _substitute(other["word"], generator, replacement),
                    })
            return (
                [g for g in generators if g != generator],
                remaining,
                {"generator": generator, "defining_relator": word,
                 "replacement": replacement},
            )
    return None


def tietze_eliminate_units(presentation):
    """Apply valid unit-occurrence eliminations until none remains."""
    generators = list(presentation["generators"])
    relators = [dict(r, word=list(r["word"])) for r in presentation["relators"]]
    steps = []
    while True:
        result = _eliminate_once(generators, relators)
        if result is None:
            break
        generators, relators, step = result
        steps.append(step)
    return {"generators": generators, "relators": relators, "eliminations": steps}


def _abelianized_rank(presentation):
    generators = presentation["generators"]
    rows = []
    for relator in presentation["relators"]:
        row = [0] * len(generators)
        for g, exponent in relator["word"]:
            row[generators.index(g)] += exponent
        rows.append(row)
    return len(generators) - AH381._matrix_rank(rows, len(generators))


def _canonical_cyclic_word(word):
    word = _reduce(word)
    if not word:
        return ()
    variants = []
    for candidate in (word, _inverse(word)):
        for i in range(len(candidate)):
            rotated = candidate[i:] + candidate[:i]
            variants.append(tuple(rotated))
    return min(variants, key=repr)


def _canonical_signature(presentation):
    normalized = {
        "generators": [
            item["id"] if isinstance(item, dict) else item
            for item in presentation["generators"]
        ],
        "relators": presentation["relators"],
    }
    reduced = tietze_eliminate_units(normalized)
    names = {g: f"x{i}" for i, g in enumerate(sorted(reduced["generators"]))}
    relators = []
    for item in reduced["relators"]:
        word = [(names[g], e) for g, e in item["word"]]
        canonical = _canonical_cyclic_word(word)
        if canonical:
            relators.append(canonical)
    return {
        "generator_count": len(reduced["generators"]),
        "relator_count": len(relators),
        "relators": sorted(relators, key=repr),
        "abelianized_rank": _abelianized_rank(reduced),
        "eliminations": len(reduced["eliminations"]),
    }


def compare_single_boundary_gluing(left, right, boundary_pair=(0, 0), offset=0):
    """Compare quotient-CW and van Kampen presentations for one boundary circle."""
    quotient = AH379.quotient_surface_complex(left, right, [boundary_pair], [offset])
    geometric = AH381.cellular_fundamental_group(quotient["complex"])
    algebraic = AH382.van_kampen_pushout(left, right, [boundary_pair], [-1])
    geom_sig = _canonical_signature(geometric)
    alg_sig = _canonical_signature(algebraic)
    return {
        "geometric": geom_sig,
        "van_kampen": alg_sig,
        "same_reduced_signature": (
            geom_sig["generator_count"] == alg_sig["generator_count"]
            and geom_sig["relator_count"] == alg_sig["relator_count"]
            and geom_sig["relators"] == alg_sig["relators"]
            and geom_sig["abelianized_rank"] == alg_sig["abelianized_rank"]
        ),
        "surface_classification": quotient["classification"]["classification"],
        "euler_characteristic": quotient["euler_after_gluing"],
    }


def verify():
    examples = {
        "disk_plus_disk": (
            AH379._polygon("gdl", 4), AH379._polygon("gdr", 4), 0
        ),
        "annulus_plus_disk": (
            AH379._annulus("gan"), AH379._polygon("gcap", 4), 0
        ),
        "annulus_plus_annulus_one_boundary": (
            AH379._annulus("gaa"), AH379._annulus("gab"), 0
        ),
    }
    results = {}
    for name, (left, right, boundary_index) in examples.items():
        result = compare_single_boundary_gluing(left, right, (boundary_index, boundary_index))
        assert result["same_reduced_signature"], (name, result)
        results[name] = result
    return {
        "comparisons": results,
        "status": "geometric and algebraic presentations have matching elementary-Tietze reduced signatures",
        "scope": "three finite fixtures; single connected boundary-circle intersection; no general equivalence algorithm",
    }


if __name__ == "__main__":
    print(verify())
