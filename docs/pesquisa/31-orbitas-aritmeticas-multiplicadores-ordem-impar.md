# 31. Órbitas aritméticas dos multiplicadores em ordens ímpares

## 31.1. Da experiência em C15 ao problema geral

No caso (L(15,1)), a condição de grau (+1) conduz à congruência (a^2\equiv1\pmod{15}), cujas quatro soluções se agrupam em duas órbitas pela involução (a\mapsto-a). As etapas AH.7.447–448 calcularam e interpretaram as torções dessas órbitas: uma tem torção zero, a outra tem torção não nula de ordem infinita.

A pergunta seguinte é separar o padrão aritmético, que pode ser demonstrado para toda ordem ímpar, do padrão topológico, que exige cálculos próprios em cada caso.

## 31.2. Teorema de contagem

Se (n>1) é ímpar e
[
n=\prod_{i=1}^{r}p_i^{e_i},
]
então
[
\#\{a\pmod n:a^2\equiv1\pmod n\}=2^r.
]
Além disso, a involução (a\mapsto-a) atua sem pontos fixos nesse conjunto. Portanto,
[
\boxed{\#\text{órbitas de sinal}=2^{r-1}=2^{\omega(n)-1}.}
]

## 31.3. Demonstração

Pelo teorema chinês dos restos, a congruência módulo (n) equivale às congruências módulo cada (p_i^{e_i}). Como (p_i) é ímpar,
[
(a-1)(a+1)\equiv0\pmod{p_i^{e_i}}.
]
Os fatores (a-1) e (a+1) não podem ser ambos divisíveis por (p_i), pois sua diferença é 2. Assim, toda a potência (p_i^{e_i}) divide exatamente um dos fatores, e
[
a\equiv1\text{ ou }-1\pmod{p_i^{e_i}}.
]
Há duas escolhas em cada fator primo-potência e, pelo teorema chinês dos restos, (2^r) soluções no total. Todas são unidades. Se (a\equiv-a\pmod n), então (2a\equiv0\pmod n), impossível para (n>1) ímpar e (a) unidade. As órbitas têm tamanho 2, o que prova a fórmula.

## 31.4. Exemplos e agenda

| (n) | (\omega(n)) | Raízes | Órbitas de sinal |
|---:|---:|---:|---:|
| 3 | 1 | 2 | 1 |
| 5 | 1 | 2 | 1 |
| 9 | 1 | 2 | 1 |
| 15 | 2 | 4 | 2 |
| 21 | 2 | 4 | 2 |
| 35 | 2 | 4 | 2 |
| 105 | 3 | 8 | 4 |

A escolha local de sinais em cada fator primo-potência descreve cada raiz; a inversão global troca todos os sinais simultaneamente. Para (15=3\cdot5), isso recupera as órbitas ({1,14}) e ({4,11}).

## 31.5. Limite matemático

A contagem de órbitas não determina torções. Não se conclui que as órbitas sejam distinguidas por (operatorname{Wh}(C_n)), nem que a condição de homeomorfismo seja (a=\pm1) para parâmetros gerais. O resultado é aritmético e fornece candidatos para estudos topológicos posteriores. O próximo caso composto proposto é (n=21), onde será necessário construir mapas, calcular torções e comparar as classes antes de formular qualquer generalização.

**Referência interna:** AH.7.449, *Órbitas aritméticas dos multiplicadores em ordem ímpar*.
