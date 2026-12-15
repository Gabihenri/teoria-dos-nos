# Etapa 173 — Aplicações dos movimentos de Reidemeister — 14/12/2026

## 1. Objetivo

Aplicar os movimentos de Reidemeister à simplificação de diagramas, distinguindo uma redução local de cruzamentos de uma prova global de trivialidade. Os exemplos centrais são o nó trivial e o nó trevo.

## 2. Número de cruzamentos e simplificação

Para um diagrama \(D\), seja \(c(D)\) seu número de cruzamentos. Os movimentos alteram esse número da seguinte maneira:

- RI: \(c\mapsto c\pm1\);
- RII: \(c\mapsto c\pm2\);
- RIII: \(c\mapsto c\).

Uma sequência de movimentos que reduz \(c(D)\) é uma simplificação do diagrama. Como cada movimento preserva o tipo de nó, qualquer diagrama obtido representa o mesmo nó.

A redução local não precisa ser monotônica em uma sequência geral de equivalência: o teorema de Reidemeister não afirma que dois diagramas equivalentes possam ser conectados por uma sequência na qual o número de cruzamentos nunca aumenta.

## 3. Nó trivial

O diagrama simples de uma única curva fechada sem cruzamentos representa o nó trivial. Uma curva simples no plano limita um disco planar e, considerada em \(S^3\), é o unknot.

Consequentemente, se um diagrama de uma componente pode ser transformado por movimentos de Reidemeister em um círculo sem cruzamentos, então o nó é trivial. A prova decorre diretamente da preservação da classe de isotopia por cada movimento.

Uma volta local removível por RI pode ser eliminada. A existência de uma volta removível é uma condição suficiente para essa redução local, mas a ausência de uma volta visível não prova não trivialidade.

## 4. Nó trevo: o que a simplificação local mostra

O diagrama padrão do trevo tem três cruzamentos. No desenho padrão, não há uma volta local isolada a remover por RI nem um par local de cruzamentos cancelável por RII. Um movimento RIII pode alterar a disposição local de três ramos, sem alterar o número de cruzamentos.

Isso descreve apenas a ausência de reduções imediatas naquele diagrama. Não prova que o trevo seja não trivial, nem prova por si só que seu número mínimo de cruzamentos seja três.

Uma sequência de Reidemeister mais longa pode, em princípio, aumentar o número de cruzamentos antes de reduzi-lo. Portanto, não se pode excluir a trivialidade apenas examinando movimentos redutores disponíveis no desenho inicial.

## 5. Três tarefas distintas

1. **Simplificar um diagrama:** encontrar movimentos que reduzam \(c(D)\).
2. **Provar trivialidade:** exibir uma sequência finita de movimentos que leve o diagrama ao círculo sem cruzamentos.
3. **Provar não trivialidade:** demonstrar que nenhuma sequência de movimentos o leva ao diagrama do unknot.

O teorema de Reidemeister caracteriza a equivalência, mas não fornece automaticamente um algoritmo eficiente para decidir quando um diagrama é trivial. Invariantes são ferramentas úteis para provar que dois nós não são equivalentes.

## 6. Consequência para o número mínimo de cruzamentos

O número mínimo \(c(K)\) é definido pelo mínimo de \(c(D)\) entre todos os diagramas do tipo \(K\). Se encontramos um diagrama com \(n\) cruzamentos, obtemos apenas a cota superior
\[
c(K)\leq n.
\]

Para provar igualdade, também é necessária uma cota inferior, isto é, uma demonstração de que nenhum diagrama do mesmo nó tem menos de \(n\) cruzamentos. A etapa atual não estabelece essa cota para o trevo.

## 7. Classificação e ressalvas

- **Demonstrado por construção:** um diagrama redutível ao círculo por RI–RIII representa o nó trivial.
- **Observação diagramática:** o trevo padrão tem três cruzamentos e não apresenta redução imediata por RI ou RII.
- **Não demonstrado nesta etapa:** a não trivialidade do trevo e a minimalidade de seu diagrama de três cruzamentos.
- **Limitação metodológica:** ausência de redução local não equivale a prova de não trivialidade.
- **Originalidade/prioridade:** nenhuma reivindicação; resultados introdutórios padrão.

## 8. Referências preliminares

- C. Livingston, *Knot Theory*, Carus Mathematical Monographs 24, 1993 — diagramas, movimentos de Reidemeister e exemplos introdutórios.
- C. C. Adams, *The Knot Book: An Elementary Introduction to the Mathematical Theory of Knots*, edição revista — diagramas e exemplos de nós.
- D. Rolfsen, *Knots and Links*, Publish or Perish — fundamentos diagramáticos e invariantes.
- J. W. Alexander, “On types of knotted curves”, *Annals of Mathematics* 28 (1927), 562–567.

Bibliografia preliminar e não exaustiva. As afirmações de minimalidade e não trivialidade serão tratadas com provas específicas em etapas posteriores.

## 9. Próxima etapa

Etapa 174 — Orientação de diagramas, sinais de cruzamento e número de torção (writhe). Fixaremos convenções de orientação e examinaremos por que o writhe não é invariante sob todos os movimentos de Reidemeister, preparando a construção de invariantes polinomiais.
