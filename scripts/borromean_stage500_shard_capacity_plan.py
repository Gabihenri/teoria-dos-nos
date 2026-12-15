#!/usr/bin/env python3
"""Stage 500: deterministic resource and partition plan for the remaining Stage486 shards."""
from __future__ import annotations
import argparse, json, hashlib
from pathlib import Path
from borromean_stage480_one_step_braid_rewrites import canonical_conjugators

def representative_digest(words):
    encoded=json.dumps([[list(letter) for letter in word] for word in words],separators=(',',':'),ensure_ascii=True).encode('utf-8')
    return hashlib.sha256(encoded).hexdigest()

OBSERVED = [
    {"shard":0,"roots":8,"profile_evaluations":116864,"elapsed_seconds":147.282,"max_rss_kb":None,"source_run":49582020030},
    {"shard":1,"roots":8,"profile_evaluations":119752,"elapsed_seconds":123.538,"max_rss_kb":72796,"source_run":49583713227},
]

def build_plan():
    raw, representatives = canonical_conjugators(4,4)
    shards=[]
    for shard in range(64):
        words=[w for i,w in enumerate(representatives) if i%64==shard]
        shards.append({
            "shard_index":shard,"shard_count":64,"root_count":len(words),
            "representative_sha256":representative_digest(words),
            "already_independently_audited":shard in (0,1),
            "recommended_batch":None if shard in (0,1) else ((shard-2)//4)+1
        })
    assert raw==1555 and len(representatives)==469
    assert sum(x["root_count"] for x in shards)==469
    assert [x["root_count"] for x in shards].count(8)==21
    assert [x["root_count"] for x in shards].count(7)==43
    assert len({x["representative_sha256"] for x in shards})==64
    remaining=[x for x in shards if not x["already_independently_audited"]]
    avg=sum(x["elapsed_seconds"] for x in OBSERVED)/len(OBSERVED)
    max_obs=max(x["elapsed_seconds"] for x in OBSERVED)
    estimate={
        "remaining_shards":62,
        "observed_runs":OBSERVED,
        "observed_elapsed_seconds_min":min(x["elapsed_seconds"] for x in OBSERVED),
        "observed_elapsed_seconds_max":max_obs,
        "observed_elapsed_seconds_mean":round(avg,3),
        "linear_cpu_time_estimate_seconds":round(avg*len(remaining),1),
        "linear_cpu_time_estimate_hours":round(avg*len(remaining)/3600,3),
        "conservative_at_observed_max_hours":round(max_obs*len(remaining)/3600,3),
        "ideal_wall_time_hours_at_parallelism_8":round(avg*len(remaining)/8/3600,3),
        "caveat":"Only two eight-root shards have measured end-to-end times. These are planning estimates, not a performance guarantee; memory is measured for only shard 1."
    }
    return {
        "stage":500,"status":"deterministic_partition_and_capacity_plan",
        "source":{"repository":"Gabihenri/teoria-dos-nos","branch":"stage486-four-strand-depth-two-pilot","source_script":"scripts/borromean_stage486_artin_presentation_four_strands_depth_two.py"},
        "search_parameters":{"strands":4,"raw_words_length_at_most_4":raw,"distinct_braid_elements":len(representatives),"shard_count":64,"bfs_depth":2,"maximum_intermediate_word_length":8},
        "partition":{"method":"round-robin shortlex representatives by index modulo 64","root_count_distribution":{"8_roots":21,"7_roots":43},"all_469_roots_partitioned_exactly_once":True,"all_64_shard_hashes_distinct":True},
        "shards":shards,
        "capacity_estimate":estimate,
        "rollout":{"first_batch":[2,3,4,5],"next_batches":"Four shards per batch; evaluate runtime and memory after the first batch before expanding.","parallelism_initial":4,"per_job_timeout_minutes":15,"upload_each_shard_artifact":True,"stop_if_any_shard_misses_digest_or_exact_polynomial_checks":True},
        "interpretation":"The plan fixes shard identity and resource expectations only. It does not execute shards 2-63 or claim their results."
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=Path("/tmp/borromean_stage500_capacity_plan.json"))
    a=p.parse_args()
    payload=build_plan()
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(payload,indent=2,ensure_ascii=False,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({"stage":500,"roots":469,"shards":64,"distribution":payload["partition"]["root_count_distribution"],"remaining":62,"cpu_hours_estimate":payload["capacity_estimate"]["linear_cpu_time_estimate_hours"],"first_batch":[2,3,4,5]},ensure_ascii=False))
if __name__=="__main__":main()
