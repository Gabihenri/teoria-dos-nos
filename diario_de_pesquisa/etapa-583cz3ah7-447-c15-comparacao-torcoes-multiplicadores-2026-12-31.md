# Etapa 583-CZ.3-AH.7.447-C15 — comparação das torções nas duas órbitas de multiplicadores

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Questão e dados já estabelecidos

Para autoaplicações de grau (+1) de (L(15,1)), a congruência de admissibilidade é
[
a^2equiv1pmod{15}.
]
As soluções são (a=1,4,11,14), em duas órbitas pela relação de sinal:
[
{1,14},qquad{4,11}.
]
Não se recalculam aqui os mapas celulares nem a unidade residual do representante (a=4). Usamos:
- a construção de cadeia do caso (a=4) e a unidade residual (F=F_3^{(4)}), nas AH.7.405–406 e AH.7.436–437;
- a prova de que ([F]^{-1}) tem ordem infinita e as suas coordenadas na base integral da AH.7.446-C15;
- a simetria de inversão e a classificação homotópica das AH.7.417–418.

## 2. Representante (a=1)

O mapa identidade
[
operatorname{id}:L(15,1)longrightarrow L(15,1)
]
tem multiplicador (a=1) e grau (+1). Sua torção de Whitehead é zero, pois a identidade é uma equivalência simples:
[
oxed{	au_1=0.}
]

Pela injetividade da classificação por multiplicador e grau (AH.7.418), qualquer mapa de grau (+1) com multiplicador (1) é homotópico à identidade. Portanto, a conclusão não depende da escolha do representante celular.

## 3. Representante (a=4)

Para o mapa celular construído com multiplicador (a=4), a convenção de Davis–Kirk usada no estudo identifica a torção com
[
	au_4=[F]^{-1},qquad F=F_3^{(4)}.
]
A AH.7.446-C15 construiu a base integral
[
([V_1],[V_2],[V_3],[V_4])
]
de (operatorname{Wh}(C_{15})congmathbb Z^4), e obteve
[
[F]=(0,2,0,-3).
]
Logo
[
oxed{	au_4=(0,-2,0,3).}
]
Em particular, (	au_4
e0) e tem ordem infinita.

A classificação por multiplicador e grau garante que todo mapa de grau (+1) com multiplicador (4) pertence à mesma classe de homotopia do representante construído. Assim, sua torção é a mesma, com a identificação usual do grupo fundamental e a convenção fixada.

## 4. Multiplicadores opostos

Pela conjugação complexa simultânea nos espaços lens, o multiplicador (a) é pareado com (-a), preservando o grau. As AH.7.417–418 provam que mapas de mesmo multiplicador e grau são homotópicos e que a composição com esse homeomorfismo simples não altera a classe de torção. Portanto:
[
	au_{14}=	au_1=0,qquad
	au_{11}=	au_4=(0,-2,0,3).
]

## 5. Comparação final

As quatro torções, na base integral da AH.7.446-C15, são:
[
oxed{
egin{array}{c|c|c}
a & 	ext{órbita de sinal} & 	au_a\ hline
1 & {1,14} & (0,0,0,0)\
14 & {1,14} & (0,0,0,0)\
4 & {4,11} & (0,-2,0,3)\
11 & {4,11} & (0,-2,0,3)
end{array}}
]

As duas órbitas têm torções distintas:
[
oxed{	au_1
e	au_4.}
]
A diferença é exatamente a classe infinita ([F]^{-1}). Portanto, no caso (C_{15}), a torção distingue as duas órbitas de multiplicadores admissíveis, embora permaneça invariável dentro de cada órbita de sinal.

## 6. Alcance e ressalvas

**Concluído nesta etapa:**
1. torção zero para a órbita ({1,14});
2. torção ((0,-2,0,3)) para a órbita ({4,11});
3. distinção entre as duas órbitas por uma classe de ordem infinita;
4. independência da escolha de representantes celulares, sob a classificação homotópica por multiplicador e grau já registrada.

**Não afirmado:** esta comparação não estabelece uma fórmula geral para grupos cíclicos compostos arbitrários, nem para outros alvos (L(15,q')). O resultado refere-se às autoaplicações de grau (+1) de (L(15,1)), com as convenções e identificações explicitadas.

A etapa usa resultados matemáticos anteriores e não declara uma nova execução de CI. A verificação remota de workflows deve ser relatada separadamente.

Não se faz alegação de originalidade ou prioridade.
