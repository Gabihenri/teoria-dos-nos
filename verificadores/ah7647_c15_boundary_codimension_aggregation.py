#!/usr/bin/env python3
"""AH.7.647-C15: aggregate the AH.646 partition by boundary codimension."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
with redirect_stdout(StringIO()):
    data=runpy.run_path(str(ROOT/"verificadores/ah7646_c15_boundary_signature_gap_partition.py"))
hist=data["hist"]
by_codim={}
for (signature,sign),count in hist.items():
    codim=len(signature)
    row=by_codim.setdefault(codim,{"positive":0,"equal":0,"negative":0,"vertices":0,"signatures":set()})
    row[sign]+=count
    row["vertices"]+=count
    row["signatures"].add(signature)
print("Boundary codimension | signatures | positive | equal | negative | vertices")
for codim in range(5):
    row=by_codim.get(codim,{"positive":0,"equal":0,"negative":0,"vertices":0,"signatures":set()})
    print(codim,"|",len(row["signatures"]),"|",row["positive"],"|",row["equal"],"|",row["negative"],"|",row["vertices"])
totals={s:sum(row[s] for row in by_codim.values()) for s in ("positive","equal","negative")}
assert sum(row["vertices"] for row in by_codim.values())==67
assert totals=={"positive":57,"equal":9,"negative":1}
assert sum(len(row["signatures"]) for row in by_codim.values())==47
assert set(by_codim).issubset(set(range(5)))
print("Global totals:",totals)
print("Distinct signatures by codimension:",sum(len(row["signatures"]) for row in by_codim.values()))
print("PASS: codimension aggregation reconciles the AH.646 disjoint partition.")
print("Scope: finite common rank-four vertices only; no complete face-poset or global topology claim.")
