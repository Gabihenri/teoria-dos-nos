# Estudo fundamental — número de enlace, Hopf e unlink

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta
Como demonstrar rigorosamente que o enlace de Hopf não é equivalente ao enlace trivial de duas componentes?

## Resultado
Foi registrado o número de enlace orientado:
[
\operatorname{lk}(K_1,K_2)=\frac12\sum_{c\text{ misto}}\operatorname{sgn}(c).
]
A invariância foi verificada movimento a movimento:
- R1 não cria cruzamentos mistos;
- R2 cria, quando misto, um par de sinais opostos;
- R3 preserva os três cruzamentos, seus ramos e sinais.

O unlink tem número de enlace zero. O Hopf padrão tem dois cruzamentos mistos de mesmo sinal, portanto número de enlace (+1) ou (-1), conforme as orientações. Logo, Hopf não é o unlink.

## Limitação lógica
Número de enlace zero não implica unlink. É um invariante parcial, não uma classificação completa.

## Arquivo
`fundamentals/linking-number-hopf-unlink.md`

## Estatuto
Resultado clássico consolidado. A próxima etapa é construir diagramas orientados explícitos e avançar para invariantes mais fortes, começando pelo polinômio de Alexander.
