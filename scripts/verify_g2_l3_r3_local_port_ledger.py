#!/usr/bin/env python3
"""Validate only the visually observed boundary order in the local G2 R3 patch.

This does not infer a global shadow, strand pairing, over/under data, or PD code.
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "g2_l3_r3_local_port_ledger.json"


def load_data(path=DATA):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def verify(data=None):
    data = load_data() if data is None else data
    ports = data["local_disk_ports"]
    labels = [port["label"] for port in ports]
    if set(labels) != {"1", "2", "3", "4"} or len(labels) != 4:
        raise AssertionError("local R3 disk must have four distinct numbered ports")
    order = data["cyclic_order"]
    clockwise = order["clockwise_in_image"]
    if clockwise != ["2", "3", "4", "1"]:
        raise AssertionError("clockwise image boundary order must be 2,3,4,1")
    if order["counterclockwise_in_image"] != [clockwise[0], *reversed(clockwise[1:])]:
        raise AssertionError("counterclockwise order must reverse clockwise order")
    patch = data["r3_patch"]
    if patch["crossings_before"] != 3 or patch["crossings_after"] != 3:
        raise AssertionError("R3 patch must have three crossings on each side")
    if patch["crossing_count_delta"] != 0:
        raise AssertionError("R3 preserves crossing count")
    if patch["strand_pairing_transcribed"] or patch["over_under_transcribed"] or patch["crossing_signs_transcribed"]:
        raise AssertionError("unresolved local crossing data must not be marked transcribed")
    global_data = data["global_L3_shadow"]
    if global_data["crossing_count_expected"] != 7:
        raise AssertionError("L=3 machine has seven crossings")
    if any(global_data[key] for key in (
        "coordinates_assigned", "incidence_assigned", "port_connectivity_assigned",
        "over_under_assigned", "pd_code_assigned"
    )):
        raise AssertionError("local port-order audit cannot certify the global shadow")
    return {
        "local_ports": clockwise,
        "local_R3_crossings": [3, 3],
        "crossing_count_delta": 0,
        "global_shadow_reconstructed": False,
        "pd_code_assigned": False,
        "status": "local visual boundary-order audit only"
    }


if __name__ == "__main__":
    print(verify())
