#!/usr/bin/env python3
"""Truncated noncommutative Magnus expansion for the Borromean longitude."""
from collections import defaultdict

def multiply(a, b, max_degree):
    out = defaultdict(int)
    for left, c_left in a.items():
        for right, c_right in b.items():
            monomial = left + right
            if len(monomial) <= max_degree:
                out[monomial] += c_left * c_right
    return {m: c for m, c in out.items() if c}

def one():
    return {(): 1}

def generator(i):
    return {(): 1, (i,): 1}

def inverse_generator(i, max_degree):
    return {(i,) * d: (-1) ** d for d in range(max_degree + 1)}

def evaluate_word(factors, max_degree):
    result = one()
    for i, exponent in factors:
        factor = generator(i) if exponent == 1 else inverse_generator(i, max_degree)
        if exponent not in (1, -1):
            raise ValueError("Exponent must be +1 or -1")
        result = multiply(result, factor, max_degree)
    return result

def degree_part(poly, degree):
    return {m: c for m, c in poly.items() if len(m) == degree}

def main():
    # lambda_3 = m_2^-1 m_1 m_2 m_1^-1
    longitude = evaluate_word([(2, -1), (1, 1), (2, 1), (1, -1)], 4)

    assert longitude.get((), 0) == 1
    assert degree_part(longitude, 1) == {}
    assert longitude.get((1, 2), 0) == 1
    assert longitude.get((2, 1), 0) == -1

    # E(m_i) E(m_i^-1) = 1 modulo terms above degree four.
    for i in (1, 2):
        assert multiply(generator(i), inverse_generator(i, 4), 4) == one()

    degree_two = degree_part(longitude, 2)

    # Reversing one component acts on the leading term by X_i -> -X_i.
    reverse_1 = {m: c * (-1 if m.count(1) % 2 else 1)
                 for m, c in degree_two.items()}
    reverse_2 = {m: c * (-1 if m.count(2) % 2 else 1)
                 for m, c in degree_two.items()}
    reverse_both = {m: c * (-1 if (m.count(1) + m.count(2)) % 2 else 1)
                    for m, c in degree_two.items()}
    assert reverse_1 == {(1, 2): -1, (2, 1): 1}
    assert reverse_2 == {(1, 2): -1, (2, 1): 1}
    assert reverse_both == degree_two

    swapped = {tuple(2 if i == 1 else 1 for i in m): c
               for m, c in degree_two.items()}
    assert swapped == {(2, 1): 1, (1, 2): -1}

    print("Expansion through degree four:")
    for monomial in sorted(longitude, key=lambda m: (len(m), m)):
        name = "1" if not monomial else "".join(f"X{i}" for i in monomial)
        print(f"{longitude[monomial]:+d} * {name}")
    print("Degree two:", degree_two)
    print("Coefficient of X1 X2:", longitude[(1, 2)])
    print("All exact-integer assertions passed.")

if __name__ == "__main__":
    main()
