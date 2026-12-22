# AH.7.713 — obstrução à realização do arco R1 como gráfico de uma projeção linear

**Data:** 22/12/2026  
**Branch:** main

## Motivação

Uma possível estratégia para construir uma isotopia PL explícita seria encontrar uma direção linear (w\in\mathbb R^3) na qual o arco poligonal final da AH.683 fosse estritamente monótono. Nesse caso, o arco seria um gráfico sobre sua projeção em (w), e poderia ser tratado por uma construção de isotopia de gráficos.

Esta etapa verifica exatamente se tal direção existe.

## Dados

Os vértices do arco final são
[
egin{aligned}
p_0&=(-1/2,3/2,0),&p_1&=(0,2,1),\
p_2&=(2,0,1),&p_3&=(0,0,0),\
p_4&=(2,2,-1),&p_5&=(5/2,1,2).
end{aligned}
]
Multiplicando por 2 os vetores dos cinco segmentos, obtemos
[
v_1=(1,1,2),quad v_2=(2,-2,0),quad
v_3=(-2,0,-1),quad v_4=(2,2,-1),quad
v_5=(1,-2,6).
]

## Certificado exato de obstrução

Existe a relação linear positiva
[
10v_1+13v_2+32v_3+12v_4+4v_5=0.
]
A verificação coordenada a coordenada é:
[
egin{aligned}
x:&quad10+26-64+24+4=0,\
y:&quad10-26+0+24-8=0,\
z:&quad20+0-32-12+24=0.
end{aligned}
]

Suponha que existisse (w\in\mathbb R^3) tal que
[
w\cdot v_i>0quad(i=1,\ldots,5).
]
Tomando o produto escalar da relação positiva com (w), teríamos
[
0=w\cdot(10v_1+13v_2+32v_3+12v_4+4v_5)>0,
]
uma contradição.

Logo, **não existe direção linear cuja coordenada seja estritamente crescente ao longo dos cinco segmentos do arco final**.

## Interpretação

A estratégia particular de representar o arco inteiro como gráfico de uma projeção linear monótona está excluída para esta parametrização e esta subdivisão.

Isto não é uma obstrução à existência de isotopia ambiente. Um arco PL pode ser não-monótono em toda direção linear e ainda ser não-entalhado. A relação acima apenas impede essa construção simplificada por um único eixo de projeção.

## Próxima rota

A construção deve usar uma subdivisão adicional e/ou uma decomposição em subarcos, com direções locais diferentes, ou uma triangulação explícita de uma bola comum. Qualquer certificado futuro deve verificar a geometria global e fixar a fronteira; não se deve inferir isotopia apenas da ausência de nós ou da existência de vizinhanças regulares individuais.

## Natureza

Certificado algébrico exato de impossibilidade de uma estratégia específica. Não é uma obstrução topológica ao movimento R1, não prova entanglement e não homologa G2.
