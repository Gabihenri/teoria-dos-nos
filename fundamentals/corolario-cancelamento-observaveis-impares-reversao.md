# Corolário de cancelamento de observáveis ímpares sob reversão

## Enunciado

Seja \(\mathcal X\) o conjunto finito de trocas direcionadas válidas de árvores geradoras, com a involução sem pontos fixos
\[
\iota(T;e,f,g)=(T';e,g,f),\qquad T'=T-f+g.
\]
Seja \(\Delta(x)\) a variação assinada associada à troca. Como
\[
\Delta(\iota(x))=-\Delta(x),
\]
para toda função ímpar \(\varphi:\mathbb R\to\mathbb R\), isto é, \(\varphi(-t)=-\varphi(t)\), vale
\[
\boxed{\sum_{x\in\mathcal X}\varphi(\Delta(x))=0.}
\]

Em particular, para todo inteiro ímpar \(k\geq1\),
\[
\boxed{\sum_{x\in\mathcal X}\Delta(x)^k=0.}
\]
Além disso, o histograma global é simétrico:
\[
H(d)=H(-d)\quad\text{para todo }d.
\]

## Demonstração

A involução particiona \(\mathcal X\) em pares disjuntos \(\{x,\iota(x)\}\), pois não tem pontos fixos. Em cada par,
\[
\varphi(\Delta(x))+\varphi(\Delta(\iota(x)))
=\varphi(\Delta(x))+\varphi(-\Delta(x))=0.
\]
Somando sobre todos os pares, obtém-se a identidade. Para \(\varphi(t)=t^k\), com \(k\) ímpar, segue o cancelamento dos momentos ímpares. A igualdade dos histogramas resulta da bijeção entre as ocorrências de \(d\) e as de \(-d\). \(\square\)

## Corolário por classes de incidência

A involução AH.479 envia a classe \((a,b,c,u)\) à classe \((b,a,c,u)\). Portanto:
- cada classe auto-reversa tem todos os momentos ímpares nulos;
- as somas de momentos ímpares de classes em pares reversos cancelam-se duas a duas;
- cada par reverso tem cardinalidades iguais.

## Escopo

O resultado é consequência de uma involução em um conjunto finito de trocas de árvores geradoras e da função assinada estudada. Não é uma lei probabilística nem um invariante de nó ou enlace.
