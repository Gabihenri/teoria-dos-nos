#!/usr/bin/env python3
"""Validate a source-observability ledger without pretending it is a PD code."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "carmi_cohen_g2_source_figure_observability_L3.json"


def validate(data):
    assert data["source"]["arxiv"] == "2606.22410v1"
    panels = data["page46_panels"]
    assert [p["id"] for p in panels] == ["P1", "P2", "P3", "P4", "P5", "P6"]
    assert data["visual_conclusions"]["distinct_panel_states"] == 4
    assert data["visual_conclusions"]["repeated_transition_inputs"] == [
        "P3 repeats P2", "P5 repeats P4"
    ]
    assert data["visual_conclusions"]["source_figure_independently_transcribed_as_PD"] is False
    assert data["visual_conclusions"]["planarity_certificate"] is False
    assert data["visual_conclusions"]["over_under_readable_as_machine_data"] is False
    for panel in panels:
        x, y, w, h = panel["region"]
        assert 0 <= x < 1 and 0 <= y < 1 and 0 < w <= 1 and 0 < h <= 1
        assert x + w <= 1.01 and y + h <= 1.01
        assert panel["crossing_ids_assigned"] is False
    patch = data["page45_local_R3_patch"]
    assert patch["clockwise_label_order_in_image"] == ["2", "3", "4", "1"]
    assert patch["counterclockwise_label_order_in_image"] == ["2", "1", "4", "3"]
    assert set(patch["not_inferred"]) == {
        "strand pairings at the ports", "crossing over-under data", "crossing signs",
        "global crossing identities", "global cyclic orders",
    }


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    validate(data)
    print("G2 source observability ledger: valid (6 panels, 4 states; no PD claim)")


if __name__ == "__main__":
    main()
