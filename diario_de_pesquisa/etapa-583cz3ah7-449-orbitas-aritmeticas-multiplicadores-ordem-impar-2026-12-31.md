# Etapa 583-CZ.3-AH.7.449 — órbitas aritméticas dos multiplicadores em ordem ímpar

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo e escopo

A AH.7.447–448 mostrou que, para autoaplicações de grau (+1) de (L(15,1)), os multiplicadores admissíveis formam duas órbitas sob (asim-a), e que as torções das duas órbitas são diferentes.

Antes de investigar outros grupos cíclicos, isolamos o conteúdo puramente aritmético da condição de admissibilidade. Esta etapa classifica as raízes de (a^2equiv1pmod n) para todo (n) ímpar. Não calcula torções para novos espaços lens.

## 2. Teorema

**Teorema.** Seja (n>1) ímpar, com fatoração
[
n=\prod_{i=1}^{r}p_i^{e_i},
]
onde os (p_i) são primos distintos. Então:
1. a congruência (a^2equiv1pmod n) tem exatamente (2^r) soluções módulo (n);
2. todas as soluções são unidades módulo (n);
3. a involução (amapsto-a) não tem pontos fixos entre essas soluções;
4. o conjunto das soluções tem exatamente (2^{r-1}) órbitas sob essa involução.

Em particular, (r=\omega(n)), e o número de órbitas é (2^{\omega(n)-1}).

## 3. Demonstração

Pelo teorema chinês dos restos,
[
\mathbb Z/n\mathbb Z\cong
\prod_{i=1}^{r}\mathbb Z/p_i^{e_i}\mathbb Z.
]
Logo (a^2\equiv1\pmod n) equivale ao sistema independente
[
a^2\equiv1\pmod{p_i^{e_i}},\qquad i=1,\ldots,r.
]

Como (p_i) é ímpar,
[
(a-1)(a+1)\equiv0\pmod{p_i^{e_i}}.
]
Os inteiros (a-1) e (a+1) têm máximo divisor comum que divide 2. Como (p_i^{e_i}) é ímpar, o primo (p_i) não divide ambos. Assim, toda a potência (p_i^{e_i}) deve dividir um dos fatores:
[
a\equiv1\pmod{p_i^{e_i}}
\quad\text{ou}\quad
a\equiv-1\pmod{p_i^{e_i}}.
]
As duas possibilidades são distintas. Portanto há exatamente duas raízes em cada componente primo-potência e, pelo teorema chinês dos restos, exatamente (2^r) soluções módulo (n).

Nenhuma solução é não invertível, pois (a^2\equiv1\pmod n) já fornece (a^{-1}\equiv a\pmod n).

Se uma solução fosse fixa pela involução (a\mapsto-a), teríamos (2a\equiv0\pmod n). Como (a) é unidade e (n) é ímpar maior que 1, isso é impossível. Logo todas as órbitas têm tamanho 2 e seu número é (2^r/2=2^{r-1}). (square)

## 4. Interpretação por escolhas locais de sinais

Cada solução é determinada por uma escolha independente de sinal em cada fator primo-potência:
[
(\epsilon_1,\ldots,\epsilon_r),\qquad
\epsilon_i\in\{+1,-1\}.
]
A involução global (a\mapsto-a) troca simultaneamente todos os sinais:
[
(\epsilon_1,\ldots,\epsilon_r)
\sim(-\epsilon_1,\ldots,-\epsilon_r).
]
Assim, uma órbita é uma configuração de sinais locais considerada até inversão global. O número de órbitas é (2^{r-1}).

Para (n=15=3\cdot5), há quatro escolhas locais:
[
(+,+),\ (+,-),\ (-,+),\ (-,-).
]
As órbitas são ({1,14}) e ({4,11}), recuperando exatamente a divisão da AH.7.419 e da AH.7.447.

## 5. Exemplos aritméticos

| (n) | Fatores primos distintos | Número de raízes | Órbitas sob (a\sim-a) |
|---:|---:|---:|---:|
| 3 | 1 | 2 | 1 |
| 5 | 1 | 2 | 1 |
| 9 | 1 | 2 | 1 |
| 15 | 2 | 4 | 2 |
| 21 | 2 | 4 | 2 |
| 35 | 2 | 4 | 2 |
| 105 | 3 | 8 | 4 |

Os exemplos são aritméticos. Não afirmam que as torções das órbitas sejam distintas para (n=21,35) ou (105).

## 6. Consequência para a agenda topológica

A classificação fornece uma lista de órbitas candidatas de multiplicadores para investigar autoaplicações de grau (+1) de espaços lens de ordem ímpar, desde que a condição de admissibilidade usada no caso (L(n,1)\to L(n,1)) seja mantida.

Ela não fornece, por si só:
- a existência de representantes celulares com as propriedades adicionais requeridas em cada modelo;
- as torções de Whitehead;
- a distinção entre órbitas por torção;
- a classificação de homeomorfismos para parâmetros gerais;
- qualquer conclusão para (n) par.

A próxima etapa deve começar com um caso composto de dois fatores primos, preferencialmente (n=21), e calcular efetivamente as torções antes de formular qualquer padrão.

## 7. Conclusão

O número de órbitas aritméticas de multiplicadores para (n) ímpar é determinado exclusivamente por (\omega(n)):
[
\boxed{\#\bigl(\{a\in(\mathbb Z/n)^*:a^2=1\}/(a\sim-a)\bigr)
=2^{\omega(n)-1}.}
]
O resultado explica a estrutura das duas órbitas em (C_{15}) e fornece um roteiro aritmético para escolher novos casos de estudo. A distinção topológica entre essas órbitas continua sendo uma questão separada, dependente do cálculo da torção.

**Classificação:** teorema aritmético demonstrado nesta etapa. Não houve nova execução de CI matemática. Não se faz alegação de originalidade ou prioridade.
