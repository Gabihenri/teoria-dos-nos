#!/usr/bin/env python3
"""AH.7.400: explicit five-generator Tietze reduction and inverse basis maps."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7400_399", HERE / "verify_stage583cz3ah7_399_global_pants_compression.py"
)
AH399 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH399)


def _reduce(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def _inverse(word):
    return tuple(-x for x in reversed(word))


def _substitute(word, mapping):
    return _reduce(
        letter
        for symbol in word
        for letter in (
            mapping[abs(symbol)] if symbol > 0 else _inverse(mapping[abs(symbol)])
        )
    )


def _compose_map(first, second):
    return {generator: _substitute(image, second) for generator, image in first.items()}


def verify():
    base = AH399.verify()
    relators = [tuple(item["word"]) for item in base["compressed_edge_relators"]]
    if relators != [
        (-1, 3),
        (9, -4, -9, 5),
        (-6, 2),
        (1, -2, 7),
        (10, 3, -4, -10, 8),
    ]:
        raise AssertionError(f"compressed relators changed unexpectedly: {relators}")

    # Five elementary Tietze eliminations.  The remaining generators are
    # (1,2,4,9,10) = (p0_1,p0_2,p1_2,t1,t2).
    # Each eliminated generator is expressed in the surviving alphabet.
    projection = {
        1: (1,),
        2: (2,),
        3: (1,),                 # r0: p1_1 = p0_1
        4: (3,),
        5: (4, 3, -4),           # r1: p2_1 = t1 p1_2 t1^-1
        6: (2,),                 # r2: p2_2 = p0_2
        7: (2, -1),              # r3: p3_1 = p0_2 p0_1^-1
        8: (5, 3, -1, -5),       # r4: p3_2 = t2 p1_2 p0_1^-1 t2^-1
        9: (4,),
        10: (5,),
    }
    reduced_relators = [_substitute(word, projection) for word in relators]
    if any(reduced_relators):
        raise AssertionError(f"some edge relator survives Tietze elimination: {reduced_relators}")

    survivors = (1, 2, 3, 4, 5)
    survivor_images = {
        1: tuple(base["cellular_images_of_compressed_generators"]["p0_1"]),
        2: tuple(base["cellular_images_of_compressed_generators"]["p0_2"]),
        3: tuple(base["cellular_images_of_compressed_generators"]["p1_2"]),
        4: tuple(base["cellular_images_of_compressed_generators"]["t1"]),
        5: tuple(base["cellular_images_of_compressed_generators"]["t2"]),
    }
    # The five surviving generators map to x1,x2,x3,x4^-1,x5.
    expected = {1: (1,), 2: (2,), 3: (3,), 4: (-4,), 5: (5,)}
    if survivor_images != expected:
        raise AssertionError(f"survivor images are not the expected cellular basis: {survivor_images}")

    # Explicit inverse: x1 -> p0_1, x2 -> p0_2, x3 -> p1_2,
    # x4 -> t1^-1, x5 -> t2.
    inverse_to_survivors = {
        1: (1,),
        2: (2,),
        3: (4,),
        4: (-9,),
        5: (10,),
    }
    cellular_to_survivors = {
        1: (1,),
        2: (2,),
        3: (4,),
        4: (-9,),
        5: (10,),
    }
    survivors_to_cellular = survivor_images

    # Verify both compositions on each of the five free generators.
    left_composition = _compose_map(survivors_to_cellular, cellular_to_survivors)
    right_composition = _compose_map(cellular_to_survivors, survivors_to_cellular)
    expected_identity_left = {g: (g,) for g in survivors}
    expected_identity_right = {g: (g,) for g in range(1, 6)}
    if left_composition != expected_identity_left:
        raise AssertionError(f"survivor -> F5 -> survivor is not identity: {left_composition}")
    if right_composition != expected_identity_right:
        raise AssertionError(f"F5 -> survivor -> F5 is not identity: {right_composition}")

    # Also verify that every original compressed generator has the stated
    # image after projection to the five survivors.
    all_generator_images = {}
    for generator in range(1, 11):
        all_generator_images[generator] = _substitute(
            projection[generator], survivors_to_cellular
        )
    expected_all_images = {
        i + 1: tuple(base["cellular_images_of_compressed_generators"][name])
        for i, name in enumerate(base["compressed_generators"])
    }
    if all_generator_images != expected_all_images:
        raise AssertionError(
            f"composed compressed-generator images disagree with AH.399: "
            f"{all_generator_images} != {expected_all_images}"
        )

    return {
        "initial_generators": 10,
        "initial_relators": 5,
        "tietze_eliminations": 5,
        "surviving_generators": [1, 2, 4, 9, 10],
        "surviving_alphabet_indices": list(survivors),
        "surviving_names": ["p0_1", "p0_2", "p1_2", "t1", "t2"],
        "remaining_relators": 0,
        "all_five_relators_reduce_to_identity": True,
        "survivor_images_in_cellular_F5": {str(k): list(v) for k, v in survivor_images.items()},
        "explicit_inverse_F5_to_survivors": {str(k): list(v) for k, v in inverse_to_survivors.items()},
        "both_compositions_identity": True,
        "all_ten_original_generator_images_recovered": True,
        "global_group": "F5",
        "scope": "AH.386 fixed four-pants/five-gluing graph, canonical choices inherited from AH.394",
        "interpretation": (
            "The five edge relators admit five explicit unit Tietze eliminations. "
            "The surviving generators map to x1,x2,x3,x4^-1,x5, a free basis of "
            "the cellular F5. The inverse sends x1,x2,x3,x4,x5 to p0_1,p0_2,"
            "p1_2,t1^-1,t2. Both compositions are the identity."
        ),
    }


if __name__ == "__main__":
    print(verify())
