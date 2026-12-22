# AH.7.680 — primeiro homeomorfismo PL explícito de uma 3-bola relativa à fronteira

**Data:** 22/12/2026  
**Branch:** main

## Modelo geométrico

Considere o tetraedro padrão
[
T=\operatorname{conv}\{v_0,v_1,v_2,v_3\},
]
com (v_0=(0,0,0)), (v_1=(1,0,0)), (v_2=(0,1,0)), (v_3=(0,0,1)). Escolhemos dois pontos estritamente interiores:
[
p=(1/4,1/4,1/4),\qquad q=(1/5,1/5,1/5).
]
Cada ponto tem coordenadas barycêntricas estritamente positivas relativamente aos quatro vértices, logo está no interior de (T).

A subdivisão estrelada de (T) por (p) contém os quatro tetraedros
[
[v_0,v_1,v_2,p], [v_0,v_1,v_3,p],[v_0,v_2,v_3,p], [v_1,v_2,v_3,p].
]
A subdivisão por (q) tem a mesma lista combinatória. Ambas são triangulações da mesma 3-bola (T), e a fronteira é o subcomplexo formado pelos quatro vértices originais e suas faces.

## Aplicação PL

Define-se a aplicação simplicial por
[
v_i\mapsto v_i (i=0,1,2,3),\qquad p\mapsto q.
]
Estendendo afimmente em cada tetraedro da subdivisão, obtemos (h:T\to T). Como a aplicação combinatória identifica bijetivamente os quatro tetraedros e preserva a orientação em cada um, as aplicações afins colam nas faces comuns e formam um homeomorfismo PL. A fronteira de (T) é fixa ponto a ponto, pois todos os seus vértices são fixos e o mapa é afim em cada face.

Portanto, pela AH.678, (h) admite uma isotopia ambiente com suporte em (T), relativa à fronteira.

## Implementação e teste

Foi acrescentado a `scripts/tests/test_pl_ball_map.py` um caso concreto que verifica:
- quatro tetraedros na subdivisão fonte e alvo;
- bijeção de vértices;
- os quatro vértices de fronteira fixos;
- preservação de orientação nos quatro tetraedros;
- deslocamento não trivial do vértice interior (p\mapsto q).

A auditoria usa coordenadas racionais exatas.

## Escopo e limite

Este é um exemplo efetivo de homeomorfismo PL de uma 3-bola fixando sua fronteira, e não apenas uma hipótese abstrata. **Não é ainda um movimento Reidemeister R1**: não há arco/tangle embutido no tetraedro cuja configuração inicial e final sejam identificadas com os patches R1 anteriores. Essa correspondência geométrica e a construção de um mapa que realize o curl continuam abertas. Nenhuma conclusão sobre R2/R3 ou G2 é reivindicada.

## Classificação

Homeomorfismo PL relativo à fronteira demonstrado para o exemplo explícito. A isotopia ambiente decorre do princípio de Alexander AH.678. O teste computacional audita o mapa simplicial e seus dados geométricos, sob a triangulação explícita descrita acima.

## CI

CI **Verify oriented tangle transcription #91**, execução `51064367279`, job `157668534246`: `Ran 129 tests in 0.074s`, `OK`, conclusão `success`.
