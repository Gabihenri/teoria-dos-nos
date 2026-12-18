#!/usr/bin/env python3
"""Verify the figure-observability ledger without promoting external data."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "g2_l3_figure_observability_L3.json"


def load_data(path=DATA):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def verify(data=None):
    data = load_data() if data is None else data
    layout = data["figure_layout"]
    panels = layout["renderings"]
    if len(panels) != 6 or layout["rows"] * layout["columns"] != 6:
        raise AssertionError("the source plate must be recorded as six renderings in a 3x2 layout")
    if [p["panel"] for p in panels] != ["P1", "P2", "P3", "P4", "P5", "P6"]:
        raise AssertionError("panel order must remain stable")
    roles = [p["role"] for p in panels]
    expected = [
        "initial_state", "after_two_R3", "repeated_input_for_two_R1",
        "after_two_R1", "repeated_input_for_R2", "after_R2"
    ]
    if roles != expected:
        raise AssertionError("panel role sequence disagrees with source layout")
    if layout["state_count"] != 4 or layout["unique_states"] != ["P1", "P2", "P4", "P6"]:
        raise AssertionError("four unique stages must be distinguished from six renderings")
    if layout["repeated_transition_inputs"] != ["P3", "P5"]:
        raise AssertionError("the repeated input panels must be recorded")
    obs = data["direct_visual_observations"]
    if obs["external_strands"]["count"] != 2 or obs["external_strands"]["arrow_direction_in_image"] != ["up", "up"]:
        raise AssertionError("two upward-directed external strands expected")
    external = data["external_transcription_comparison"]
    if external["independent_visual_confirmation"] is not False:
        raise AssertionError("external transcription cannot be promoted to independent visual confirmation")
    status = data["epistemic_status"]
    for key in ("global_shadow_reconstructed", "crossing_incidence_certified", "pd_code_certified", "relative_boundary_isotopy_certified"):
        if status[key] is not False:
            raise AssertionError(f"{key} must remain uncertified at this stage")
    return {
        "renderings": 6,
        "unique_states": 4,
        "repeated_panels": ["P3", "P5"],
        "global_shadow_certified": False,
        "external_port_map_independently_confirmed": False,
        "status": "source-figure observability audit only"
    }


if __name__ == "__main__":
    print(verify())
