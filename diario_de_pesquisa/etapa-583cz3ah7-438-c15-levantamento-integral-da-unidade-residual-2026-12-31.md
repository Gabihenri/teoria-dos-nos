# Etapa 583-CZ.3-AH.7.438-C15 — levantamento integral da unidade residual no componente de condutor 15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch de referência:** `main`  
**Escopo:** continuação exclusiva da frente C15 de torção de Whitehead.

> **Desambiguação editorial:** o repositório já contém um registro AH.7.438, datado de 17/12/2026, sobre agregação de resíduos por componentes de suporte (`etapa-583cz3ah7-438-component-residual-aggregation-2026-12-17.md`). Este registro usa o qualificador **C15** e não altera, substitui nem reinterpreta aquela etapa. Os códigos numéricos AH, isoladamente, não identificam univocamente os documentos deste repositório; título, data e caminho fazem parte da identificação.

## 1. Objetivo

A AH.7.437 provou a fatoração
[
F(zeta_{15})=zeta_{15}^{3}eta_4,
]
onde
[
F=F_3^{(4)}=(1+t+t^2+t^3)^2-(1+t+cdots+t^{14})
]
é uma unidade de (R=mathbb Z[t]/(t^{15}-1)), e (eta_4) pertence à base integral ((eta_2,eta_4,u_5)) de (E(mathbb Q(zeta_{15})^+)/{pm1}), homologada na AH.7.436.

A pergunta desta etapa é se a raiz de unidade (zeta_{15}^3) pode ser removida simultaneamente nas quatro componentes racionais por uma unidade trivial do próprio anel de grupo. O objetivo é construir um levantamento integral explícito de (eta_4), sem afirmar ainda que foi construída uma base integral completa de (operatorname{Wh}(C_{15})).

## 2. Normalização global

Como (t) é uma unidade de (R), também o é
[
G=t^{-3}F=t^{12}F.
]
A unidade (G) é definida no anel integral (R), não apenas no produto racional de componentes. Sua augmentation permanece 1, pois (tmapsto1) na componente trivial.

## 3. Avaliações nas quatro componentes

A decomposição racional é
[
mathbb Q[C_{15}]cong
mathbb Q	imesmathbb Q(zeta_3)	imes
mathbb Q(zeta_5)	imesmathbb Q(zeta_{15}).
]
Usamos as avaliações já estabelecidas na AH.7.406 e a identidade da AH.7.437:
[
F(1)=1,quad F(zeta_3)=1,quad
F(zeta_5)=zeta_5^3,quad
F(zeta_{15})=zeta_{15}^3eta_4.
]
Multiplicar por (t^{-3}) multiplica cada avaliação em (zeta_d) por (zeta_d^{-3}). Consequentemente,
[
egin{aligned}
G(1)&=1,\
G(zeta_3)&=zeta_3^{-3}=1,\
G(zeta_5)&=zeta_5^{-3}zeta_5^3=1,\
G(zeta_{15})&=zeta_{15}^{-3}zeta_{15}^3eta_4=eta_4.
end{aligned}
]
Portanto, a avaliação racional de uma unidade integral explícita (Gin R^	imes) é exatamente
[
oxed{(1,1,1,eta_4).}
]

## 4. Consequência integral

A classe de (G) em (K_1(R)), e sua imagem em (operatorname{Wh}(C_{15})), fornece um levantamento integral da unidade real (eta_4) no componente de condutor 15, com componentes triviais nos condutores 1, 3 e 5. Em particular, para esta direção específica, a raiz (zeta_{15}^3) que aparecia na AH.7.437 é removida por uma unidade trivial (t^{-3}) do anel de grupo.

Este é um resultado mais forte do que uma igualdade apenas em (mathbb Q(zeta_{15})^	imes): o levantamento (G) é uma unidade do anel integral (R), pois é produto de duas unidades integrais, (t^{-3}) e (F).

## 5. Limites que permanecem

A construção não prova que os levantamentos análogos de (eta_2) e (u_5) existam com componentes triviais nos outros fatores. Tampouco determina o índice da imagem integral de (operatorname{Wh}(C_{15})) no produto dos reticulados de unidades reais dos componentes ciclotômicos.

Assim, ainda não se pode identificar a imagem de (G) com um vetor de uma base integral completa de (operatorname{Wh}(C_{15})). O que fica provado é a existência de um elemento integral cuja avaliação racional é pura na direção (eta_4). A classe de (G) é não trivial e de ordem infinita, pois difere de (F) por (t^{-3}), unidade trivial no quociente de Whitehead, e AH.7.432 já provou essa propriedade para ([F]^{-1}).

A fronteira externa de Mayer–Vietoris e a classe ([P_{(1,1-x)}]-[R]in K_0(R)) são objetos distintos desta classe em (operatorname{Wh}(C_{15})). A presente etapa não usa nem altera a conclusão condicional sobre a fronteira.

## 6. Classificação epistemológica

- **Demonstrado algebricamente:** (G=t^{-3}Fin R^	imes).
- **Demonstrado algebricamente:** a avaliação de (G) nas componentes de condutores (1,3,5,15) é ((1,1,1,eta_4)).
- **Demonstrado:** a classe de (G) em (operatorname{Wh}(C_{15})) é a mesma classe de (F), pois (t^{-3}) é trivial no quociente.
- **Em aberto:** levantamentos integrais equivalentes para as demais direções; índice do reticulado integral global; base integral de (operatorname{Wh}(C_{15})); coordenadas integrais completas da torção.
- **Computação/CI:** a demonstração é algébrica e usa identidades exatas já documentadas nas AH.7.405–406 e AH.7.437. Nenhum script foi executado nesta etapa e nenhuma CI remota é declarada.

## 7. Fontes e encadeamento

- AH.7.405 — construção de (F_3^{(4)}) e inverso integral explícito.
- AH.7.406 — avaliações de (F) nos componentes ciclotômicos.
- AH.7.436 — base integral de (E(mathbb Q(zeta_{15})^+)/{pm1}).
- AH.7.437 — identidade (F(zeta_{15})=zeta_{15}^3eta_4).
- Davis–Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6, para o enquadramento da torção de mapas entre espaços lens: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf.

Não se faz alegação de originalidade ou prioridade.
