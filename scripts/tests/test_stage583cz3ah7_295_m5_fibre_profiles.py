import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "verify_stage583cz3ah7_295_m5_fibre_profiles.py"
spec = importlib.util.spec_from_file_location("fibre_profiles", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_extremal_fibre_profile_partition():
    totals, mu_hist, profiles, examples = module.census()
    assert totals["families_with_c4"] == 246239
    assert mu_hist[16] == 315
    assert profiles == {
        (15, 1, 17): 65,
        (14, 2, 9): 140,
        (12, 4, 5): 90,
        (8, 8, 3): 20,
    }
    assert sum(profiles.values()) == 315

def test_each_profile_representative_reconstructs():
    _, _, profiles, examples = module.census()
    for profile, family in examples.items():
        assert module.has_c4(family)
        assert module.fibre_profile(family) == (16, *profile)
