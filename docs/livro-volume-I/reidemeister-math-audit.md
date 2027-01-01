# Auditoria matemática dos diagramas de Reidemeister — Volume I

**Escopo:** TN-V-006, TN-V-007 e TN-V-008.  
**Estado:** auditoria geométrica preliminar registrada e reproduzida em CI; aprovação editorial independente ainda pendente.

## 1. Reidemeister I — TN-V-006

O SVG codifica uma única curva imersa com uma única autointerseção declarada. As derivadas das duas cúbicas que chegam ao ponto repetido (915,270) são (120,-75) e (60,60). Seu determinante é 11700, não nulo. Portanto, o cruzamento é transversal no modelo local. O verificador agora deriva esses vetores diretamente das cúbicas do SVG. A revisão das exportações de produção também detectou e corrigiu a posição da seta de orientação: ela agora está na extremidade real do arco completo, e não no fim do redesenho parcial do sobrepassante.

A lacuna branca identifica o ramo subpassante; o redesenho do primeiro ramo identifica o sobrepassante. A figura mostra uma das variantes de curl. A variante espelhada/sinal oposto não está apresentada em painel separado e deve ser acrescentada se a exposição do capítulo exigir as duas possibilidades.

**Limite:** a checagem de tangentes não é uma prova automatizada de que o SVG inteiro tem exatamente uma autointerseção; a inspeção do traçado completo e da isotopia relativa à fronteira permanece necessária.

## 2. Reidemeister II — TN-V-007

O ramo horizontal é o sobrepassante nos dois cruzamentos. O ramo inferior é uma curva de Bézier cúbica em cada aproximação.

- Cruzamento esquerdo: ponto (900,300), parâmetro t=1/2 no primeiro arco cúbico; tangente do subpassante igual a (60,270).
- Cruzamento direito: ponto (1242.5,300), parâmetro t=1/2 no segundo arco cúbico; tangente do subpassante igual a (75,-270).
- Tangente do sobrepassante: (1,0) nos dois pontos.

Os determinantes orientados são +270 e −270, portanto os sinais são opostos para a convenção de orientação indicada. Uma tentativa de recálculo posterior alterou incorretamente as coordenadas; a avaliação correta dos pontos médios de Bézier confirma os valores originais (900 e 1242,5), agora testados explicitamente pelo verificador. Os dois cruzamentos são transversais. As lacunas estão centradas nos dois pontos e o arco horizontal permanece contínuo por cima.

O autor confirmou visualmente no site público que a correção de layout deixou o rótulo Before livre e separou os extremos direitos.

## 3. Reidemeister III — TN-V-008

A auditoria computacional usa os vértices efetivos dos caminhos lineares do SVG, preenchendo apenas as pequenas lacunas gráficas pelos seus extremos para recuperar o traço subjacente. As coordenadas abaixo são as interseções calculadas dessas poligonais, não pontos arredondados escolhidos a priori. As interseções calculadas são:

| Estado | Par | Ponto aproximado |
|---|---|---:|
| Before | A-B | (230,250) |
| Before | B-C | (340.299,309.851) |
| Before | A-C | (450,250) |
| After | A-C | (1030,370) |
| After | B-C | (1139.213,309.882) |
| After | A-B | (1250,370) |

Em cada estado, cada par de ramos tem exatamente uma interseção transversal. A ordem dos cruzamentos ao longo de cada ramo é invertida:
- Before: A vê B,C; B vê A,C; C vê B,A.
- After: A vê C,B; B vê C,A; C vê A,B.

A ordem espacial de alturas é mantida como A acima de B acima de C. As lacunas estão nos ramos subpassantes. O ponto triplo é somente o evento da projeção crítica intermediária, não uma interseção dos três ramos no enlace em R³.

## 4. Verificação automatizada

O script verificadores/reidemeister_diagram_geometry.py executa as checagens descritas para transversalidade local RI, sinais opostos RII e contagem/ordem de cruzamentos RIII. A execução CI é reproduzível e não substitui a demonstração topológica completa.

## 5. Conclusão editorial

- RI: modelo local transversal; revisar a variante espelhada e confirmar ausência de autointerseções adicionais no SVG completo.
- RII: dados de sobre/baixo e sinais opostos coerentes; correção visual confirmada pelo autor.
- RIII: contagem, transversalidade, ordem ao longo dos ramos e altura A>B>C coerentes no modelo poligonal; inspeção visual pública pós-correção ainda precisa de confirmação independente.

Nenhum dos três diagramas está liberado para submissão apenas com base nestas verificações. A aprovação final depende de revisão matemática independente e da conferência dos arquivos de produção PDF/EPS.
