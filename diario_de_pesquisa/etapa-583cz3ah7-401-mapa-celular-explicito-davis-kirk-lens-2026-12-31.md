# Etapa 583-CZ.3-AH.7.401 — mapa celular explícito para L(7,1) → L(7,2)

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Fonte e convenções

Foi consultada a seção 11.6 de James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, subseção “Torsion and lens spaces”, especialmente o Teorema 11.35 e as equações (11.8)–(11.10). A referência constrói uma aplicação celular entre espaços lens, levanta-a aos recobrimentos universais e deduz as componentes do mapa de cadeias.

Usamos (p=7), domínio (L(7,1)), contradomínio (L(7,2)), inversos (r=1) e (r'=4), e ação induzida no grupo fundamental (g\mapsto(g')^a), com (a=2).

Atenção: a identificação dos anéis de grupo na referência é específica: o anel do domínio é identificado com (Lambda=\mathbb Z[t]/(t^7-1)) por (g\mapsto t^a), enquanto o do contradomínio usa (g'\mapsto t). Assim, as diferenciais escritos no diagrama da referência são:
[
\partial_3=t^a-1=t^2-1,\quad \partial_2=N,\quad
\partial_1=t^{ar}-1=t^2-1
]
no domínio, e
[
\partial'_3=t-1,\quad \partial'_2=N,\quad
\partial'_1=t^{r'}-1=t^4-1
]
no contradomínio. Essa convenção não deve ser confundida com o modelo anterior que usava um twist semilinear de forma diferente.

## 2. Componente em grau 1

A fórmula (11.8) da referência dá
[
F_1=1+t^{r'}+t^{2r'}+\cdots+t^{(q'ar-1)r'}.
]
Como (q'ar=2\cdot2\cdot1=4) e (r'=4),
[
F_1=1+t^4+t^8+t^{12}
=1+t^4+t+t^5
]
em (Lambda).

## 3. Componentes em graus 2 e 3

A equação (11.9) permite
[
F_2=F_1+\xi(1-t).
]
Escolhemos a representante simples (\xi=0), isto é,
[
F_2=F_1.
]

A equação (11.10) dá
[
F_3=(1+t+\cdots+t^{a-1})F_2+\beta N.
]
Com (a=2), escolhemos (\beta=-1), obtendo
[
F_3=(1+t)F_1-N=t-t^3+t^5.
]
Sua augmentação é
[
\varepsilon(F_3)=1-1+1=1.
]
Pela identificação da classe fundamental do recobrimento universal descrita na referência, isso dá grau (+1).

## 4. Verificação das equações de cadeia

Em (\Lambda=\mathbb Z[t]/(t^7-1)), as componentes acima satisfazem:
[
(t^4-1)F_1=t^2-1,
]
[
NF_1=NF_2=4N,
]
[
(t-1)F_3=(t^2-1)F_2.
]
A última igualdade também decorre diretamente da definição (F_3=(1+t)F_2-N), pois ((t-1)N=0) e ((t-1)(1+t)=t^2-1).

As identidades foram conferidas por redução exata dos expoentes módulo 7 e comparação dos coeficientes inteiros. Esta etapa não declara execução de CI nem adiciona certificado automatizado ao repositório.

## 5. Consequência topológica

O Teorema 11.35 de Davis–Kirk afirma que, para uma unidade (a) com (a^2q'\equiv\pm q\pmod p), existe uma equivalência homotópica com a ação (g\mapsto(g')^a). Aqui
[
a^2q'=2^2\cdot2=8\equiv1=q\pmod7.
]
A referência constrói a aplicação celular e ajusta seu grau por modificações locais de grau (\pm p), obtendo grau (+1). Portanto, a existência da equivalência de grau (+1) com multiplicador (2) está fundamentada no teorema e sua prova.

As componentes (F_1,F_2,F_3) acima são uma escolha concreta compatível com as equações de cadeia da referência e com augmentação superior 1. O próximo trabalho é transportar cuidadosamente essas convenções para os complexos do capítulo 20 e construir o cone correto, sem reutilizar automaticamente o cone das etapas 395–398.

## 6. Estado epistemológico

- Existência de equivalência homotópica (L(7,1)\to L(7,2)) induzindo (g\mapsto(g')^2), grau (+1): teorema clássico com construção por teoria de obstruções e modificação de grau, citado e aplicado.
- Fórmulas celulares (F_1,F_2,F_3): derivadas das equações (11.8)–(11.10) da referência, com escolhas explícitas (\xi=0,\beta=-1).
- Identidades de cadeia para as componentes escolhidas: verificadas algebricamente.
- Identificação com o mapa semilinear e o cone candidato das etapas 395–398: ainda não estabelecida; as convenções de identificação dos anéis são diferentes.
- Torção específica em (\operatorname{Wh}(C_7)): permanece em aberto.

## Referência

James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6, “Torsion and lens spaces”, Teorema 11.35 e equações (11.8)–(11.10). PDF: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf
