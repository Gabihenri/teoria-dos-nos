# Etapa 583-CZ.3-AH.7.448-C15 — significado topológico da torção nas autoequivalências de L(15,1)

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Pergunta

A AH.7.447-C15 determinou, para as autoaplicações de grau (+1) de (L(15,1)),
[
	au_1=	au_{14}=0,qquad
	au_4=	au_{11}=(0,-2,0,3)
]
na base integral de (operatorname{Wh}(C_{15})) construída na AH.7.446-C15.

Esta etapa interpreta a diferença topologicamente. O objetivo é distinguir três níveis que não devem ser confundidos: classe de homotopia, classe de homotopia simples e classe de homeomorfismo.

## 2. As quatro classes homotópicas

Pela AH.7.419, os multiplicadores admissíveis são as quatro raízes de
[
a^2equiv1pmod{15}:
quad a=1,4,11,14.
]
Pelo Teorema 2.31(1) de Lück, a aplicação
[
e	imesdeg:[L(15,1),L(15,1)]longrightarrow
mathbb Z/15	imesmathbb Z
]
é injetiva. Portanto, entre mapas com os pares ((a,1)), os quatro multiplicadores representam quatro classes de homotopia distintas.

Além disso, como (a) é unidade módulo 15 e o grau é (+1), os mapas considerados são equivalências homotópicas. A classificação citada é mais forte do que a mera distinção algébrica dos endomorfismos de (C_{15}): ela garante que não há duas classes de mapas com o mesmo multiplicador e o mesmo grau.

## 3. A involução agrupa as classes em pares

A conjugação complexa simultânea
[
c(z_1,z_2)=(overline z_1,overline z_2)
]
desce a um homeomorfismo de (L(15,1)), tem grau (+1) e induz (gmapsto g^{-1}). Com a classificação homotópica, a AH.7.417–418 conclui que os mapas de multiplicadores opostos têm a mesma torção.

Assim, a partição relevante para a torção é
[
{1,14},qquad{4,11}.
]
A torção é constante em cada par, mas assume valores diferentes nos dois pares.

## 4. Quais dessas equivalências são homeomorfismos?

Lück, Teorema 2.37, dá a classificação por representações: dois espaços lens (L(V)) e (L(W)) são homeomorfos se, e somente se, existe um automorfismo do grupo cíclico que torna as representações ortogonais isomorfas.

No caso de uma autoaplicação de (L(15;1,1)), a representação complexa que define a ação tem pesos ((1,1)). Um automorfismo com expoente (a) transforma esses pesos em ((a,a)). Como representações ortogonais reais, cada peso complexo pode ser substituído pelo seu oposto; logo a condição para a representação transformada ser isomorfa à original é
[
{a,-a}={1,-1}quad	ext{em }mathbb Z/15,
]
isto é,
[
oxed{aequivpm1pmod{15}.}
]

Portanto, entre as quatro classes de equivalências homotópicas:
- (a=1) e (a=14) admitem representantes homeomorfismos: a identidade e a conjugação complexa;
- (a=4) e (a=11) não admitem representantes homeomorfismos.

A segunda afirmação é sobre a classe de homotopia: se houvesse um homeomorfismo com multiplicador 4 ou 11, a condição de representações do Teorema 2.37 seria violada.

## 5. A torção detecta a obstrução à simplicidade

Todo homeomorfismo entre complexos CW finitos é uma equivalência simples (resultado de Chapman, usado também na teoria de torção de Whitehead). Logo sua torção de Whitehead é zero.

Na base integral (([V_1],[V_2],[V_3],[V_4])), a AH.7.447-C15 fornece:
[
oxed{
	au_1=	au_{14}=(0,0,0,0),qquad
	au_4=	au_{11}=(0,-2,0,3).
}
]
Consequentemente:
- as classes (a=1,14) são simples, pois possuem representantes homeomorfismos;
- as classes (a=4,11) não são simples, pois sua torção é não nula;
- a classe ((0,-2,0,3)) tem ordem infinita, não sendo uma obstrução de torção finita.

A torção não distingue os dois membros de cada par de sinal. Ela distingue, neste conjunto de quatro classes, a órbita que contém homeomorfismos da órbita que não contém nenhum homeomorfismo.

## 6. Diagrama lógico

[
egin{array}{c}
	ext{quatro multiplicadores }1,4,11,14\
Downarrow 	ext{classificação homotópica}\
	ext{quatro classes de equivalência homotópica}\
Downarrow 	ext{involução }amapsto-a\
{1,14}quadertquad{4,11}\
Downarrow 	ext{classificação de homeomorfismos e torção}\
egin{array}{c|c}
{1,14}&{4,11}\
	ext{homeomorfismos disponíveis}&	ext{nenhum homeomorfismo}\
	au=0&	au=(0,-2,0,3)
e0
end{array}
end{array}
]

## 7. O que o resultado não afirma

1. Não afirma que a torção, isoladamente, classifique todas as classes de homotopia de autoaplicações de espaços lens.
2. Não afirma que toda equivalência homotópica não simples tenha torção de ordem infinita em outros grupos.
3. Não generaliza a condição (a=pm1) para lens spaces com pesos ou parâmetros diferentes.
4. Não substitui a classificação de homeomorfismos de Lück por um critério baseado somente na torção.

A conclusão é específica de (L(15;1,1)) e do conjunto das quatro classes de grau (+1) aqui calculadas.

## 8. Conclusão

O caso (C_{15}) fornece uma separação concreta entre homotopia e homotopia simples. As quatro autoequivalências de grau (+1) são distintas como classes homotópicas; a inversão agrupa-as em dois pares. Um par contém homeomorfismos e tem torção nula. O outro não contém homeomorfismos e tem torção não nula de ordem infinita.

Assim, neste caso, a torção de Whitehead funciona como obstrução efetiva à existência de um representante simples na classe de homotopia. O resultado não é uma classificação geral, mas uma interpretação topológica completa da comparação algébrica AH.7.447-C15.

## 9. Referências

- Wolfgang Lück, *A Basic Introduction to Surgery Theory*, Teorema 2.31(1), classificação homotópica de espaços lens, e Teorema 2.37, classificação de homeomorfismos por representações: https://www.math.uni-bonn.de/people/lueck/data/ictp.pdf.
- AH.7.417–418 — realização geométrica da inversão e classificação por multiplicador e grau.
- AH.7.446-C15 — base integral de (operatorname{Wh}(C_{15})).
- AH.7.447-C15 — comparação das torções das quatro autoaplicações.
- F. T. Farrell? Não se acrescenta referência secundária não verificada; a simplicidade de homeomorfismos é atribuída a Chapman, conforme a referência citada por Lück no Teorema 2.1(5).

**Classificação:** argumento dedutivo a partir dos teoremas de classificação citados e dos cálculos já certificados nas etapas anteriores. Não houve nova execução de CI nesta etapa. Não se faz alegação de originalidade ou prioridade.
