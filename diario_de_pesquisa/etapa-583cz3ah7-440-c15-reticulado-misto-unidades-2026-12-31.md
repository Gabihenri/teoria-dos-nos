# Etapa 583-CZ.3-AH.7.440-C15 — reticulado integral das combinações mistas de unidades

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Verificador:** `verificadores/ah7440_c15_mixed_unit_lattice.py`

> **Desambiguação editorial:** o código AH.7.440 já aparece em um registro de 17/12/2026 relativo a outro tema. Este documento é identificado como AH.7.440-C15 e não altera o registro anterior.

## 1. Objetivo e normalização

A AH.7.439-C15 mostrou que os alvos puros ((1,1,1,\eta_2)) e ((1,1,u_5,1)) não admitem levantamentos integrais, mesmo após ajustes independentes por raízes da unidade. Isso não exclui levantamentos de produtos mistos.

Nesta etapa fixamos a normalização sem torções adicionais nos componentes:
[
\Psi(a,b,c)=(1,1,1,\eta_2^a\eta_4^b u_5^c)
]
na ordem de condutores (1,3,5,15). O problema é determinar
[
L=\{(a,b,c)\in\mathbb Z^3:\Psi(a,b,c)\text{ possui levantamento em }R=\mathbb Z[C_{15}]\}.
]
Como as componentes são unidades e a aplicação (Psi) é multiplicativa, o conjunto (L) é um subgrupo de (mathbb Z^3). A AH.7.440-C15 determina-o para esta normalização. Não afirma ainda a classificação com torções independentes arbitrárias nos quatro componentes.

## 2. Componentes e mapa integral

No componente de condutor 15 usamos
[
\eta_2=2+t+t^{14},\qquad
u_5=1+t^3+t^{12}
\quad\pmod{\Phi_{15}(t)}.
]
A unidade (eta_4) tem o levantamento integral unitário (U_4=\eta_4-N), (N=1+t+\cdots+t^{14}), já construído nas AH.7.436–438-C15.

A matriz de avaliação (M), que leva os coeficientes de (P(t)) aos restos em ((\Phi_1,\Phi_3,\Phi_5,\Phi_{15})), satisfaz
[
\det M=30375=3^5\cdot5^3.
]
Para cada alvo normalizado existe um único representante racional de grau menor que 15; ele pertence a (R) se e somente se seus 15 coeficientes forem inteiros.

## 3. Redução finita dos expoentes

O cálculo exato fornece levantamentos para (eta_2^4) e (u_5^8), bem como para seus inversos. Os polinômios são:

[
\begin{aligned}
P_{4,0}(t)={}&47+37t+16t^2-4t^3-18t^4-23t^5-19t^6\\
&-12t^7-12t^8-19t^9-23t^{10}-18t^{11}\\
&-4t^{12}+16t^{13}+37t^{14},
\end{aligned}
]
e
[
\begin{aligned}
P_{0,8}(t)={}&13+5t-2t^2+4t^3+5t^4-6t^5-10t^6\\
&-2t^7-2t^8-10t^9-6t^{10}+5t^{11}\\
&+4t^{12}-2t^{13}+5t^{14}.
\end{aligned}
]
Os representantes dos expoentes opostos ((-4,0)) e ((0,-8)) também têm coeficientes inteiros. A multiplicação cíclica módulo (t^{15}-1) verifica exatamente
[
P_{4,0}P_{-4,0}=1,\qquad
P_{0,8}P_{0,-8}=1.
]
Logo esses levantamentos são unidades de (R). Consequentemente, a pertença a (L) depende apenas de (a\pmod4) e (c\pmod8).

Isso reduz a determinação completa do subgrupo no plano ((a,c)) a 32 casos, não a uma busca limitada arbitrariamente de expoentes.


Os inversos integrais usados na certificação têm, na base \(1,t,\ldots,t^{14}\), os vetores de coeficientes:
\[
\begin{aligned}
P_{-4,0}:&\ (36545,-35746,33385,-29565,24453,-18272,11293,-3820,\\
&\qquad -3820,11293,-18272,24453,-29565,33385,-35746),\\
P_{0,-8}:&\ (13,-2,5,-10,-2,-6,4,5,5,4,-6,-2,-10,5,-2),\\
P_{-2,-4}:&\ (479,-468,437,-387,320,-239,148,-50,-50,148,-239,320,-387,437,-468).
\end{aligned}
\]
A multiplicação cíclica de cada par de vetores de expoentes opostos é exatamente \((1,0,\ldots,0)\), não apenas uma igualdade de avaliações nos fatores ciclotômicos.

## 4. Enumeração dos 32 resíduos

A resolução racional exata dos 32 alvos ((1,1,1,\eta_2^a u_5^c)), (0\le a<4), (0\le c<8), encontra somente:
[
(a,c)\equiv(0,0)\quad\text{ou}\quad(2,4)
\pmod{(4,8)}.
]
O segundo caso tem levantamento
[
\begin{aligned}
P_{2,4}(t)={}&17+12t+6t^2+5t^3+t^4-8t^5-13t^6\\
&-11t^7-11t^8-13t^9-8t^{10}+t^{11}\\
&+5t^{12}+6t^{13}+12t^{14}.
\end{aligned}
]
O alvo de expoentes opostos ((-2,-4)) também tem levantamento integral, e a multiplicação cíclica verifica
[
P_{2,4}(t)P_{-2,-4}(t)=1
\quad\text{em }\mathbb Z[t]/(t^{15}-1).
]
Portanto (P_{2,4}) é unidade, não apenas elemento integral.

Como os únicos resíduos admissíveis são ((0,0)) e ((2,4)), e os levantamentos de ((4,0)) e ((0,8)) são unidades, o subgrupo exato é
[
L_{\eta_2,u_5}=\langle(4,0),(2,4)\rangle\subset\mathbb Z^2.
]
O índice é
[
[\mathbb Z^2:L_{\eta_2,u_5}]
=\left|\det\begin{pmatrix}4&2\\0&4\end{pmatrix}\right|
=16.
]
A condição equivalente é
[
a\equiv0\pmod2,\qquad c\equiv0\pmod4,
\qquad \frac a2+\frac c4\equiv0\pmod2.
]

## 5. Inclusão da direção \(\eta_4\)

Como (U_4=\eta_4-N\) é uma unidade integral, qualquer potência inteira de (eta_4) admite levantamento. Multiplicando os levantamentos anteriores por (U_4^b), obtemos o reticulado normalizado completo:
[
\boxed{
L=\langle(4,0,0),(2,0,4),(0,1,0)\rangle
\subset\mathbb Z^3,
}
]
onde as coordenadas são ((a,b,c)) para (eta_2^a\eta_4^b u_5^c). Seu índice em (mathbb Z^3) é 16.

Cada gerador possui levantamento unitário explícito. Assim, para esta normalização, o critério de integralidade coincide com o critério de existência de levantamento unitário.

## 6. Classificação epistemológica

- **Demonstrado por redução algébrica exata:** (det M=30375) e unicidade do representante racional.
- **Verificado computacionalmente por enumeração exaustiva finita:** os 32 resíduos ((a\bmod4,c\bmod8)) e a lista exata dos dois resíduos admissíveis.
- **Verificado por multiplicação exata em (R):** os levantamentos de (eta_2^4), (u_5^8), (eta_2^2u_5^4) e seus inversos são unidades.
- **Conclusão para a normalização definida:** (L=\langle(4,0,0),(2,0,4),(0,1,0)\rangle), de índice 16.
- **Em aberto:** classificação após ajustes independentes por raízes da unidade para combinações mistas; relação deste reticulado com a imagem completa de (K_1(R)); coordenadas da torção residual em uma base integral de (operatorname{Wh}(C_{15})); comparação dos multiplicadores.
- **CI:** foi adicionado workflow específico; a aprovação remota deve ser conferida separadamente. O verificador usa somente a biblioteca padrão e aritmética racional exata.

## 7. Próximos passos

1. Estender o cálculo ao quociente multiplicativo de unidades permitindo todos os ajustes de raízes da unidade, sem confundir a normalização atual com o caso geral.
2. Relacionar o índice 16 às colagens internas de Milnor e à imagem efetiva de (K_1(A)\oplus K_1(B)).
3. Transportar a fatoração ciclotômica de (F_3^{(4)}) ao reticulado integral global e obter coordenadas verificáveis em (operatorname{Wh}(C_{15})).
4. Retomar a auditoria da fronteira externa sem identificar sua imagem com a classe residual de Whitehead.

A classe de (F_3^{(4)}) permanece não trivial e de ordem infinita (AH.7.432). Esta etapa fornece uma descrição integral de um subgrupo normalizado de levantamentos, mas não declara resolvida a torção de (C_{15}).

Não se faz alegação de originalidade ou prioridade.
