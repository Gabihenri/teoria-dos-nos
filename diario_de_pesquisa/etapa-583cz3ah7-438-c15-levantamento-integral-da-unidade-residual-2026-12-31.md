# Etapa 583-CZ.3-AH.7.438-C15 — obstrução CRT aos levantamentos puros das outras direções

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch de referência:** `main`  
**Escopo:** continuação exclusiva da frente C15 de torção de Whitehead.

> **Desambiguação editorial:** já existe no repositório um registro AH.7.438, datado de 17/12/2026, sobre agregação de resíduos por componentes de suporte (`etapa-583cz3ah7-438-component-residual-aggregation-2026-12-17.md`). Este registro usa o qualificador **C15** e não altera nem substitui aquela etapa. A identificação inequívoca exige título, data e caminho, além do código numérico.

## 1. Objetivo

A AH.7.437 identificou a avaliação de (F=F_3^{(4)}) em condutor 15 como (zeta_{15}^3eta_4). O capítulo 30, seção 30.14, já observou a identidade integral
[
F=t^3(eta_4-N),qquad N=1+t+cdots+t^{14},
]
de modo que (G=t^{-3}F=eta_4-N) é uma unidade de (mathbb Z[C_{15}]) com avaliações ((1,1,1,eta_4)) nos quatro componentes racionais.

A etapa atual não repete essa construção. Ela testa se as outras duas direções da base real ((eta_2,eta_4,u_5)) admitem levantamentos igualmente puros, com valor 1 nos três componentes não selecionados. O cálculo mede diretamente uma obstrução de colagem integral.

## 2. Mapa de avaliação racional

Seja
[
R=mathbb Z[t]/(t^{15}-1),qquad
mathcal A=mathbb Q[t]/(t^{15}-1).
]
A decomposição racional é
[
mathcal Acong
mathbb Q[t]/(Phi_1)	imes
mathbb Q[t]/(Phi_3)	imes
mathbb Q[t]/(Phi_5)	imes
mathbb Q[t]/(Phi_{15}).
]
Usamos, em cada fator, a base de potências (1,t,ldots,t^{arphi(d)-1}). O mapa que envia os coeficientes de um representante (P(t)=sum_{j=0}^{14}c_jt^j) ao vetor concatenado de restos módulo ((Phi_1,Phi_3,Phi_5,Phi_{15})) é uma matriz inteira (M) de ordem 15.

A redução polinomial exata fornece
[
oxed{det M=30375=3^5,5^3
e0.}
]
Logo o mapa é um isomorfismo sobre (mathbb Q), mas não uma mudança de base unimodular sobre (mathbb Z). A unicidade do representante racional de grau menor que 15 permite testar se um alvo componente a componente possui levantamento em (R): basta resolver (Mc=b) e verificar se (cinmathbb Z^{15}).

## 3. Direção (eta_2): ausência de levantamento puro

A unidade real
[
eta_2=(1+t)(1+t^{-1})=2+t+t^{-1}
]
no componente de condutor 15 é representada por (2+t+t^{14}). Considere o alvo puro
[
b_{eta_2}=(1,1,1,eta_2),
]
isto é, valor 1 nos componentes de condutores 1, 3 e 5 e valor (eta_2) no componente de condutor 15.

A solução única de (Mc=b_{eta_2}) é o polinômio
[
P_{eta_2}(t)=
rac{5+2t-t^4-t^5-t^6-t^9-t^{10}-t^{11}+2t^{14}}{3}.
]
A substituição e a redução módulo cada (Phi_d) verificam exatamente o alvo. Como os coeficientes não são todos inteiros, não existe (Pin R) com avaliações exatamente ((1,1,1,eta_2)).

## 4. Direção (u_5): ausência de levantamento puro

A unidade do subcampo de condutor 5 é
[
u_5=1+t^3+t^{-3}.
]
No componente (Phi_5), sua representação é (1+t^3+t^2). Considere o alvo
[
b_{u_5}=(1,1,u_5,1),
]
com valor 1 nos componentes de condutores 1, 3 e 15.

A solução racional única é
[
egin{aligned}
P_{u_5}(t)=rac1{15}(&13-2t+3t^2+3t^3-2t^4-2t^5-2t^6\
&+3t^7+3t^8-2t^9-2t^{10}-2t^{11}+3t^{12}+3t^{13}-2t^{14}).
end{aligned}
]
Novamente, a redução exata confirma o alvo, mas os coeficientes não são inteiros. Portanto não existe levantamento em (R) com avaliações exatamente ((1,1,u_5,1)).

## 5. Comparação com a direção (eta_4)

A direção (eta_4) é diferente. O elemento
[
U_4=eta_4-N
=3+2t+t^2-t^4-t^5-t^6-t^7-t^8-t^9-t^{10}-t^{11}+t^{13}+2t^{14}
]
tem coeficientes inteiros e avaliações exatamente
[
(1,1,1,eta_4).
]
Além disso, (U_4=t^{-3}F), logo é unidade de (R), não apenas elemento integral. Assim, a AH.7.437/AH.7.438-C15 distingue uma direção que possui levantamento integral puro de duas direções cujos levantamentos puros são obstruídos pela rede de colagem.

## 6. Interpretação e limites

O determinante (3^5 5^3) mostra por que a decomposição racional não é uma decomposição integral: o mapa de avaliação tem índice não trivial entre as redes de coeficientes. Os dois cálculos acima provam a inexistência dos levantamentos **com os valores exatos especificados**. Não provam que não existam levantamentos após multiplicar os alvos por raízes da unidade compatíveis, nem determinam o subgrupo completo de unidades globais.

Em particular, não se conclui que (eta_2) ou (u_5) não apareçam em (operatorname{Wh}(C_{15})). Conclui-se somente que não podem ser isoladas nos respectivos fatores com todos os outros valores iguais a 1. A etapa seguinte deve enumerar as torções por raízes da unidade nos quatro componentes e identificar quais alvos ajustados pertencem à imagem integral de (R). Só então será possível determinar a rede de colagem relevante e testar se os levantamentos obtidos são unidades.

## 7. Classificação epistemológica

- **Demonstrado por álgebra racional exata:** (det M=3^5 5^3).
- **Demonstrado por resolução linear exata:** os únicos representantes racionais dos alvos puros (b_{eta_2}) e (b_{u_5}) têm denominadores 3 e 15, respectivamente.
- **Demonstrado:** não existem levantamentos integrais com os dois conjuntos exatos de avaliações especificados.
- **Demonstrado anteriormente:** (U_4=eta_4-Nin R^	imes) é levantamento puro da direção (eta_4).
- **Em aberto:** levantamentos após torções compatíveis por raízes da unidade; imagem integral completa; unidade/inversibilidade dos eventuais levantamentos; base integral de (operatorname{Wh}(C_{15})); coordenadas integrais completas da torção.
- **Computação/CI:** o cálculo é uma resolução linear simbólica exata; nesta etapa não se declara execução de script do repositório nem CI remota.

## 8. Fontes e encadeamento

- AH.7.405–406 — unidade residual e avaliações ciclotômicas.
- AH.7.434–436 — relação, independência e base integral de unidades reais.
- AH.7.437 — fatoração (F(zeta_{15})=zeta_{15}^3eta_4).
- Capítulo 30, especialmente §§30.14–30.16 — levantamento integral da direção (eta_4).
- Davis–Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf.

Não se faz alegação de originalidade ou prioridade.
