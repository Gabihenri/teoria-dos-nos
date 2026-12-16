# Etapa 583-BX — teste linearizado de gauge por blocos sobre F5

**Data:** 16/12/2026  
**Base matemática:** complementos e matrizes de ação certificados nas etapas 583-BS/BT.  
**Estado:** implementação publicada; aguardando CI.

## 1. Objetivo

Investigar se os blocos não adjacentes observados em BT podem ser cancelados, em primeira ordem, por uma mudança de base triangular U=I+N que eleva a bifiltração.

## 2. Linearização

Para N nilpotente e estritamente crescente na ordem parcial das células,
[
(I+N)^{-1}G(I+N)=G+GN-NG+O(N^2).
]
Logo, a correção linear é GN−NG. O script restringe N às entradas entre células que cobrem imediatamente a célula de origem: (i,j)->(i+1,j) e (i,j)->(i,j+1).

## 3. Teste implementado

Para cada bloco atualmente não nulo e proibido de X ou Y, monta-se a aplicação linear local que leva as entradas admissíveis de N à correção GN−NG naquele bloco. A eliminação esparsa exata em F5 verifica se o bloco atual, com sinal oposto, pertence à imagem dessa aplicação. O teste calcula posto e consistência do sistema aumentado.

## 4. Limite lógico importante

Cada bloco é testado separadamente com variáveis locais próprias. As mesmas entradas de N podem participar de mais de um bloco, mas a execução ainda não impõe que essas escolhas coincidam entre blocos diferentes; tampouco controla blocos inicialmente nulos que poderiam ser criados pela correção. Portanto, mesmo que todos os blocos passem, isso não prova a existência de um N global. Se algum bloco falhar até no teste local, isso é uma obstrução para a família restrita de gauges de cobertura testada, não para todos os gauges triangulares.

## 5. Reprodutibilidade

- Script: scripts/borromean_stage583bx_linearized_gauge_f5.py.
- Workflow: .github/workflows/borromean-stage583bx-linearized-gauge-f5.yml.
- Entrada arquivada SHA-256: 819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533.
