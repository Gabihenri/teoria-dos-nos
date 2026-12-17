# Etapa 583-CZ.3-AH.7.62 — limites por vizinhanças unitárias e censo estratificado

**Data:** 16/12/2026  
**Estado:** LIMITES ESTRUTURAIS DEMONSTRADOS; CENSO EXATO ATÉ 4×4; CI PENDENTE.

## 1. Reformulação

Pela identidade de AH.7.61, \(\mu(G)\) é o número de uniões distintas de uma família de m subconjuntos não vazios \(B_1,\ldots,B_m\subseteq L\), cujo grafo de incidência é conectado.

Chamaremos de gerador unitário um conjunto \(B_j\) com cardinalidade um.

## 2. Limite quando não há geradores unitários

Suponha que \(|B_j|\ge2\) para todo j. Nenhum singleton \(\{x\}\) pode ser união de uma subfamília não vazia; logo os m singletons não pertencem ao semirreticulado.

Além disso, uma união igual a um conjunto de dois elementos só pode resultar de um único gerador que já seja exatamente esse par: a união de dois conjuntos de tamanho pelo menos dois tem tamanho pelo menos dois e, para continuar com tamanho dois, ambos teriam de ser o mesmo par. Há no máximo m pares distintos entre os m geradores. Portanto, pelo menos \(\binom m2-m\) dos pares do universo também não são gerados.

Contando os subconjuntos ausentes nos níveis 1 e 2:
\[
m+\left(\binom m2-m\right)=\binom m2.
\]
Assim,
\[
\boxed{\mu(G)\le 2^m-\binom m2.}
\]

## 3. Limite quando existe gerador unitário

Suponha \(B_1=\{x\}\). Como o grafo de incidência é conectado e m≥2, x pertence também a algum outro gerador \(B_j\), com j≠1.

Para cada subfamília T dos m−1 geradores restantes que contém \(B_j\), vale
\[
\bigcup_{B\in T}B=\{x\}\cup\bigcup_{B\in T}B.
\]
Há exatamente \(2^{m-2}\) escolhas de T contendo \(B_j\). Cada uma fornece uma colisão distinta entre dois subconjuntos de geradores, um contendo B1 e outro não contendo B1. Logo a aplicação das \(2^m\) subfamílias aos seus conjuntos união tem pelo menos \(2^{m-2}\) identificações:
\[
\boxed{\mu(G)\le 2^m-2^{m-2}=3\cdot2^{m-2}.}
\]

## 4. Limite universal resultante

Combinando os casos:
\[
\boxed{\mu(G)\le
\max\left\{2^m-\binom m2,\;3\cdot2^{m-2}\right\}.}
\]
Esse limite é estritamente menor que \(2^m\) para todo m≥2 e melhora o limite trivial anterior. Não é afirmado que seja ótimo para m geral.

## 5. Censo estratificado exato até 4×4

Enumeramos todos os m-tuplos ordenados de subconjuntos não vazios do universo de m elementos, filtrando conectividade do grafo de incidência. A estratificação pelo número s de geradores unitários produziu:

| m | s | Famílias conectadas | Máximo de uniões |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 2 |
| 2 | 0 | 1 | 2 |
| 2 | 1 | 4 | 3 |
| 3 | 0 | 61 | 5 |
| 3 | 1 | 117 | 5 |
| 3 | 2 | 27 | 5 |
| 4 | 0 | 13.581 | 10 |
| 4 | 1 | 17.008 | 9 |
| 4 | 2 | 5.472 | 9 |
| 4 | 3 | 256 | 9 |

Total em 4×4: 36.317 famílias conectadas, correspondentes aos grafos bipartidos rotulados admissíveis com os lados fixos.

Consequências exatas:
\[
M(2,2)=3,\qquad M(3,3)=5,\qquad M(4,4)=10.
\]
Para 4×4, qualquer maximizador precisa não ter geradores unitários. O limite sem geradores unitários é 10 e é atingido por C8. O censo anterior de AH.7.59 identificou todos os 72 maximizadores rotulados como C8.

## 6. Limites

O limite universal ainda não determina M(m,m) para m≥5. O caso sem geradores unitários parece mais promissor: o argumento mostra que, para alcançar o limite \(2^m-\binom m2\), seria necessário gerar todos os subconjuntos de tamanho pelo menos três e exatamente m pares. Isso impõe fortes restrições de fechamento que serão investigadas na próxima etapa.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_62_singleton_bounds.py`
- `scripts/tests/test_stage583cz3ah7_62_singleton_bounds.py`
- `.github/workflows/verify-stage583cz3ah7-62.yml`
- certificado: `artifacts/ah762-singleton-bounds.json`

**Conclusão:** foram obtidos limites universais novos e uma estratificação exata do censo até 4×4. A conjectura de extremalidade dos ciclos permanece em aberto.
