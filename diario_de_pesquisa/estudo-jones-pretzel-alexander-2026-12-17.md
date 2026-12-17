# Diário — Jones distingue P(-3,5,7) do nó trivial

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Descoberta bibliográfica
Foi localizada a Proposição 5.1 de Ryan A. Landvoy, “The Jones polynomial of pretzel knots and links”, *Topology and its Applications* 83 (1998), 135–147, DOI 10.1016/S0166-8641(97)00100-4.

O artigo estuda (P(c,-2c-1,-2c+1)), família com Alexander trivial, e demonstra que o Jones é não trivial para todo (c) ímpar negativo menor que -1. O caso (c=-3) é precisamente (P(-3,5,7)).

## Especialização exata
A prova publicada reduz a possível igualdade do Jones normalizado com o polinômio trivial a uma igualdade polinomial (equação 5.4). Para (c=-3), a diferença dos dois lados é
[
-1-A^4+A^{12}+2A^{16}+2A^{20}-A^{28}-2A^{36}-2A^{40}+A^{48}+A^{52}.
]
Ela é não nula, portanto o Jones normalizado não é (1).

Foi criado um verificador de Laurent polynomials com coeficientes inteiros, testes unitários e workflow Actions. O teste (c=-1) registra a exceção mencionada no artigo; outros valores ímpares negativos também são testados quanto à não nulidade da diferença.

## Conclusão
Para o mesmo nó:
- (Delta_{P(-3,5,7)}(t)=1), como registrado na etapa anterior;
- (V_{P(-3,5,7)}(t)\ne1), pela Proposição 5.1 de Landvoy.

Assim, Jones distingue esse pretzel do unknot, enquanto Alexander não. Isso não prova completude do Jones.

## Arquivos
- `fundamentals/alexander-jones-pretzel-comparison.md`
- `scripts/verify_landvoy_pretzel_jones.py`
- `scripts/tests/test_landvoy_pretzel_jones.py`
- `.github/workflows/verify-landvoy-pretzel-jones.yml`

## Limite
O script verifica a especialização algébrica da prova publicada. Não calcula independentemente o polinômio de Jones completo por enumeração dos estados de Kauffman.

## Homologação computacional

- Workflow: `Verify Landvoy pretzel Jones specialization`
- Run: `50132931705` — **success**.
- Verificador de Laurent e quatro testes unitários passaram.
- A CI valida a especialização algébrica da equação (5.4), incluindo a exceção (c=-1); não recalcula o Jones completo nem substitui a prova topológica da Proposição 5.1.
