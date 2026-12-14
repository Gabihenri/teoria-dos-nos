# Teste combinatório de finura de multicurvas

Implementação exata das definições combinatórias de linhas, função de graduação e finura de Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, §§2.1–2.2.

## Requisitos

Python 3.10 ou superior. Apenas biblioteca padrão.

## Executar testes

```bash
python -m unittest discover -s codigo/finura_multicurvas -v
```

## Convenções

- Inclinação: string racional, por exemplo 3/5; use inf para 1/0.
- grading: graduação inteira; no caso Z/2, é reduzida módulo 2.
- epsilon=0: linha racional; epsilon=1: linha especial.
- Normalização: inclinação-base 0, levantamento angular-base 0.
- A ordem cíclica é calculada exatamente, sem ponto flutuante.

## Escopo e limites

O código implementa a função g, a condição de G-finura e testes de pertinência a Theta_G(C) para inclinações candidatas fornecidas. Não reconstrói os dados geométricos de uma multicurva a partir de um diagrama, não calcula sistemas locais e não determina graduações absolutas ausentes.

A função theta_on_candidates testa uma lista finita fornecida pelo usuário; ela não enumera todos os racionais de Theta_G(C). A classificação global do espaço de preenchimento deve ser feita com os Lemas 2.6–2.8 e o Teorema 2.9, incluindo os casos especiais de suporte unitário e de dois slopes.

A implementação trata line sets (conjuntos após normalização), não multiconjuntos geométricos com multiplicidades. A extensão a multiconjuntos exige preservar as multiplicidades quando se passa da geometria das curvas para os dados algébricos.

## Complete Theta profile

The theta_profile function determines Theta_G(C) as a finite cyclic profile: membership at every support slope and at one exact rational sample in every open gap. For singleton support it applies Lemma 2.6. Equivalent rational slopes are canonicalized, and no floating-point arithmetic is used.


## Thin gluing certificate (KWZ Theorem 2.14)

The module also provides is_s_rational(C, s), is_trivial(C), is_exceptional(C), theta_boundary(C), and thin_gluing_certificate(C, D). The certificate checks Theta coverage and the shared-boundary rationality condition, then cross-checks the prediction against the direct Definition 2.3 test.

The theorem is applied only to non-trivial line sets when they are not both exceptional. If either input is trivial or both are exceptional, the certificate falls back to the direct pairwise definition rather than claiming that Theorem 2.14 applies. The exceptional predicate follows Definition 2.12 literally. There are no exceptional line sets over Z/2.


## Published example: the Khovanov multicurve of P(2,-3)

Table 1 of Kotelskiy–Watson–Zibrowius gives one special component of slope infinity and one rational component of slope -2, both with delta_- = -1. The exact line set is therefore `{Line("inf", -1, 1), Line("-2", -1, 0)}`. Its thin filling space is `(-2, inf]` for both Z and Z/2. The unit rational filling at slope 0 is thin; the certificate checks the Theta cover and the direct Definition 2.3 test.


## Continuous integration

GitHub Actions runs the standard-library unittest suite on pushes and pull requests that change this directory. The 23 tests passed on Python 3.12 in run 5, commit `0b1b925bf3fcdd7c85cfb99874cccf5f907fc189`.


## Published example: the figure-eight tangle T41

Table 1 of Kotelskiy–Watson–Zibrowius gives the Khovanov line data
`{(inf,3,special), (inf,4,special), (4,3,rational)}`.
For both coefficient groups Z and Z/2, `Theta(T41)={inf}`; the line set is not exceptional because its infinity fiber is not grading-consistent. The rational infinity filling is thin, while the rational zero filling is not. A regression test checks the complete support-point/gap profile and these two fillings.


The T41 regression test was added in commit `5e5c58fcc2675ff42be61fbc104c850da7998120`; GitHub Actions run 7 passed all 24 tests on Python 3.12.


## Published example: the exotic tangle Tb (Table 2)

The Khovanov data in Table 2 are `s4(inf): 4 delta_-^(11/2) + 12 delta_-^(9/2) + 8 delta_-^(7/2)`, `s4(4): delta_|^3 + delta_|^4`, and `r1(15/4): delta_|^3`. For positive slope 4 and 15/4, convert by `delta_| = delta_- - 1/2`. After the harmless global shift `delta -> delta - 1/2`, the finite line set has special fibers `inf:{3,4,5}`, `4:{3,4}`, and rational line `15/4:3`. The exact cyclic profile is empty over both Z and Z/2. Multiplicities in the Poincare polynomials are recorded in the diary; the line-set implementation projects repeated identical decorations to one line.


The `Tb` regression test was added in commit `0c15496887af104010cf46dfbc641c751f845621`. GitHub Actions run 10 passed all 25 tests on Python 3.12.
