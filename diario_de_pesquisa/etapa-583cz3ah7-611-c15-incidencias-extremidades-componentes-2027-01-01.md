# AH.7.611-C15 — compatibilidade das extremidades e incidências no quociente

**Data:** 01/01/2027  
**Estado:** implementação registrada; homologação condicionada à CI específica.

## Objetivo

Relacionar os extremos das componentes conexas das uniões finitas de intervalos às classes de vértices no quociente por \(\mathbb Z^4\), preservando a multiplicidade de incidências (aresta, slot).

## Método

Para cada classe de suporte traduzido, os intervalos são alinhados a um representante comum e unidos exatamente sobre \(\mathbb Q\). Cada extremo de componente é rastreado até um extremo de um segmento de entrada que o testemunha. O ponto testemunha é então reduzido módulo \(\mathbb Z^4\) e associado ao registro de incidência original.

A incidência é identificada pelo par (índice do segmento, slot 0/1), de modo que laços no quociente não percam a distinção entre seus dois extremos. Para cada classe toroidal, o verificador conta testemunhos de extremos de componentes, incidências de fronteira e multiplicidades de slots.

## Critério

Cada extremo de componente deve possuir ao menos um testemunho exato de extremo de segmento na mesma classe toroidal e o mesmo par (segmento, slot) deve estar presente na enumeração de incidências. As classes são agrupadas por igualdade exata em \(T^4\), não por aproximação numérica.

## Limites

- A auditoria trata apenas os segmentos finitos enumerados em AH.583 e as componentes de intervalos da família finita.
- Um extremo de componente que coincide com um vértice toroidal não demonstra que a componente seja uma aresta maximal do quociente.
- Multiplicidade de slots não determina, por si só, o link topológico do vértice nem as aplicações de colagem de faces.
- Não se afirma completude do 1-esqueleto, estrutura CW global ou resolução da torção de Whitehead.

## Classificação

**Verificado computacionalmente, condicionado à CI:** rastreamento exato dos extremos das componentes e sua correspondência com incidências finitas (segmento, slot) no quociente.  
**Em aberto:** links locais completos, colagem global e maximalidade das arestas toroidais.

## Próximo passo

AH.612-C15: comparar as incidências locais dos vértices sob a involução afim e verificar a preservação das multiplicidades de slots, sem inferir completude global.

## Correção técnica posterior

A CI inicial identificou que a escolha do extremo original (p ou q) estava assumindo implicitamente a orientação do vetor diretor canônico. Essa hipótese não é válida quando a orientação do segmento e a do representante canônico diferem. O verificador foi corrigido para comparar os parâmetros racionais de p e q na direção canônica e selecionar explicitamente o endpoint que realiza o extremo inferior ou superior. A homologação permanece condicionada à nova CI.
