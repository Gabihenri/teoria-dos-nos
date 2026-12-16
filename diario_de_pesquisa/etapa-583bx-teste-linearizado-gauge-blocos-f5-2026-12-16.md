# Etapa 583-BX — teste linearizado de gauge por blocos sobre F5

**Data:** 16/12/2026  
**Base:** complementos e matrizes de ação certificados nas etapas 583-BS/BT.  
**Estado:** homologada; CI específica aprovada.

## 1. Objetivo e linearização

Investigar se os blocos não adjacentes observados em BT podem ser cancelados, em primeira ordem, por uma mudança de base triangular U=I+N que eleva a bifiltração. Para N nilpotente:
[
(I+N)^{-1}G(I+N)=G+GN-NG+O(N^2).
]
O programa restringe N às entradas entre células que cobrem imediatamente a célula de origem: (i,j)->(i+1,j) e (i,j)->(i,j+1).

## 2. Resultados

Foram testados 29 blocos proibidos atualmente não nulos:
- **x:** 10/10 blocos são canceláveis isoladamente na linearização.
- **y:** 18/19 blocos são canceláveis isoladamente.
- Entradas não nulas atuais nesses blocos: 310 para x e 741 para y.

A única falha está no bloco de y com origem (0,0) e destino (4,1), de formato 58×75. Ele contém 14 entradas não nulas, mas nenhuma variável de gauge da família de cobertura imediata tem efeito linear não nulo sobre esse bloco. Assim, o posto de correção é 0 e o posto do sistema aumentado é 1: esse bloco não pode ser cancelado dentro da família restrita testada.

## 3. Interpretação e limites

O resultado mostra que 28 dos 29 blocos podem ser cancelados se cada bloco receber variáveis locais independentes. Isso não é uma solução global: as mesmas entradas de N podem influenciar vários blocos, e esta etapa não impõe consistência entre as soluções locais. Também não controla blocos inicialmente nulos que poderiam ser criados pela correção.

A falha do bloco y:(0,0)->(4,1) é uma obstrução apenas para gauges com suporte nos arcos de cobertura imediata. Não é uma obstrução para todo N triangular que eleva a bifiltração. O próximo passo deve ampliar o suporte permitido de N e, sobretudo, montar um único sistema acoplado para todas as equações de blocos.

A primeira execução continha um erro de indexação na extração das linhas do termo NG. O erro foi corrigido e a homologação abaixo corresponde à execução posterior corrigida.

## 4. Reprodutibilidade

- Script: scripts/borromean_stage583bx_linearized_gauge_f5.py.
- Workflow: .github/workflows/borromean-stage583bx-linearized-gauge-f5.yml.
- CI específica: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49707057098, aprovada.
- Artefato: borromean-stage583bx-linearized-gauge-f5, ID 16958421355; SHA-256 1744b171a6ac1b2827524a8657ae08c889700c46dfcffb686831bef74c460055.
- Entrada arquivada SHA-256: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
