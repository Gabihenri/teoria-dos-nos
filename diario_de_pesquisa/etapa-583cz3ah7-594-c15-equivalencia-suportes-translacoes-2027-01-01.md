# AH.7.594-C15 — equivalência de suportes por translações inteiras

**Data:** 01/01/2027

## Construção

Para dois segmentos com a mesma direção inteira primitiva canônica \(d\), procura-se \(z\in\mathbb Z^4\) tal que \(p_2+z\) pertença à reta levantada que passa por \(p_1\) com direção \(d\). A indeterminação \(z\mapsto z+kd\) é eliminada escolhendo um representante residual para uma coordenada \(j\) com \(d_j\ne0\), entre \(0\) e \(|d_j|-1\). Como \(d\) é primitivo, essa redução cobre as classes de translações paralelas à reta. As demais coordenadas são verificadas por integralidade exata.

Encontrada a translação, o parâmetro da reta do segundo intervalo é deslocado pelo valor racional \(t\), e os intervalos são comparados por igualdade, inclusão, sobreposição parcial, contato ou disjunção.

## Interpretação

A etapa testa equivalência dos suportes de retas levantadas módulo translações inteiras, para pares de segmentos no cubo fundamental e com direções iguais. A escolha de representante residual torna finita a busca na direção paralela.

## Limites

O teste é pareado e não constrói ainda classes de equivalência transitivas nem prova que a relação computada seja uma partição consistente de todos os segmentos. Também não verifica todas as incidências interiores ou produz a decomposição por arestas maximais. A conclusão permanece restrita à enumeração de segmentos herdada das etapas anteriores.

## Próximo passo

AH.595: auditar reflexividade, simetria e transitividade da equivalência de suportes e consolidar as classes de segmentos no quociente toroidal.
