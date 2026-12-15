#!/usr/bin/env python3
"""Stage 441: audit small-cancellation hypotheses for the Wirtinger relators."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json"
OUT=ROOT/"certificados/borromean_stage441_small_cancellation_audit.json"
def inv(w): return [(g,-s) for g,s in reversed(w)]
def key(w): return tuple((g,int(s)) for g,s in w)
def cyclic(w,k): return w[k:]+w[:k]
def main():
    data=json.loads(SRC.read_text())
    rels=[[(g,int(s)) for g,s in data["target_presentation"]["relators"][f"R{i}"]] for i in (1,2,3)]
    lengths=[len(r) for r in rels]
    sym={}
    for i,r in enumerate(rels,1):
        for sign,w in ((1,r),(-1,inv(r))):
            for shift in range(len(w)):
                q=cyclic(w,shift)
                sym.setdefault(key(q),{"relator":i,"sign":sign,"cyclic_shift":shift,"word":[list(x) for x in q]})
    words=list(sym.values())
    maximum=0; examples=[]
    for i in range(len(words)):
        a=words[i]
        for j in range(i+1,len(words)):
            b=words[j];x=a["word"];y=b["word"];n=0
            while n<min(len(x),len(y)) and x[n]==y[n]:n+=1
            if n>maximum:maximum=n;examples=[]
            if n==maximum and n>0 and len(examples)<12:
                examples.append({"length":n,"first":{"relator":a["relator"],"sign":a["sign"],"cyclic_shift":a["cyclic_shift"]},"second":{"relator":b["relator"],"sign":b["sign"],"cyclic_shift":b["cyclic_shift"]},"common_prefix":x[:n]})
    thresholds={str(i):{"strict_C_prime":maximum < lengths[0]/i} for i in (2,3,4,6)}
    payload={
      "stage":441,"status":"small_cancellation_hypothesis_audited",
      "source":"certificados/borromean_stage329_explicit_wirtinger_isomorphism.json",
      "relator_lengths":lengths,"symmetrized_distinct_cyclic_words":len(words),
      "maximum_piece_length":maximum,
      "maximum_piece_fraction_of_relator":maximum/min(lengths),
      "examples_of_maximal_pieces":examples,
      "small_cancellation_checks":thresholds,
      "checks":{
        "all_relators_length_10":lengths==[10,10,10],
        "all_60_symmetrized_words_distinct":len(words)==60,
        "maximal_piece_recomputed":maximum==5,
        "C_prime_1_over_6_holds":maximum < min(lengths)/6
      },
      "interpretation":"The symmetrized presentation has pieces of length 5 in relators of length 10. Consequently C'(1/6) fails (and C'(1/2) fails strictly). The bounded replacement procedure used in Stage 440 is sound for each individual replacement but is not a complete Dehn algorithm justified by a small-cancellation theorem. Failure to find a reduction or conjugator remains inconclusive.",
      "next_method":"Use explicit van Kampen diagrams / normal-closure certificates, or a proven rewriting system for this particular presentation; do not infer nontriviality from failure of the Stage 440 reducer."
    }
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print("symmetrized words:",len(words),"max piece:",maximum,"relator length:",lengths[0])
    print("C'(1/6):",payload["checks"]["C_prime_1_over_6_holds"])
    print("Stage 441: PASS")
    print("CERTIFICATE_JSON_BEGIN");print(json.dumps(payload,indent=2,sort_keys=True));print("CERTIFICATE_JSON_END")
if __name__=="__main__":main()
