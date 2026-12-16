#!/usr/bin/env python3
"""Stage 583-BK: Fox obstruction on the faithful 25-point S5 x S5 module over F5."""
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "stage583bg_inputs.txt"
OUT = ROOT / "certificados/borromean_stage583bk_f5_fox_module.json"
P = 5
RELATORS = [
    (2,-3,-2,3,1,-3,2,3,-2,-1),
    (3,-1,-3,1,2,-1,3,1,-3,-2),
    (1,-2,-1,2,3,-2,1,2,-1,-3),
]
BD = [(0,1,2,3,4),(0,1,2,4,3),(1,2,3,0,4)]
BE = [(0,1,2,4,3),(0,2,1,3,4),(1,2,3,0,4)]
IMAGE_PAIRS = [(BD[i], BE[i]) for i in range(3)]
N = 25
D = 3*N*N
IDENTITY = tuple(range(5))

def compose(p, q):
    return tuple(p[q[i]] for i in range(5))

def inverse(p):
    out = [0]*5
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)

def pair_comp(x, y):
    return compose(x[0], y[0]), compose(x[1], y[1])

def pair_inv(x):
    return inverse(x[0]), inverse(x[1])

def point_permutation(g):
    a, b = g
    return tuple(a[i]*5 + b[j] for i in range(5) for j in range(5))

def eval_word(word, images):
    value = (IDENTITY, IDENTITY)
    for letter in word:
        g = images[abs(letter)-1]
        value = pair_comp(value, g if letter > 0 else pair_inv(g))
    return value

def read_candidates():
    tokens = iter(INPUT.read_text().split())
    count = int(next(tokens))
    out = {}
    for _ in range(count):
        key = (int(next(tokens)), int(next(tokens)))
        words = []
        for _j in range(3):
            length = int(next(tokens))
            words.append(tuple(int(next(tokens)) for _ in range(length)))
        assert key not in out
        out[key] = words
    try:
        next(tokens)
        raise AssertionError("trailing candidate input")
    except StopIteration:
        pass
    assert len(out) == 612
    assert sorted(k[0] for k in out) == [0]*204 + [1]*204 + [2]*204
    return out

def fox_blocks(word):
    """Sparse coefficient dictionaries for the three left Fox derivatives."""
    blocks = [dict() for _ in range(3)]
    prefix = (IDENTITY, IDENTITY)
    for letter in word:
        j = abs(letter)-1
        if letter > 0:
            g = IMAGE_PAIRS[j]
            h = prefix
            sign = 1
            prefix = pair_comp(prefix, g)
        else:
            g = pair_inv(IMAGE_PAIRS[j])
            h = pair_comp(prefix, g)
            sign = -1
            prefix = h
        rowperm = point_permutation(h)
        block = blocks[j]
        # Add the full permutation matrix rho(h), with sign.
        for col, rr in enumerate(rowperm):
            key = rr*N + col
            block[key] = block.get(key, 0) + sign
            if block[key] == 0:
                del block[key]
    return blocks, prefix

def flatten_blocks(blocks):
    out = {}
    for j, block in enumerate(blocks):
        off = j*N*N
        for k, value in block.items():
            v = value % P
            if v:
                out[off+k] = v
    return out

def translate_vector(blocks, pointperm):
    out = {}
    for j, block in enumerate(blocks):
        off = j*N*N
        for key, value in block.items():
            row, col = divmod(key, N)
            newkey = off + pointperm[row]*N + col
            out[newkey] = (out.get(newkey, 0) + value) % P
            if out[newkey] == 0:
                del out[newkey]
    return out

def sparse_insert(basis, vector, reverse=False):
    v = {k: x % P for k, x in vector.items() if x % P}
    while v:
        pivot = max(v) if reverse else min(v)
        old = basis.get(pivot)
        if old is None:
            scale = pow(v[pivot], -1, P)
            basis[pivot] = {k:(x*scale)%P for k,x in v.items() if (x*scale)%P}
            return True
        q = v[pivot]
        for k, x in old.items():
            y = (v.get(k, 0) - q*x) % P
            if y:
                v[k] = y
            else:
                v.pop(k, None)
    return False

def sparse_member(basis, vector, reverse=False):
    v = {k:x%P for k,x in vector.items() if x%P}
    while v:
        pivot = max(v) if reverse else min(v)
        old = basis.get(pivot)
        if old is None:
            return False, pivot
        q = v[pivot]
        for k, x in old.items():
            y = (v.get(k, 0) - q*x) % P
            if y:
                v[k] = y
            else:
                v.pop(k, None)
    return True, None

def build_bases(relator_blocks, group_elements):
    low, high = {}, {}
    row_count = 0
    for g in group_elements:
        pp = point_permutation(g)
        for blocks in relator_blocks:
            row = translate_vector(blocks, pp)
            sparse_insert(low, row)
            row_count += 1
    # Independent elimination with the opposite pivot order.
    for g in group_elements:
        pp = point_permutation(g)
        for blocks in relator_blocks:
            sparse_insert(high, translate_vector(blocks, pp), reverse=True)
    assert len(low) == len(high)
    return low, high, row_count

def check_fundamental_identity(word, blocks, endpoint):
    # Sum_j D_j (rho(x_j)-I) = rho(word)-I, checked entrywise.
    lhs = {}
    for j, block in enumerate(blocks):
        pmap = point_permutation(IMAGE_PAIRS[j])
        invmap = [0]*N
        for old, new in enumerate(pmap):
            invmap[new] = old
        for key, value in block.items():
            row, col = divmod(key, N)
            # Right multiplication D_j (rho(x_j)-I) permutes columns.
            k1 = row*N + invmap[col]
            lhs[k1] = lhs.get(k1, 0) + value
            lhs[key] = lhs.get(key, 0) - value
    rhs = {}
    pp = point_permutation(endpoint)
    for col, row in enumerate(pp):
        rhs[row*N+col] = rhs.get(row*N+col, 0) + 1
        rhs[col*N+col] = rhs.get(col*N+col, 0) - 1
    clean_l = {k:v for k,v in lhs.items() if v}
    clean_r = {k:v for k,v in rhs.items() if v}
    assert clean_l == clean_r, (word, clean_l, clean_r)

def main():
    candidates = read_candidates()
    perms = list(itertools.permutations(range(5)))
    group_elements = [(a,b) for a in perms for b in perms]
    assert len(group_elements) == 14400
    assert len({point_permutation(g) for g in group_elements}) == 14400

    relator_data = [fox_blocks(w) for w in RELATORS]
    relator_blocks = []
    for w, (blocks, end) in zip(RELATORS, relator_data):
        assert end == (IDENTITY, IDENTITY)
        check_fundamental_identity(w, blocks, end)
        relator_blocks.append(blocks)

    word_data = {}
    fox_identity_checks = len(RELATORS)
    for key, words in sorted(candidates.items()):
        for wi, word in enumerate(words, 1):
            blocks, end = fox_blocks(word)
            assert end == (IDENTITY, IDENTITY), (key, wi, end)
            check_fundamental_identity(word, blocks, end)
            word_data[(key, wi)] = flatten_blocks(blocks)
            fox_identity_checks += 1

    low, high, orbit_rows = build_bases(relator_blocks, group_elements)
    separated = {}
    checks = 0
    for key, words in sorted(candidates.items()):
        failed = None
        for wi, _word in enumerate(words, 1):
            vector = word_data[(key, wi)]
            a, pivot_a = sparse_member(low, vector)
            b, pivot_b = sparse_member(high, vector, reverse=True)
            assert a == b, (key, wi, a, b, pivot_a, pivot_b)
            checks += 1
            if not a:
                failed = {"pattern_index":key[0], "candidate_index_in_stage582":key[1],
                          "relator":f"R{wi}", "missing_pivot_low":pivot_a,
                          "missing_pivot_high":pivot_b}
                break
        if failed:
            separated[f"{key[0]}:{key[1]}"] = failed

    # Positive controls: defining relators and a conjugate must be in the module.
    positive_words = RELATORS + [(1,) + RELATORS[0] + (-1,)]
    positive_controls = {}
    for i, word in enumerate(positive_words, 1):
        blocks, end = fox_blocks(word)
        assert end == (IDENTITY, IDENTITY)
        ok, _ = sparse_member(low, flatten_blocks(blocks))
        assert ok
        positive_controls[f"positive_{i}"] = True

    # This is only an algebraic sanity control, not a normal-closure candidate:
    # the first meridian has nonidentity image in H.
    m1_blocks, m1_end = fox_blocks((1,))
    m1_in_module, _ = sparse_member(low, flatten_blocks(m1_blocks))
    assert m1_end != (IDENTITY, IDENTITY)

    result = {
      "stage":"583-BK", "field":"F5", "group":"S5 x S5",
      "group_order":len(group_elements), "representation":"faithful permutation module on 25 ordered pairs",
      "module_dimension":N, "fox_ambient_dimension":D,
      "relator_orbit_rows":orbit_rows, "module_rank":len(low),
      "independent_reverse_pivot_rank":len(high),
      "candidate_count":len(candidates), "candidate_word_checks":checks,
      "separated_candidate_count":len(separated), "separated_candidates":separated,
      "candidate_images_all_identity":True, "relator_images_all_identity":True,
      "fox_fundamental_identity_checks":fox_identity_checks,
      "positive_controls":positive_controls,
      "nonkernel_sanity_control":{"m1_image_nonidentity":True,"m1_vector_in_module":m1_in_module,
                                    "not_used_as_normal_closure_obstruction":True},
      "input_sha256":hashlib.sha256(INPUT.read_bytes()).hexdigest(),
      "interpretation":"Non-membership in the translated Fox span is a rigorous obstruction to normal-closure membership. Membership is only a necessary condition and proves no normal-closure membership.",
      "limitations":[
        "Only the explicit faithful quotient H=S5 x S5 and the field F5 are tested.",
        "No candidate is declared to belong to the normal closure from a positive span test.",
        "No automorphism or peripheral-preservation claim is made."
      ]
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({k:result[k] for k in ("group_order","fox_ambient_dimension","relator_orbit_rows",
          "module_rank","independent_reverse_pivot_rank","candidate_count","candidate_word_checks",
          "separated_candidate_count","positive_controls","input_sha256")}, sort_keys=True))

if __name__ == "__main__":
    main()
