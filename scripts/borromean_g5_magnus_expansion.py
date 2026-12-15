#!/usr/bin/env python3
"""Exact noncommutative Magnus expansions of Borromean relators through degree 5."""
from collections import defaultdict


MAX_DEGREE = 5


def add(a, b):
    out = defaultdict(int)
    for word, coefficient in a.items():
        out[word] += coefficient
    for word, coefficient in b.items():
        out[word] += coefficient
    return {word: c for word, c in out.items() if c}


def scale(poly, scalar):
    return {word: scalar * c for word, c in poly.items() if scalar * c}


def multiply(a, b, max_degree=MAX_DEGREE):
    out = defaultdict(int)
    for u, cu in a.items():
        for v, cv in b.items():
            if len(u) + len(v) <= max_degree:
                out[u + v] += cu * cv
    return {word: c for word, c in out.items() if c}


def free_inverse(word):
    return tuple((g, -e) for g, e in reversed(word))


def free_product(*words):
    return tuple(letter for word in words for letter in word)


def magnus_letter(generator, exponent):
    if exponent == 1:
        return {(): 1, (generator,): 1}
    if exponent == -1:
        return {
            (): 1,
            **{(generator,) * degree: (-1) ** degree
               for degree in range(1, MAX_DEGREE + 1)},
        }
    raise ValueError("Only generators and inverse generators are supported")


def magnus_word(word):
    result = {(): 1}
    for generator, exponent in word:
        result = multiply(result, magnus_letter(generator, exponent))
    return result


def homogeneous(poly, degree):
    return {word: c for word, c in poly.items() if len(word) == degree}


def lie_bracket(a, b):
    return add(multiply(a, b), scale(multiply(b, a), -1))


def cyclic_word(word):
    return tuple(2 if x == 1 else 3 if x == 2 else 1 for x in word)


def cyclic_poly(poly):
    return {cyclic_word(word): coefficient for word, coefficient in poly.items()}


def format_word(word):
    return "".join(map(str, word)) or "1"


def print_homogeneous(label, poly, degree):
    terms = sorted(homogeneous(poly, degree).items())
    print(f"{label}, degree {degree}: {len(terms)} monomials")
    for word, coefficient in terms:
        print(f"  {coefficient:+d} {format_word(word)}")


def main():
    m = tuple(((i, 1),) for i in (1, 2, 3))
    g = (
        free_product(m[1], free_inverse(m[2]),
                     free_inverse(m[1]), m[2]),
        free_product(m[2], free_inverse(m[0]),
                     free_inverse(m[2]), m[0]),
        free_product(m[0], free_inverse(m[1]),
                     free_inverse(m[0]), m[1]),
    )
    relators = tuple(
        free_product(g[i], m[i], free_inverse(g[i]), free_inverse(m[i]))
        for i in range(3)
    )
    expansions = tuple(magnus_word(word) for word in relators)

    x = {i: {(i,): 1} for i in (1, 2, 3)}
    r = (
        lie_bracket(x[1], lie_bracket(x[2], x[3])),
        lie_bracket(x[2], lie_bracket(x[3], x[1])),
        lie_bracket(x[3], lie_bracket(x[1], x[2])),
    )
    assert [homogeneous(p, 3) for p in expansions] == list(r)
    assert add(add(r[0], r[1]), r[2]) == {}

    for degree in (3, 4, 5):
        for i in range(3):
            part = homogeneous(expansions[i], degree)
            if degree == 3:
                assert len(part) == 4
            elif degree == 4:
                assert len(part) == 12
            else:
                assert len(part) == 30
            assert all(abs(c) == 1 for c in part.values())
        for i in range(3):
            assert cyclic_poly(homogeneous(expansions[i], degree)) == \
                   homogeneous(expansions[(i + 1) % 3], degree)

    product_expansion = multiply(
        multiply(expansions[0], expansions[1]), expansions[2]
    )
    assert not homogeneous(product_expansion, 3)
    x1_r2 = lie_bracket(x[1], r[1])
    x2_r1 = lie_bracket(x[2], r[0])
    x2_r2 = lie_bracket(x[2], r[1])
    x3_r1 = lie_bracket(x[3], r[0])
    expected_degree_four = add(
        add(scale(x1_r2, -1), x2_r1),
        add(x2_r2, scale(x3_r1, -1)),
    )
    assert homogeneous(product_expansion, 4) == expected_degree_four
    assert len(homogeneous(product_expansion, 5)) == 66

    print("Exact Magnus expansion verified through degree", MAX_DEGREE)
    print("Each relator: 4 / 12 / 30 monomials in degrees 3 / 4 / 5.")
    print("Cyclic symmetry 1->2->3->1: verified.")
    print("R1*R2*R3: degree 3 vanishes; degree 4 Jacobi lift verified.")
    print("R1*R2*R3 degree-five monomials:",
          len(homogeneous(product_expansion, 5)))
    for i, expansion in enumerate(expansions, start=1):
        for degree in (3, 4, 5):
            print_homogeneous(f"R{i}", expansion, degree)
    print_homogeneous("R1*R2*R3", product_expansion, 5)


if __name__ == "__main__":
    main()
