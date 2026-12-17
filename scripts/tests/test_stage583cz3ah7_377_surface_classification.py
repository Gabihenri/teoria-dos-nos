import importlib.util
from pathlib import Path
import pytest

PATH = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_377_surface_classification.py"
SPEC = importlib.util.spec_from_file_location("ah7377", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def polygon(prefix, n):
    vertices = [f"{prefix}v{i}" for i in range(n)]
    edges = [f"{prefix}e{i}" for i in range(n)]
    return {
        "vertices": vertices,
        "edges": {edges[i]: (vertices[i], vertices[(i + 1) % n]) for i in range(n)},
        "faces": [[(edge, 1) for edge in edges]],
    }


def sphere():
    return {
        "vertices": [f"v{i}" for i in range(4)],
        "edges": {f"e{i}": (f"v{i}", f"v{(i + 1) % 4}") for i in range(4)},
        "faces": [
            [(f"e{i}", 1) for i in range(4)],
            [(f"e{i}", -1) for i in reversed(range(4))],
        ],
    }


def test_disk_is_orientable_genus_zero_with_one_boundary():
    result = M.classify_surface(polygon("d", 4))
    assert result["classification"] == {"type": "orientable", "genus": 0}
    assert result["counts"]["boundary_components"] == 1
    assert result["counts"]["euler_characteristic"] == 1


def test_sphere_is_orientable_genus_zero_closed():
    result = M.classify_surface(sphere())
    assert result["classification"] == {"type": "orientable", "genus": 0}
    assert result["counts"]["boundary_components"] == 0
    assert result["counts"]["euler_characteristic"] == 2


def test_torus_is_orientable_genus_one():
    result = M.classify_surface(M._square_torus())
    assert result["classification"] == {"type": "orientable", "genus": 1}
    assert result["counts"]["euler_characteristic"] == 0


def test_projective_plane_is_nonorientable_crosscap_one():
    result = M.classify_surface(M._projective_plane())
    assert result["classification"] == {"type": "nonorientable", "crosscap_number": 1}
    assert result["orientable"] is False


def test_klein_bottle_is_nonorientable_crosscap_two():
    klein = {
        "vertices": ["v"],
        "edges": {"a": ("v", "v"), "b": ("v", "v")},
        "faces": [[("a", 1), ("b", 1), ("a", -1), ("b", 1)]],
    }
    result = M.classify_surface(klein)
    assert result["classification"] == {"type": "nonorientable", "crosscap_number": 2}


def test_edge_with_three_face_sides_is_rejected():
    data = {
        "vertices": ["u", "v"],
        "edges": {"e": ("u", "v"), "f": ("v", "u")},
        "faces": [
            [("e", 1), ("f", 1)],
            [("e", -1), ("f", -1)],
            [("e", 1), ("f", 1)],
        ],
    }
    with pytest.raises(ValueError, match="expected 1 or 2"):
        M.classify_surface(data)


def test_disconnected_complex_is_rejected():
    data = {
        "vertices": ["a0", "a1", "a2", "b0", "b1", "b2"],
        "edges": {
            "a": ("a0", "a1"), "b": ("a1", "a2"), "c": ("a2", "a0"),
            "d": ("b0", "b1"), "e": ("b1", "b2"), "f": ("b2", "b0"),
        },
        "faces": [
            [("a", 1), ("b", 1), ("c", 1)],
            [("d", 1), ("e", 1), ("f", 1)],
        ],
    }
    with pytest.raises(ValueError, match="not connected"):
        M.classify_surface(data)


def test_nonclosed_face_walk_is_rejected():
    data = polygon("x", 3)
    data["faces"] = [[("xe0", 1), ("xe2", 1), ("xe1", 1)]]
    with pytest.raises(ValueError, match="not a closed edge walk"):
        M.classify_surface(data)


def test_empty_vertex_link_is_rejected():
    data = polygon("x", 3)
    data["vertices"].append("isolated")
    with pytest.raises(ValueError, match="not connected"):
        M.classify_surface(data)
