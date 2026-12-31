# Etapa 583-CZ.3-AH.7.520-C15 — auditoria cruzada independente das matrizes cup nos ciclos Tor

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7520_c15_crossaudit_tor_cup.py\`

## 1. Motivação

As AH.501 e AH.516 construíram ciclos bar para a contribuição \(\operatorname{Tor}(H_1,\mathbb F_2)\) por procedimentos diferentes. A AH.516 avaliou todos os pares da base de \(H^1(M_i;\mathbb F_2)\), enquanto a AH.501 construiu ciclos adaptados às classes integrais \(x_1,x_2\). Antes de usar as matrizes AH.516 na classificação do anel, fazemos uma auditoria independente.

## 2. Procedimento

O verificador importa a construção de cadeias da AH.501, recompõe cada ciclo e avalia nele todos os cociclos cup dos caracteres explícitos da AH.514. As matrizes obtidas são comparadas entrada a entrada com as matrizes congeladas na AH.516.

## 3. Resultado

A comparação exata confirma:
- M1: duas matrizes \(4\times4\), 32 entradas no total;
- M2: uma matriz \(3\times3\), 9 entradas;
- M3: uma matriz \(3\times3\), 9 entradas.

Todas as 50 entradas coincidem com AH.516. Isso fornece uma verificação independente das avaliações Tor, usando uma segunda construção de cadeias bar.

## 4. Limite lógico

A concordância confirma as avaliações nos ciclos Tor escolhidos. Não prova que esses ciclos, junto com os ciclos de comutadores, gerem todo \(H_2(M_i;\mathbb F_2)\); a AH.517 já mostrou que os produtos \(H^1\smile H^1\) não detectam todas as dimensões. A geração deve ser estabelecida por um argumento de homologia independente das avaliações cup.

**Demonstrado:** concordância exata, entrada por entrada, entre duas construções de ciclos Tor e suas matrizes de avaliação cup.

Verificador: \`verificadores/ah7520_c15_crossaudit_tor_cup.py\`.
