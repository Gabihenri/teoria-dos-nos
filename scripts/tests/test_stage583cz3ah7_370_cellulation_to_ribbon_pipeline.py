import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7370", ROOT / "verify_stage583cz3ah7_370_cellulation_to_ribbon_pipeline.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def test_pipeline_covers_all_polygon_sizes_and_offsets():
    result = M.verify()
    assert result["gluing_reconstruction_cases"] == sum(range(3, 9))


@pytest.mark.parametrize("n", range(3, 9))
@pytest.mark.parametrize("offset_mode", ["zero", "last"])
def test_each_polygon_size_reconstructs_sphere(n, offset_mode):
    a, b = M.polygon_disk("A", n), M.polygon_disk("B", n)
    offset = 0 if offset_mode == "zero" else n - 1
    result = M.glue_and_reconstruct(
        a, b, a["boundary_cycles"][0], b["boundary_cycles"][0], offset
    )
    assert result["cellulation"] == {
        "vertices": n,
        "edges": n,
        "faces": 2,
        "boundary_components": 0,
        "euler_characteristic": 2,
    }
    assert result["ribbon"]["genus"] == 0
    assert result["ribbon"]["components"] == 1
    assert result["ribbon"]["alpha_darts"] == 2 * n


def test_alpha_is_fixed_point_free_involution():
    a, b = M.polygon_disk("A", 5), M.polygon_disk("B", 5)
    result = M.glue_and_reconstruct(
        a, b, a["boundary_cycles"][0], b["boundary_cycles"][0], 2
    )
    alpha = result["permutations"]["alpha"]
    assert all(alpha[d] != d and alpha[alpha[d]] == d for d in alpha)


def test_sigma_is_a_permutation_and_has_one_cycle_per_vertex():
    a, b = M.polygon_disk("A", 6), M.polygon_disk("B", 6)
    result = M.glue_and_reconstruct(
        a, b, a["boundary_cycles"][0], b["boundary_cycles"][0], 4
    )
    sigma = result["permutations"]["sigma"]
    assert set(sigma.values()) == set(sigma)
    assert result["ribbon"]["sigma_cycles"] == 6


def test_nonmatching_boundary_subdivisions_are_rejected():
    a, b = M.polygon_disk("A", 4), M.polygon_disk("B", 3)
    with pytest.raises(ValueError, match="common subdivision"):
        M.glue_and_reconstruct(
            a, b, a["boundary_cycles"][0], b["boundary_cycles"][0]
        )


def test_pipeline_does_not_silently_accept_multiple_boundary_components():
    a, b = M.polygon_disk("A", 4), M.polygon_disk("B", 4)
    a["boundary_cycles"].append(list(a["boundary_cycles"][0]))
    with pytest.raises(ValueError, match="exactly one boundary"):
        M.glue_and_reconstruct(
            a, b, a["boundary_cycles"][0], b["boundary_cycles"][0]
        )


def test_ribbon_boundary_cycles_agree_with_closed_faces():
    a, b = M.polygon_disk("A", 7), M.polygon_disk("B", 7)
    result = M.glue_and_reconstruct(
        a, b, a["boundary_cycles"][0], b["boundary_cycles"][0], 3
    )
    assert result["ribbon"]["face_cycles"] == 2
    assert result["ribbon"]["ribbon_boundary_cycles"] == 2
    assert result["ribbon"]["face_cycles"] == result["ribbon"]["ribbon_boundary_cycles"]
