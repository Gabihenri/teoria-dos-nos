# Etapa 309 — Enriquecimento local do ponto-base periférico — 15/12/2026

## Objetivo
Determinar o estabilizador do vértice-base global 0 quando se acrescenta uma célula incidente: uma aresta, um setor triangular ou um flag completo. Também comparar o estabilizador com o subgrupo que fixa a base ordenada de homologia periférica.

## Dados incidentes
O vértice 0 tem seis arestas incidentes:
\[
e02,e03,e05,e06,e20,e21.
\]
Há seis setores triangulares incidentes, indexados por:
\[
(0,1),(0,2),(1,1),(2,3),(3,1),(3,3).
\]
Isso produz 12 flags completos (vértice–aresta–triângulo) contendo o ponto-base.

## Estabilizadores exatos
A Etapa 308 deu:
\[
\operatorname{Stab}_{D_8}(0)=\{0,3\}.
\]
O elemento 3 é o conjugador que ainda sobrevive à marcação pelo vértice isolado.

Ao acrescentar qualquer uma das seis arestas incidentes, o estabilizador cai para:
\[
\operatorname{Stab}_{D_8}(0,e)=\{0\}.
\]
O mesmo ocorre ao acrescentar qualquer um dos seis setores incidentes. Todos os 12 flags completos têm estabilizador trivial.

Portanto, **dentro da ação simplicial finita já certificada**, uma única aresta incidente distinguida é suficiente para eliminar o conjugador residual; não é necessário marcar o flag inteiro. O resultado é uniforme nas seis arestas incidentes e nos seis setores.

## Base periférica ordenada
A ação em \(H_1\) fixa a base ordenada \((\mu_s,\lambda_s)\) nos índices:
\[
\{0,1,6,7\}.
\]
A interseção com o estabilizador do vértice 0 é:
\[
\{0,3\}\cap\{0,1,6,7\}=\{0\}.
\]
Logo, no grupo \(D_8\), exigir simultaneamente que o vértice-base e a base periférica ordenada sejam preservados também elimina o conjugador 3.

Isso é uma afirmação sobre a ação combinatória e a base de homologia já construída; não converte automaticamente a base em meridiano–longitude nomeados no diagrama.

## Auditoria e CI
Script: `scripts/borromean_semisimplicial_basepoint_local_enrichment.py`.

CI [49476766235](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49476766235) success. Log inspecionado confirma:
- estabilizador do ponto: [0,3];
- seis estabilizadores ponto–aresta: todos [0];
- seis estabilizadores ponto–setor: todos [0];
- 12 flags completos, todos com estabilizador trivial;
- índices que fixam a base periférica ordenada: [0,1,6,7];
- interseção com estabilizador do ponto: [0];
- Etapa 309 PASS.

A primeira execução da Etapa 309 falhou por um erro de indexação ao iterar sobre os valores de `cusp.V`; a expressão foi corrigida para iterar diretamente sobre as listas de vértices das faces. A execução subsequente, no run acima, passou integralmente. O run anterior com falha foi 49476659644.

## Limites interpretativos
O resultado identifica o menor enriquecimento entre as opções combinatórias testadas: ponto + uma aresta incidente. Não prova que a aresta seja um arco topologicamente marcado no complemento, nem fornece transporte para o ponto-base do diagrama de Meilhan. Não identifica \(\mu_s\) com algum \(m_i\), e não afirma isotopia ambiente marcada ou realização hiperbólica dos automorfismos.

## Próxima etapa
Etapa 310: examinar a ação do estabilizador trivial do par (vértice-base, aresta incidente) no link de vértices e na orientação da aresta; depois formular o dado mínimo como uma marcação de caminho/raio local e investigar quais dados de colagem do complemento seriam necessários para transportá-lo até a apresentação Wirtinger.
