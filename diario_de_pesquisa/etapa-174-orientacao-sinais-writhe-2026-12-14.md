# Etapa 174 — Orientação, sinais de cruzamento e writhe — 14/12/2026

## 1. Objetivo

Introduzir orientação em diagramas, fixar uma convenção algébrica explícita para o sinal de cruzamento e definir o writhe. Estudar seu comportamento sob os movimentos de Reidemeister.

## 2. Diagramas orientados

Um diagrama orientado possui uma orientação escolhida em cada componente, representada por setas. Para um cruzamento \(c\), denotamos por \(v_o\) o vetor tangente orientado ao ramo superior e por \(v_u\) o vetor tangente orientado ao ramo inferior.

Fixamos a orientação usual do plano e adotamos a convenção:
\[
\varepsilon(c)=\operatorname{sgn}\det(v_o,v_u).
\]
Assim, \(\varepsilon(c)=+1\) se o par ordenado \((v_o,v_u)\) é positivamente orientado e \(-1\) se é negativamente orientado. Como o cruzamento é transversal, o determinante é não nulo.

Esta convenção deve acompanhar todos os cálculos subsequentes. Fontes podem apresentar desenhos ou regras verbais aparentemente diferentes; antes de comparar sinais, é necessário conferir a orientação do plano e a ordem dos vetores (superior/inferior).

## 3. Writhe

Se \(C(D)\) é o conjunto de cruzamentos do diagrama orientado \(D\), definimos:
\[
w(D)=\sum_{c\in C(D)}\varepsilon(c).
\]
Se \(p\) é o número de cruzamentos positivos e \(n\) o número de negativos, então \(w(D)=p-n\).

O writhe é uma quantidade inteira associada ao diagrama orientado. Não é, em geral, um invariante do tipo de nó.

## 4. Comportamento sob os movimentos

- **RI:** introduz ou remove um único cruzamento, de sinal \(+1\) ou \(-1\). Portanto, o writhe varia em uma unidade, com sinal.
- **RII:** os dois cruzamentos criados ou removidos têm sinais opostos. A contribuição total é \(+1-1=0\), logo o writhe não muda.
- **RIII:** os três cruzamentos são transportados pela transformação; seus sinais permanecem os mesmos. O writhe não muda.

Consequentemente, o writhe é invariante sob isotopias planares, RII e RIII, mas não sob RI. Diagramas relacionados por isotopias planares e movimentos RII/RIII são chamados regularmente isotópicos; o writhe é um invariante dessa equivalência regular.

## 5. Orientação das componentes

Para um cruzamento de uma componente consigo mesma, inverter a orientação dessa componente inverte simultaneamente \(v_o\) e \(v_u\). O determinante não muda:
\[
\det(-v_o,-v_u)=\det(v_o,v_u).
\]

Em um cruzamento entre duas componentes distintas, inverter a orientação de apenas uma delas inverte apenas um dos vetores tangentes; o sinal do determinante muda. Inverter simultaneamente as orientações das duas componentes mantém o sinal.

## 6. Exemplos

- O diagrama circular do nó trivial, sem cruzamentos, tem \(w=0\).
- Acrescentar uma torção por RI produz um diagrama do mesmo nó com writhe \(+1\) ou \(-1\).
- No diagrama padrão do trevo destro, com a orientação e convenção aqui fixadas, os três cruzamentos têm sinal positivo, de modo que \(w=+3\). O diagrama espelhado correspondente tem \(w=-3\).

Esses exemplos ilustram que writhe é uma propriedade diagramática. Os valores isolados não são, por si sós, provas de distinção entre tipos de nó.

## 7. Classificação

- **Definição fixada:** sinal de cruzamento pela orientação do plano e pela ordem (ramo superior, ramo inferior).
- **Definição fixada:** writhe como soma dos sinais.
- **Fato padrão:** writhe é preservado por RII e RIII.
- **Fato padrão:** writhe varia por \(\pm1\) sob RI.
- **Conclusão:** writhe é invariante por isotopia regular, não por isotopia ambiente irrestrita.
- **Ressalva:** convenções de sinal podem variar entre fontes; os cálculos futuros devem respeitar a convenção explícita deste documento.
- **Originalidade/prioridade:** nenhuma reivindicação.

## 8. Referências preliminares

- *Knots and Links*, AMS Student Mathematical Library, capítulo 1 — diagramas orientados, sinais de cruzamento e writhe. https://www.ams.org/bookstore/pspdf/stml-74-prev.pdf
- L. H. Kauffman, “Knots and physics” / material introdutório sobre writhe e isotopia regular; referência de apoio para a distinção entre movimentos RI e RII/RIII.
- B. Hasslacher e D. A. Meyer, “Knot invariants and cellular automata”, *Physica D* — discussão de writhe e isotopia regular. https://mathweb.ucsd.edu/~dmeyer/research/publications/KICA/KICA.pdf
- C. Livingston, *Knot Theory*, Carus Mathematical Monographs 24, 1993 — diagramas orientados e invariantes.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 175 — Número de enlace (*linking number*): definição para duas componentes orientadas pela soma dos sinais dos cruzamentos mistos, prova de que a soma é par e invariância sob os movimentos de Reidemeister. Será também estudado o enlace de Hopf como primeiro exemplo não trivial de enlace com duas componentes.
