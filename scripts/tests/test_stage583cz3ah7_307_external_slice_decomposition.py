import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_307_external_slice_decomposition.py"
SPEC = importlib.util.spec_from_file_location("ah7307_slice", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_single_external_cover_splits_all_representations_in_one_slice():
    g = (1, 2, 3, 13, 21)
    f = MODULE.fibres(g)
    # Y=13 has the double representatives 8 and 9.
    reps = f[13]
    assert len(reps) == 2
    diff = reps[0] ^ reps[1]
    i = diff.bit_length() - 1
    s = reps[0] & ~(1 << i)
    pieces = MODULE.cover_decomposition(g, 13, s, i, 29)
    assert len(pieces) == 1
    assert sum(q for _, q in pieces) == len(f[29])


def test_each_external_slice_has_at_least_two_internal_covers():
    g = (1, 2, 3, 13, 21)
    f = MODULE.fibres(g)
    for y, reps in f.items():
        if len(reps) != 2:
            continue
        diff = reps[0] ^ reps[1]
        i = diff.bit_length() - 1
        s = reps[0] & ~(1 << i)
        for z in f:
            if y & z == y:
                pieces = MODULE.cover_decomposition(g, y, s, i, z)
                assert pieces
                assert all(q >= 2 for _, q in pieces)
                assert sum(q for _, q in pieces) == len(f[z])


def test_decomposition_rejects_no_cover_case_by_empty_result():
    g = (1, 2, 3, 13, 21)
    assert MODULE.cover_decomposition(g, 13, 8, 0, 0) == []
