#!/usr/bin/env python3
"""Independent row-support census for the audited Stage 583-CC sparse system."""
import collections, gzip, hashlib, json, sys
from pathlib import Path

source = Path(sys.argv[1])
raw = source.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215"
data = gzip.decompress(raw)
assert hashlib.sha256(data).hexdigest() == "eb071d35f21214b5fc0200b352e4b5636526091db13acf12854640e9fc6c3eb2"
combined, by_op = collections.Counter(), {"x": collections.Counter(), "y": collections.Counter()}
rhs = collections.Counter()\nempty_support_rhs = collections.Counter()\nnonempty_support_rhs = collections.Counter()
rows = nnz = 0
for line in data.splitlines():
    d = json.loads(line)
    assert d["row_id"] == rows
    assert d["field"] == "F5" and d["operator"] in by_op
    pairs = d["coefficients"]
    ids = [x[0] for x in pairs]
    assert ids == sorted(set(ids))
    assert all(0 <= k < 791676 and 1 <= v <= 4 for k, v in pairs)
    degree = len(pairs)
    combined[degree] += 1
    by_op[d["operator"]][degree] += 1
    rhs[d["operator"]] += bool(d["rhs"])\n    if degree == 0:\n        empty_support_rhs[d["operator"]] += bool(d["rhs"])\n    else:\n        nonempty_support_rhs[d["operator"]] += bool(d["rhs"])
    nnz += degree
    rows += 1
assert rows == 1629156 and nnz == 2984225
assert rhs == {"x": 310, "y": 741}\nassert empty_support_rhs == {"x": 0, "y": 0}\nassert nonempty_support_rhs == {"x": 310, "y": 741}
assert combined[0] == 602382 and combined[2] == 901868
assert max(combined) == 56
assert sum(v for k,v in combined.items() if k > 0) == 1026774
assert by_op["x"][0] == 300955 and by_op["y"][0] == 301427
out = {
 "stage":"583-CZ.3-AE-row-support-census",
 "status":"passed",
 "source_sha256_compressed":hashlib.sha256(raw).hexdigest(),
 "source_sha256_uncompressed":hashlib.sha256(data).hexdigest(),
 "rows":rows,"nonzero_coefficients":nnz,
 "rows_with_empty_coefficient_support":combined[0],
 "rows_with_nonempty_support":rows-combined[0],
 "row_support_size_histogram":dict(sorted(combined.items())),
 "per_operator_support_size_histogram":{k:dict(sorted(v.items())) for k,v in by_op.items()},
 "nonzero_rhs_rows_by_operator":dict(rhs),\n "empty_support_rows_with_nonzero_rhs_by_operator":dict(empty_support_rhs),\n "nonempty_support_rows_with_nonzero_rhs_by_operator":dict(nonempty_support_rhs),
 "maximum_row_support":max(combined),
 "scope_limit":"Audits the exported, already combined coefficients. It does not separate the two algebraic summands before their F5 addition and therefore does not count cancellations between them."
}
print(json.dumps(out,sort_keys=True))
