#!/usr/bin/env python3
"""Validate the evidence boundaries of the AH.7.459 source provenance audit."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "g2_source_provenance_AH7_459.json"


def validate(d):
    p = d["primary_work"]
    assert p["identifier"] == "arXiv:2606.22410v1"
    assert p["relevant_location"].startswith("Proposition 5.12")
    src = d["source_package_audit"]
    assert src["source_archive_inventory"] == "unknown"
    assert src["tex_file_names"] == []
    assert src["figure_file_names"] == []
    assert src["vector_asset_found"] is False
    assert src["author_confirmation_obtained"] is False
    assert "not evidence" in src["interpretation"]
    facts = d["primary_full_text_observations"]["explicit_textual_facts"]
    assert len(facts) >= 5
    minimum = d["minimum_data_needed_for_independent_reconstruction"]
    assert len(minimum) >= 8
    decision = d["decision"]
    assert decision["source_package_obtained"] is False
    assert decision["figure_to_external_pd_correspondence"] == "unresolved"
    assert decision["barnett_objection"] == "neither confirmed nor refuted by this audit"


def main():
    validate(json.loads(DATA.read_text(encoding="utf-8")))
    print("AH.7.459 provenance audit valid; no source archive or figure-to-PD claim.")


if __name__ == "__main__":
    main()
