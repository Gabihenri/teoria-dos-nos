# AH.7.681 — transporte de arco PL próprio sob homeomorfismo da 3-bola

**Data:** 22/12/2026  
**Branch:** main

## Modelo

Usamos o tetraedro (T=\operatorname{conv}(v_0,v_1,v_2,v_3)) e os pontos interiores
[
p=(1/4,1/4,1/4),\qquad q=(1/5,1/5,1/5).
]
As subdivisões estreladas de (T) por (p) e (q) têm quatro tetraedros correspondentes. O mapa PL da AH.680 fixa os quatro vértices de fronteira e envia (p\mapsto q).

Marcamos agora os arcos poligonais próprios
[
\gamma_p=[v_0,p]\cup[p,v_1],\qquad
\gamma_q=[v_0,q]\cup[q,v_1].
]
Como (p,q\in\operatorname{int}(T)), os segmentos abertos de cada arco estão no interior de (T); os extremos (v_0,v_1) pertencem à fronteira. Cada arco é simples e está contido no 1-esqueleto da triangulação correspondente.

## Transporte

A aplicação simplicial envia a sequência de vértices ((v_0,p,v_1)) exatamente para ((v_0,q,v_1)). Sua extensão afim em cada aresta leva (gamma_p) em (gamma_q). A fronteira da bola permanece fixa ponto a ponto.

Portanto, temos um homeomorfismo PL relativo à fronteira que transporta um arco próprio explícito. Pelo princípio de Alexander AH.678, existe uma isotopia ambiente com suporte em (T) que realiza esse transporte.

## Implementação

Atualizado `scripts/verify_pl_ball_map.py`:
- o certificado aceita sequências de vértices para arcos marcados fonte e alvo;
- exige que cada sequência seja simples (sem vértices repetidos), tenha pelo menos uma aresta e use somente arestas do 1-esqueleto;
- verifica que a aplicação de vértices leva exatamente cada caminho fonte ao caminho alvo.

Atualizado `scripts/tests/test_pl_ball_map.py` com:
- transporte positivo do arco ((0,4,1)\mapsto(0,4,1)), interpretando o vértice 4 como (p\mapsto q);
- rejeição de caminho-alvo incompatível.

## Limites

Este exemplo demonstra transporte de um arco próprio por um homeomorfismo PL relativo à fronteira. **Não é um movimento R1**: os arcos inicial e final têm o mesmo padrão combinatório de dois segmentos e não apresentam a criação/remoção de um curl no diagrama. Também não certifica que a projeção escolhida produz o padrão R1. O próximo passo é construir triangulações e um mapa PL que transportem efetivamente o patch R1 com a projeção e os dados over/under controlados.

A hipótese de que as duas subdivisões são triangulações da mesma 3-bola é explícita e justificada pela subdivisão estrelada do tetraedro convexo. G2 permanece sem homologação.

## Classificação

Homeomorfismo PL relativo à fronteira com transporte de arco próprio, demonstrado no exemplo racional. Isotopia ambiente segue da AH.678. Não reivindica realização de Reidemeister I.

## CI

CI **Verify oriented tangle transcription #93**, execução `51064674103`, job `157669584966`: `Ran 130 tests in 0.050s`, `OK`, conclusão `success`.
