# Etapa 583-CZ.3-AH.7.310 — censo dos grafos de troca em fatias externas únicas

**Data:** 17/12/2026  
**Branch:** main  
**Base:** AH.7.309 e contraexemplo AH.7.308.

## 1. Objetivo e definição

Para cada família de cinco geradores não vazios no universo de cinco elementos, conectada, cobradora e com C4, consideramos cada fibra dupla:
\[
\Phi^{-1}(Y)=\{S,S\cup\{i\}\}.
\]
Escrevemos \(I=S\cup\{i\}\) e \(R=[5]\setminus I\).

Para cada união \(Z\supseteq Y\), selecionamos as incidências em que há exatamente uma cobertura externa \(J\subseteq R\) de \(Z\setminus Y\). A família de coberturas internas é:
\[
\mathcal K_J=\{K\subseteq I:\Phi(K\cup J)=Z\}.
\]

O grafo de trocas tem vértices K∈K_J e arestas entre K,L quando \(|K\triangle L|=1\).

Definimos os vértices i-essenciais:
\[
\mathcal E_J=
\{K\in\mathcal K_J:i\in K,\ K\setminus\{i\}\notin\mathcal K_J\}.
\]
São precisamente as coberturas que usam i e deixam de cobrir quando i é retirado.

## 2. Lema geral: conectividade do grafo completo

A família \(\mathcal K_J\) é crescente por inclusão: se K cobre o resíduo interno e K⊆K', então K' também cobre. Em particular, o conjunto I inteiro pertence a \(\mathcal K_J\).

Logo, para qualquer K∈K_J, podemos adicionar um a um os índices de I\\K até chegar a I, permanecendo sempre em K_J. Portanto:
\[
\boxed{G_J\text{ é conexo sempre que }\mathcal K_J\ne\varnothing.}
\]
Este fato é geral e não depende do censo.

A conectividade do subgrafo induzido por \(\mathcal E_J\), por outro lado, não decorre automaticamente dessa monotonicidade e foi medida separadamente.

## 3. Censo exato 5×5

Foram examinados todos os:
\[
\binom{31+5-1}{5}=324.632
\]
multiconjuntos de cinco geradores não vazios.

Resultados:
- 246.239 famílias conectadas, cobridoras e com C4;
- 167.065 famílias com ao menos uma fibra dupla;
- 534.290 incidências (fibra dupla Y, união superior Z) com exatamente uma cobertura externa;
- todas as 534.290 famílias de coberturas internas têm grafo completo conexo.

Distribuição do número q=|K_J| de coberturas internas:

| q | incidências |
|---:|---:|
| 2 | 428.050 |
| 3 | 50.460 |
| 4 | 49.280 |
| 6 | 1.140 |
| 7 | 630 |
| 8 | 4.590 |
| 16 | 140 |
| **Total** | **534.290** |

Distribuição do número de vértices i-essenciais:

| \(|\mathcal E_J|\) | incidências |
|---:|---:|
| 0 | 482.060 |
| 1 | 51.090 |
| 2 | 1.140 |
| **Total** | **534.290** |

**Resultado finito notável:** em todas as incidências do censo, o subgrafo i-essencial é vazio, um único vértice ou uma única aresta. Não aparece nenhum ciclo. Nas 1.140 incidências com dois vértices i-essenciais, eles são adjacentes. Os 52.230 subgrafos i-essenciais não vazios são conexos.

Distribuição do número ciclomático (número de arestas − vértices + componentes):
\[
\boxed{\text{ciclo-rank}=0\text{ em todas as 534.290 incidências}.}
\]

## 4. Testemunha com dois vértices i-essenciais

Uma testemunha representativa usa máscaras dos geradores:
\[
(1,2,5,13,22)
\]
no universo de cinco elementos.

A fibra dupla inferior tem união Y=7 (máscara), representantes S=6 e S∪{i}=7, com i no primeiro índice. A união superior é Z=23 e a única fatia externa é J=16.

As coberturas internas, em máscaras, são:
\[
\mathcal K_J=\{1,3,4,5,6,7\}.
\]
Os vértices i-essenciais são:
\[
\mathcal E_J=\{1,3\}.
\]
Eles diferem por um único índice e formam uma aresta. Assim, mesmo no maior caso observado em 5×5, a região essencial não forma os dois quadrados da testemunha 8×8 da AH.309.

## 5. Comparação com AH.309

Na testemunha 8×8 da AH.309, o subgrafo i-essencial tem seis vértices e dois ciclos de comprimento quatro que compartilham uma aresta.

No censo completo 5×5:
- número máximo de vértices i-essenciais: 2;
- número máximo de arestas no subgrafo essencial: 1;
- número de ciclos essenciais: zero.

Portanto, a configuração cíclica AH.309 não aparece neste censo de dimensão cinco. A diferença não é contradição: a testemunha AH.309 usa oito geradores, enquanto o censo atual cobre cinco.

## 6. Estado lógico

**Demonstrado em geral:** o grafo completo de coberturas internas é conexo, pois a família de coberturas é crescente e contém I.

**Verificado por enumeração exata em 5×5:** os 534.290 casos de fatia externa única têm no máximo dois vértices i-essenciais; quando existem dois, formam uma aresta; nenhum subgrafo essencial tem ciclo ou desconexão.

**Ainda conjectural/aberto:** se há um limite geral para o tamanho ou a topologia de \(\mathcal E_J\); se sua estrutura pode ser usada para uma alocação global de capacidade; e se \(P\geq D\) vale em qualquer dimensão.

O censo não prova Hall nem a conjectura principal.

## 7. Artefatos

- Verificador: scripts/verify_stage583cz3ah7_310_unique_slice_exchange_census.py
- Testes: scripts/tests/test_stage583cz3ah7_310_unique_slice_exchange_census.py
- Workflow: .github/workflows/verify-stage583cz3ah7-310.yml

## 8. Próxima etapa AH.7.311

Ampliar o censo para dimensão seis, mas evitar a enumeração exaustiva ingênua de todos os multiconjuntos. Usar:
1. busca direcionada por famílias com pelo menos três vértices i-essenciais;
2. busca por subgrafos essenciais com ciclo;
3. simetrias de permutação dos elementos e dos geradores;
4. certificados pequenos reproduzíveis para cada novo tipo topológico.

A prioridade é encontrar o menor exemplo com um ciclo essencial e determinar se a topologia AH.309 é mínima ou excepcional.
