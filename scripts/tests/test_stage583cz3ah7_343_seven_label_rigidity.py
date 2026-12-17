import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_343_seven_label_rigidity.py"
SPEC = importlib.util.spec_from_file_location("ah7343_rigidity", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.fixture(scope="module")
def result():
    return MODULE.verify()


def test_full_cube_classification(result):
    assert result["enumerated_configurations"] == 2744
    assert result["seven_nonempty_distinct_label_configurations"] == 6


def test_rigidity_up_to_coordinate_permutation(result):
    assert result["unique_missing_vertex"] == 7
    assert result["blocker_families"] == [
        [1, 2, 4], [1, 4, 2], [2, 1, 4],
        [2, 4, 1], [4, 1, 2], [4, 2, 1],
    ]


def test_canonical_labels_are_all_nonempty_subsets(result):
    assert result["canonical_label_map"] == {
        0: 7, 1: 6, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1
    }


def test_essential_graph_is_punctured_three_cube(result):
    assert result["essential_graph_edge_count"] == 9
    assert result["essential_graph_degree_sequence"] == [2, 2, 2, 3, 3, 3, 3]
