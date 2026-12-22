# AH.7.676 — certificado explícito de isotopia ambiente por cisalhamento racional

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Construir um primeiro certificado positivo de movimento contínuo, sem extrapolar para isotopias arbitrárias. AH.676 trata uma família explícita de homeomorfismos lineares de \\(\mathbb R^3\\).

## Família

Para (k\in\mathbb Q) fixo e (t\in[0,1]), define-se
[
F_t(x,y,z)=(x+tky,y,z).
]
A matriz é
[
A_t=\begin{pmatrix}1&tk&0\\0&1&0\\0&0&1\end{pmatrix},
\qquad \det A_t=1.
]
Logo cada (F_t) é um homeomorfismo de \\(\mathbb R^3\\), com inversa (F_t^{-1}(x,y,z)=(x-tky,y,z)). A dependência em (t) é contínua, (F_0=\mathrm{id}), e o plano (y=0) é fixado ponto a ponto. Como (F_t) é linear, leva cada segmento em segmento e preserva a estrutura poligonal.

## Implementação

Criados:
- `scripts/verify_spatial_shear_isotopy.py`
- `scripts/tests/test_spatial_shear_isotopy.py`

O certificado exige que o embedding inicial passe integralmente pelo verificador espacial conservador AH.675. Referências de vértices declarados fixos devem pertencer ao plano (y=0), sem duplicações ou índices inválidos. O endpoint (F_1(L)) é calculado exatamente em coordenadas racionais.

## Teorema certificado

Para qualquer embedding poligonal inicial (L) aceito pelo verificador AH.675, a família (F_t(L)) é uma isotopia ambiente explícita entre (L) e (F_1(L)), fixando todos os pontos do plano (y=0). Portanto, também fixa qualquer porção do exterior que esteja inteiramente contida nesse plano.

A prova de ausência de auto-interseções durante todo o movimento não depende de amostragem temporal: cada (F_t) é injetiva por ter determinante 1. Assim, a imagem de um embedding permanece embedding para todo (t\in[0,1]).

## Limites

Este é um caso especial de isotopia ambiente, não um método geral para conectar dois patches arbitrários. O exterior só fica fixo se estiver no plano invariável (y=0). O filtro espacial AH.675 é conservador e pode rejeitar embeddings válidos coplanares. O certificado não resolve equivalência geral por Reidemeister nem homologa G2.

## Testes

Cinco testes: cisalhamento racional positivo; invariância do plano em parâmetros selecionados; vértice fora do plano declarado fixo; referência duplicada; embedding inicial inconclusivo.

**Classificação:** prova explícita para a família de cisalhamentos descrita, condicionada ao certificado do embedding inicial. Não é prova geral de isotopia entre patches.

## CI

CI **Verify oriented tangle transcription #88**, execução `51063261748`, job `157664775022`: `Ran 119 tests in 0.037s`, `OK`, conclusão `success`.
