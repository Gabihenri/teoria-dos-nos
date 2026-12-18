# AH.7.658 — auditoria cruzada do gênero ribbon e da planaridade no disco

**Data:** 18/12/2026  
**Branch:** `main`

## Questão

A AH.7.657 calcula o gênero da superfície ribbon associada diretamente ao grafo da transcrição. Isso não incorpora, por si só, a ordem cíclica prescrita dos quatro portos na circunferência do disco. O repositório já contém um procedimento mais forte: `validate_disk_planarity`.

Esta etapa verifica a relação entre os dois procedimentos e acrescenta testes cruzados, sem duplicar o verificador existente.

## Construção do verificador de planaridade relativa

O verificador `scripts/verify_tangle_disk_planarity.py`:
1. adiciona um ciclo de fronteira com os portos na ordem cíclica prescrita;
2. em cada porto, usa a rotação marcada `(boundary_in, boundary_out, tangle_dart)`;
3. preserva as rotações locais dos crossings;
4. calcula a permutação de faces \(\varphi=\sigma\circ\alpha\);
5. separa as componentes conexas do mapa aumentado e calcula o gênero de cada uma;
6. exige que o ciclo prescrito da fronteira seja exatamente uma face distinguida.

Para cada componente conexa do mapa ribbon aumentado, a fórmula usada é
\[
g=\frac{2-V+E-F}{2}.
\]
A condição de gênero zero para todas as componentes, junto com a condição de que o ciclo de fronteira marcado seja uma face, fornece a realização no disco para o sistema de rotações codificado. O fundamento é o teorema combinatório de embeddings por sistemas de rotação: o mapa define sua superfície orientável; gênero zero permite uma realização na esfera, e a face marcada determina o exterior do disco. Componentes fechadas desconexas, se planares, podem ser colocadas em regiões interiores disjuntas.

## Integração e testes

A suíte `scripts/tests/test_tangle_disk_planarity.py` foi ampliada:

- a estrela planar é aceita pelo verificador relativo ao disco e tem gênero zero no cálculo ribbon original;
- a fixture com uma componente fechada \(K_5\), cuja rotação produz gênero ribbon 2, é rejeitada pelo verificador de planaridade no disco;
- uma componente fechada planar e desconexa, formada por dois crossings e quatro arcos paralelos, é aceita junto com o tangle da fronteira;
- os testes anteriores continuam cobrindo ordem de fronteira, reflexão local, espelhamento global e validação prévia.

O teste de \(K_5\) não é apresentado como um novo resultado sobre nós: é uma fixture combinatória de obstrução de gênero para auditar a implementação.

## Conclusão

Os dois verificadores têm escopos diferentes e complementares:

1. `ribbon_surface_invariants` calcula o gênero da vizinhança ribbon do grafo original, útil como diagnóstico topológico da rotação;
2. `validate_disk_planarity` incorpora explicitamente a circunferência marcada e testa a realizabilidade no disco relativa à ordem dos portos.

Portanto, não se deve substituir o segundo pelo primeiro nem inferir realizabilidade no disco apenas de \(g=0\) no mapa original. Para as transcrições cobertas pelos testes, os dois procedimentos são coerentes: a estrela planar é aceita e a fixture com componente de gênero positivo é rejeitada.

A conclusão vale para os dados combinatórios fornecidos. Não certifica que a rotação foi transcrita corretamente de uma figura, não decide isotopia entre dois tangles e não prova equivalência por movimentos de Reidemeister.

## CI

- Planarity **#15**, execução `50205729669`, job `154837650675`: **7 testes aprovados** (`Ran 7 tests`, `OK`). A execução #14 (6 testes) foi intermediária, anterior ao teste de componente planar desconexa.
- A suíte de transcrição orientada **#33**, execução `50205444099`, job `154836686816`: **26 testes aprovados**, incluindo os invariantes de gênero ribbon.

G2 permanece sem homologação geométrica independente.
