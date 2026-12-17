import importlib.util
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ah7371_for_372", ROOT / "verify_stage583cz3ah7_371_common_boundary_subdivision.py"
)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def annulus(prefix):
    outer = [f"{prefix}o{i}" for i in range(4)]
    inner = [f"{prefix}i{i}" for i in range(4)]
    edges = {}
    for i in range(4):
        edges[f"{prefix}oE{i}"] = (outer[i], outer[(i + 1) % 4])
        edges[f"{prefix}iE{i}"] = (inner[i], inner[(i + 1) % 4])
        edges[f"{prefix}sE{i}"] = (outer[i], inner[i])
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        faces.append([
            (f"{prefix}oE{i}", 1),
            (f"{prefix}sE{j}", 1),
            (f"{prefix}iE{i}", -1),
            (f"{prefix}sE{i}", -1),
        ])
    return {
        "vertices": outer + inner,
        "edges": edges,
        "faces": faces,
        "boundary_cycles": [
            [(f"{prefix}oE{i}", 1) for i in range(4)],
            [(f"{prefix}iE{i}", -1) for i in (3, 2, 1, 0)],
        ],
    }


@pytest.mark.parametrize("target", [12, 24, 36, 60])
def test_disk_gluings_have_invariant_topology_under_common_refinement(target):
    a, b = M.square_disk("a"), M.triangle_disk("b")
    result = M.glue_with_common_subdivision(
        a, a["boundary_cycles"][0], b, b["boundary_cycles"][0],
        target_length=target,
    )
    assert result["common_subdivision_length"] == target
    assert result["vertices"] == target
    assert result["edges"] == target
    assert result["faces"] == 2
    assert result["boundary_components"] == 0
    assert result["euler_characteristic"] == 2
    assert result["genus"] == 0


@pytest.mark.parametrize("target", [12, 24, 36, 60])
def test_annulus_disk_gluing_preserves_genus_and_remaining_boundary(target):
    a, b = annulus("a"), M.triangle_disk("b")
    result = M.glue_with_common_subdivision(
        a, a["boundary_cycles"][0], b, b["boundary_cycles"][0],
        target_length=target,
    )
    assert result["common_subdivision_length"] == target
    assert result["boundary_components"] == 1
    assert len(result["remaining_boundary_cycles"]) == 1
    assert result["euler_characteristic"] == 1
    assert result["genus"] == 0


def test_minimal_lcm_remains_the_default():
    a, b = M.square_disk("a"), M.triangle_disk("b")
    result = M.glue_with_common_subdivision(
        a, a["boundary_cycles"][0], b, b["boundary_cycles"][0]
    )
    assert result["common_subdivision_length"] == 12


@pytest.mark.parametrize("target", [4, 8, 10, 13, 18, 0, -12])
def test_non_common_or_too_small_targets_are_rejected(target):
    a, b = M.square_disk("a"), M.triangle_disk("b")
    with pytest.raises(ValueError, match="common multiple"):
        M.common_boundary_subdivision(
            a, a["boundary_cycles"][0], b, b["boundary_cycles"][0],
            target_length=target,
        )
