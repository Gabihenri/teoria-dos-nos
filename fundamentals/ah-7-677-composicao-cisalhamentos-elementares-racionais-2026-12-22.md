# AH.7.677 — composição de cisalhamentos elementares racionais

**Data:** 22/12/2026  
**Branch:** main

## Construção

Ampliamos a família AH.676 por composição de três cisalhamentos elementares:
[
S_{xy}^{t}(x,y,z)=(x+t ay,y,z),quad
S_{yz}^{t}(x,y,z)=(x,y+t bz,z),
]
[
S_{xz}^{t}(x,y,z)=(x,y,z)mapsto(x+tcz,y,z).
]
A composição adotada é (F_t=S_{xz}^{t}\circ S_{yz}^{t}\circ S_{xy}^{t}), isto é,
[
F_t(x,y,z)=(x+t ay+tcz, y+tbz, z).
]
Sua matriz é triangular com diagonal ((1,1,1)), logo (det F_t=1) para todo (t\in[0,1]). A inversa existe explicitamente por substituição regressiva. A família é contínua, (F_0=\mathrm{id}), e fixa o eixo (x) (conjunto (y=z=0)) ponto a ponto.

## Implementação

Criados:
- `scripts/verify_spatial_elementary_shear_isotopy.py`
- `scripts/tests/test_spatial_elementary_shear_isotopy.py`

A auditoria exige embedding inicial certificado por AH.675. O endpoint é calculado com aritmética racional, mantendo ordem dos vértices e componentes.

## Resultado

A família (F_t) é uma isotopia ambiente explícita entre (L) e (F_1(L)), sem colisões em qualquer instante, porque cada (F_t) é um homeomorfismo de \\(\mathbb R^3\\). O eixo (x) é fixo ponto a ponto. Esta família contém movimentos que não são apenas o cisalhamento único AH.676.

## Limites

Não é uma isotopia localmente suportada: pontos fora do eixo podem ser movidos em regiões arbitrariamente distantes. O certificado não resolve deformações arbitrárias, não fornece movimento local R1/R2/R3 e não homologa G2. O verificador AH.675 permanece conservador.

## Testes

Quatro testes cobrem composição, eixo fixo, ordem de composição e rejeição de embedding inicial inconclusivo.

## CI

CI **Verify oriented tangle transcription #89**, execução `51063553329`, job `157665792630`: `Ran 123 tests in 0.043s`, `OK`, conclusão `success`.
