# Etapa 583-CZ.3-AH.7.398 — fechamento da exatidão em grau 2 do cone candidato

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Correção da lacuna registrada na etapa 397

A etapa 397 interrompeu corretamente a conclusão em grau 2 porque a igualdade das projeções, isoladamente, não controla a fibra. Nesta etapa, a fibra é tratada diretamente e a exatidão em grau 2 é demonstrada.

Considere
[
R=\mathbb Z[t]/(t^7-1),\quad N=1+t+\cdots+t^6,\quad I=\ker\varepsilon.
]
A diferencial é
[
d_2(a,b)=(Na+(1+t)b,\;-(1-t^2)b)
]
e
[
d_3(x,y)=((1-t^4)x+2y,\;-Ny).
]

## 2. Parametrização integral completa de ker(d₂)

Se ((a,b)\in\ker d_2), a segunda coordenada dá
[
(1-t^2)b=0.
]
Como (t^2) percorre todos os elementos de (C_7), o núcleo dessa multiplicação é (\mathbb ZN). Logo (b=kN), com (k\in\mathbb Z).

A primeira coordenada torna-se
[
Na+(1+t)kN=(\varepsilon(a)+2k)N=0,
]
portanto
[
\varepsilon(a)=-2k.
]
Assim, todo elemento do núcleo, e somente ele, tem a forma
[
(a,kN),\qquad a\in R,\quad\varepsilon(a)=-2k.
]

## 3. Construção explícita de preimagem por d₃

Dado ((a,kN)\in\ker d_2), escolha
[
y=-k\in R
]
(o elemento constante). Então
[
-Ny=kN.
]
Além disso,
[
\varepsilon(a-2y)=\varepsilon(a)+2k=0,
]
logo (a-2y\in I).

Como (t^4) é gerador de (C_7), temos
[
(1-t^4)R=I.
]
Existe, portanto, (x\in R) tal que
[
(1-t^4)x=a-2y.
]
Consequentemente,
[
d_3(x,y)=((1-t^4)x+2y,\;-Ny)=(a,kN).
]
Isso prova (\ker d_2\subseteq\operatorname{im}d_3). A inclusão inversa decorre de (d_2d_3=0). Portanto
[
oxed{\ker d_2=\operatorname{im}d_3.}
]

A fibra não foi inferida a partir de uma igualdade de projeções: a preimagem foi construída para cada elemento arbitrário do núcleo.

## 4. Estado do complexo candidato

Com as demonstrações já registradas:
- grau 0: (d_1) é sobrejetiva;
- grau 1: (\ker d_1=\operatorname{im}d_2), usando (N-(1+t)(t+t^3+t^5)=1);
- grau 2: (\ker d_2=\operatorname{im}d_3), pela construção acima;
- grau 3: (d_4) é injetiva e (\ker d_3=\operatorname{im}d_4), conforme o argumento da etapa 397.

Logo, **para as matrizes explicitamente escritas e sob as convenções algébricas adotadas**, o complexo é exato como complexo de grupos abelianos. Como os mapas são multiplicações por elementos de (R), as igualdades de núcleos e imagens são também igualdades de submódulos (R).

## 5. Consequência condicional de contratibilidade

O termo inferior (C_0\cong R) é projetivo e (d_1) é sobrejetiva. Pelo lema de cisão demonstrado na etapa 396, a exatidão de um complexo finito de módulos projetivos implica que ele é split-exato e contratível (R)-linearmente.

Portanto, o cone algébrico candidato é contratível sobre (R), **se** as matrizes forem de fato o cone relativo de um mapa de cadeias corretamente derivado e se a convenção semilinear estiver implementada como indicado. Esta conclusão algébrica não identifica, por si, o mapa com uma equivalência celular geométrica.

## 6. Limites e próximas tarefas

1. Formalizar as identidades e as preimagens num script reprodutível, com testes inteiros.
2. Reexaminar a derivação do mapa semilinear e do cone, verificando todos os twists e convenções de módulos.
3. Construir ou citar uma equivalência celular geométrica efetiva que induza esse mapa.
4. Só então transportar a contração para o complexo relativo geométrico e calcular a torção em (\operatorname{Wh}(C_7)).

Nenhuma CI foi executada nesta etapa. A exatidão algébrica do complexo candidato está demonstrada; a realização geométrica e o cálculo da torção específica permanecem em aberto.
