import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_296_m5_collision_energy.py"
spec = importlib.util.spec_from_file_location("collision_energy", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_exact_collision_energy_census_and_fibre_inequality():
    totals, by_mu, joint, equality, violations, global_min = module.census()
    assert totals == 246239
    assert len(violations) == 0
    assert equality == 20
    assert global_min[0] == 24
    assert sum(joint.values()) == totals
    assert by_mu[16] == [315, 24, 136]
    assert by_mu[15] == [240, 59, 98]

def test_collision_energy_identity_for_sample_families():
    for family in [(1, 2, 3, 7, 27), (1, 1, 1, 7, 27), (3, 3, 5, 9, 17)]:
        mu, deficit, energy, largest = module.fibre_statistics(family)
        assert deficit == 32 - mu
        assert 2 * energy >= 3 * deficit
