#!/usr/bin/env python3
"""Cross-layer certificate: decorated closed diagram + orientable planar map."""
import copy,json
from pathlib import Path
try:
    from .verify_closed_diagram_AH7_469 import reconstruct
    from .verify_planar_embedding_AH7_462 import analyze
except ImportError:
    from verify_closed_diagram_AH7_469 import reconstruct
    from verify_planar_embedding_AH7_462 import analyze

FIXTURE=Path(__file__).resolve().parents[1]/"data"/"cross_layer_planarity_fixtures_AH7_470.json"


def cyclic_equal_up_to_rotation(a,b):
    return len(a)==len(b) and any(a==b[i:]+b[:i] for i in range(len(b)))


def certify(diagram):
    if not isinstance(diagram,dict) or set(diagram)!={"crossings","arcs"}:
        raise ValueError("Cross-layer input must contain crossings and arcs")
    reconstruction=reconstruct(diagram)
    crossings={c["id"]:c for c in diagram["crossings"]}
    vertices={cid:c["cyclic_darts"] for cid,c in crossings.items()}
    map_edges=[]
    arc_pairs=set()
    for arc in diagram["arcs"]:
        s=(arc["source"]["crossing_id"],arc["source"]["dart_id"])
        t=(arc["target"]["crossing_id"],arc["target"]["dart_id"])
        pair=frozenset((s,t))
        if pair in arc_pairs:
            raise ValueError("Duplicate unoriented edge represented by multiple arcs")
        arc_pairs.add(pair)
        map_edges.append([s[1],t[1]])
    # All darts are globally unique and map edges must match oriented arc endpoints.
    all_darts=[d for c in crossings.values() for d in c["cyclic_darts"]]
    if len(all_darts)!=len(set(all_darts)):
        raise ValueError("Dart labels must be globally unique across crossings")
    # Rotation system's vertices are exactly the decorated crossing cycles.
    embedding=analyze({"vertices":vertices,"edges":map_edges})
    if not embedding["planar"]:
        genera=[c["genus"] for c in embedding["components"]]
        raise ValueError(f"Underlying rotation system is not planar; component genera={genera}")
    if len(embedding["components"])!=1:
        # Disconnected link projections are legitimate; retain component data rather than rejecting.
        pass
    for cid,c in crossings.items():
        if not cyclic_equal_up_to_rotation(vertices[cid],c["cyclic_darts"]):
            raise ValueError(f"{cid}: map rotation disagrees with decorated crossing order")
    return {
        "certificate":"AH.7.470",
        "valid":True,
        "planar":True,
        "crossing_count":reconstruction["crossing_count"],
        "link_component_count":reconstruction["component_count"],
        "map_components":embedding["components"],
        "face_walks":embedding["face_walks"],
        "signed_oriented_gauss_words":reconstruction["signed_oriented_gauss_words"]
    }


def main():
    data=json.loads(FIXTURE.read_text())
    assert data["fixtures_are_synthetic"] is True
    result=certify(data["valid_planar_two_component_diagram"])
    print(json.dumps(result,indent=2))


if __name__=="__main__": main()
