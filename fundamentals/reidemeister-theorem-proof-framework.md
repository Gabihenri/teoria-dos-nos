# Teorema de Reidemeister: enunciado, hipóteses e mecanismo da prova

## 1. Convenções

Um **diagrama regular** de enlace é a projeção de uma união finita de curvas fechadas suaves (ou poligonais, após suavização local) no plano, com:
- apenas pontos duplos transversais como singularidades da projeção;
- nenhum ponto triplo;
- em cada cruzamento, informação explícita de qual ramo passa por cima.

Diagramas são considerados até isotopia plana que preserve a estrutura de cruzamentos. Um diagrama representa um enlace tame em (S^3), usualmente visto como curvas em (mathbb R^3cup{infty}).

## 2. Enunciado

**Teorema de Reidemeister.** Dois diagramas regulares representam enlaces ambientemente isotópicos em (S^3) se, e somente se, um pode ser transformado no outro por uma sequência finita de:
1. isotopias planas;
2. movimentos de Reidemeister dos tipos I, II e III.

A informação de sobre/baixo deve ser respeitada durante cada movimento.

## 3. Os três movimentos

- **Tipo I (R1):** introduz ou remove uma volta com um único cruzamento.
- **Tipo II (R2):** introduz ou remove um par de cruzamentos por passagem local de um arco sobre outro.
- **Tipo III (R3):** desloca um arco através de um cruzamento formado por outros dois arcos; três cruzamentos persistem, mas a configuração local muda.

R1 altera o número de cruzamentos em uma unidade; R2 em duas; R3 preserva-o. Logo, o número de cruzamentos de um diagrama não é, por si só, invariante do enlace.

## 4. Por que os movimentos são suficientes — esboço geométrico

A direção de suficiência é a parte substantiva. Considere uma isotopia ambiente entre dois enlaces tame. Escolhe-se uma projeção genérica e perturba-se a isotopia, sem alterar seus extremos, para que a família de projeções seja genérica em um parâmetro temporal.

Fora de um conjunto finito de instantes excepcionais, as projeções são diagramas regulares e variam por isotopia plana. Em um instante excepcional genérico, ocorre uma única degenerescência local de codimensão um. Após excluir degenerescências simultâneas por uma perturbação genérica, os eventos possíveis são:
- nascimento ou morte de uma pequena alça: R1;
- tangência de dois ramos: R2;
- passagem de um ramo pelo ponto de cruzamento de outros dois: R3.

Assim, a isotopia de enlaces induz uma sequência finita de isotopias planas e movimentos R1–R3.

**Direção inversa:** cada movimento é realizado em uma pequena bola tridimensional, mantendo o enlace fixo fora dela, e corresponde a uma deformação local sem corte nem auto-interseção do enlace espacial. Portanto, não altera sua classe de isotopia ambiente.

Este é um esboço do argumento de genericidade/transversalidade. Uma prova formal completa exige formular o espaço de projeções e justificar a classificação das singularidades de codimensão um; essa formalização fica como tarefa de aprofundamento, não como se já estivesse demonstrada neste arquivo.

## 5. Consequências imediatas

1. Uma propriedade de diagramas define um invariante de enlaces somente se permanecer inalterada sob isotopia plana e R1, R2, R3.
2. O número mínimo de cruzamentos entre todos os diagramas de um enlace é um invariante (número de cruzamentos), embora o número de cruzamentos de um diagrama particular não seja.
3. Para provar que uma expressão diagramática é um invariante, deve-se verificar explicitamente os três movimentos ou construir uma teoria equivalente que garanta essa invariância.

## 6. Cuidado com enlaces emoldurados

Para enlaces emoldurados, a equivalência depende da convenção de framing. O movimento R1 altera o framing associado ao diagrama; por isso, em teorias de isotopia regular ou de enlaces emoldurados, R1 pode ser excluído ou tratado com correção explícita. Não misturar o teorema usual para enlaces não emoldurados com essas variantes.

## 7. Questões de verificação

- Desenhar cada movimento com todos os padrões relevantes de sobre/baixo.
- Formalizar a redução de uma isotopia genérica a eventos locais.
- Separar isotopia plana, isotopia regular e isotopia ambiente.
- Usar os movimentos para provar a invariância dos primeiros exemplos de invariantes diagramáticos.

## 8. Estatuto

O teorema é um resultado clássico da teoria dos nós. O texto registra seu enunciado e um esboço explicativo; não reivindica novidade nem substitui uma demonstração topológica completa.
