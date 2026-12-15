# Etapa 225 — Produto cup com coeficientes triviais: cálculo topológico e limite dos sistemas locais — 15/12/2026

## 1. Pergunta e correção de escopo

A Etapa 224 sugeriu investigar produtos cup para distinguir os módulos bidimensionais associados a (D_8,Q_8,S_3). Antes de tentar esse cálculo, é necessário separar duas operações diferentes:

- o produto cup com coeficientes triviais,
  (H^1(G;\mathbb Z)\times H^1(G;\mathbb Z)\to H^2(G;\mathbb Z));
- o produto cup com coeficientes locais,
  (H^1(G;V)\times H^1(G;W)\to H^2(G;V\otimes W)),
  que depende de uma diagonal celular equivariante e da ação tensorial.

A resolução de Fox da Etapa 219 é uma resolução efetiva porque a apresentação foi identificada com uma espinha assférica do exterior dos Borromeanos. Isso torna legítimo calcular cohomologia de grupo pelo complexo celular. Não fornece, por si só, uma fórmula de produto cup: para isso é preciso especificar uma aproximação diagonal (ou usar um teorema topológico que determine o produto).

Esta etapa calcula rigorosamente o produto cup trivial usando a topologia do exterior do enlace e registra o que ainda falta para os coeficientes locais.

## 2. Cohomologia integral de baixa dimensão

Seja (M=S^3\setminus\operatorname{int}N(L)) o exterior do enlace Borromeano (L), com três componentes. Pela identificação assférica da Etapa 219, (M\simeq K(G,1)).

A abelianização é
[
G_{\mathrm{ab}}\cong\mathbb Z^3,
]
com base dada pelas três classes meridianas. Assim,
[
H^1(G;\mathbb Z)\cong\mathbb Z^3.
]
O exterior tem característica de Euler zero e tipo de homotopia de complexo finito bidimensional. Como (H^0\cong\mathbb Z), (H^1\cong\mathbb Z^3), e (H^3=0), obtemos (\operatorname{rank}H^2=2). A etapa 219/220 já fornece o complexo celular integral que confirma esse cálculo.

## 3. O produto cup em grau um

Para o exterior de um enlace orientado, o produto cup de duas classes meridianas em (H^1(M;\mathbb Z)), avaliado em classes de (H_2(M;\mathbb Z)) representadas por superfícies de Seifert relativas, é determinado pelos números de ligação entre componentes distintas. Em particular, os produtos entre classes meridianas distintas desaparecem quando todos os números de ligação par a par são zero; o quadrado de uma classe de grau um também é zero sobre (mathbb Z), pois o produto cup é anticomutativo em grau um e (H^2) não tem 2-torção.

O enlace Borromeano é algébrico-par a-parmente não ligado:
[
\operatorname{lk}(L_i,L_j)=0\qquad(i\ne j).
]
Logo, para os três geradores meridianos (\mu_1,\mu_2,\mu_3),
[
\mu_i\smile\mu_j=0
\quad\text{para todos }i,j.
]
Por bilinearidade,
[
\boxed{\smile:H^1(G;\mathbb Z)\times H^1(G;\mathbb Z)\longrightarrow H^2(G;\mathbb Z)
\text{ é identicamente zero}.}
]

O resultado não diz que a topologia do complemento é trivial. O enlace Borromeano possui interação de ordem superior: o produto cup binário não detecta a ligação coletiva, enquanto produtos de Massey de comprimento três são o instrumento clássico para captá-la (com as condições de definição e a indeterminação usuais).

## 4. O que este cálculo não resolve

A conclusão acima é para coeficientes triviais. Ela não determina os produtos
[
H^1(G;V)\times H^1(G;W)\to H^2(G;V\otimes W)
]
para os módulos bidimensionais de (D_8,Q_8,S_3). A diagonal necessária deve ser (G)-equivariante no recobrimento universal, e a ação em (V\otimes W) deve ser tratada com a convenção esquerda/direita consistente com a resolução de Fox.

Também não se deve inferir que todos os produtos cup locais sejam nulos a partir do caso trivial. A diagonal e os coeficientes locais podem produzir mapas diferentes.

Para a próxima etapa, a tarefa correta é construir ou importar uma diagonal celular explícita para a espinha assférica de Wirtinger, transportar essa diagonal pelas equivalências de complexos já documentadas e só então avaliar os produtos locais. Uma alternativa é derivar uma fórmula de Fox de segunda ordem e provar que ela coincide com a diagonal escolhida.

## 5. Verificações algébricas reproduzíveis

O script `scripts/borromean_cup_trivial.py` verifica:
1. os dois relatores da apresentação de dois geradores auxiliares têm soma de expoentes zero em cada gerador;
2. o diferencial (d_1:C_1\to C_0) se anula após aplicar a augmentação, como esperado para o cálculo de (H_1);
3. o complexo finito tem números de células ((1,3,2)) e característica de Euler zero;
4. a matriz de ligação do enlace Borromeano tem diagonal zero e entradas fora da diagonal zero;
5. a matriz que representa o produto cup em (H^1\times H^1), determinada pelo teorema topológico citado, é a matriz nula.

O script audita os dados finitos e a conclusão matricial. A identificação do cup com a matriz de ligação é um fato topológico usado explicitamente, não uma inferência feita pelo programa.

## 6. Classificação das conclusões

**Demonstrado nesta etapa, usando a topologia do exterior:**
- (H^1(G;\mathbb Z)\cong\mathbb Z^3);
- (H^2(G;\mathbb Z)\cong\mathbb Z^2);
- o produto cup (H^1\times H^1\to H^2) com coeficientes triviais é zero.

**Não calculado:**
- produtos cup com coeficientes locais para os módulos de (D_8,Q_8,S_3);
- a diagonal celular explícita em coordenadas de Fox;
- produtos de Massey locais ou a estrutura A-infinito;
- se produtos locais separam representações com dimensões cohomológicas iguais.

Nenhuma alegação de originalidade ou prioridade. A bibliografia permanece preliminar.

## 7. Referências

- R. H. Fox, “Free differential calculus. I. Derivation in the free group ring”, *Annals of Mathematics* 57 (1953), 547–560.
- D. Rolfsen, *Knots and Links*, Publish or Perish, 1976 — exteriores de enlaces, meridianos, números de ligação e superfícies de Seifert.
- K. S. Brown, *Cohomology of Groups*, Graduate Texts in Mathematics 87, Springer, 1982 — cohomologia de grupos e produtos cup.
- Etapa 219 deste diário — identificação da apresentação com uma espinha assférica do exterior dos Borromeanos.

## 8. Próxima etapa

Construir uma diagonal celular ou uma fórmula de Fox de segunda ordem para o complexo assférico, começando por coeficientes triviais como teste de consistência e depois estendendo-a aos módulos locais. Não apresentar produtos locais até que a diagonal e as convenções estejam explicitamente verificadas.
