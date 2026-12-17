import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_324_six_label_posets.py"
SPEC = importlib.util.spec_from_file_location("ah7324_posets", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_all_seven_six_label_subsets_are_connected():
    rows = MODULE.classify()
    assert len(rows) == 7
    assert all(row["connected"] for row in rows)


def test_omitting_top_gives_six_cycle():
    row = next(row for row in MODULE.classify() if row["omitted"] == 7)
    assert row["edge_count"] == 6
    assert set(row["degrees"].values()) == {2}


def test_omitting_any_proper_label_leaves_universal_top():
    for row in MODULE.classify():
        if row["omitted"] != 7:
            assert row["edge_count"] == 9
            assert row["degrees"][7] == 5


def test_exact_classification_summary():
    result = MODULE.verify()
    assert result["six_subsets_examined"] == 7
    assert result["all_comparability_graphs_connected"]
