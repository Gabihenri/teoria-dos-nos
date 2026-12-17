# Proposição — reciprocidade da função geradora bivariada das fronteiras

## Definição

Para cada classe de incidência \(s\), considere o multiconjunto finito de pares
\[
\mathcal B_s=\{(X(x),Y(x)):x\in s\},
\]
com \(X=|E(W,B)|\) e \(Y=|E(U,W)|\). Defina
\[
F_s(z,w)=\sum_{(X,Y)\in\mathcal B_s}z^Xw^Y.
\]

## Enunciado e demonstração

Se \(s^*=(b,a,c,u)\) é a classe reversa de \(s=(a,b,c,u)\), então
\[
\boxed{F_{s^*}(z,w)=F_s(w,z).}
\]
Em particular, para uma classe auto-reversa, \(F_s(z,w)=F_s(w,z)\).

A involução de reversão é uma bijeção entre as trocas de \(s\) e \(s^*\). Pela proposição estrutural AH.488, cada troca e sua reversa têm pares de fronteira relacionados por \((X,Y)\mapsto(Y,X)\). Assim, cada monômio \(z^Xw^Y\) corresponde, com a mesma multiplicidade, a \(z^Yw^X\). Somando, obtém-se a identidade. \(\square\)

## Consequências

A identidade codifica simultaneamente a distribuição conjunta completa de \((X,Y)\) e, por derivação, todos os momentos mistos. A especialização \(F_s(t,t^{-1})\) recupera a função geradora de Laurent da diferença \(X-Y\), relacionada à AH.481.

## Escopo

Objeto combinatório da enumeração finita de trocas de árvores geradoras no grafo auxiliar. Não é invariante de nó ou enlace nem distribuição probabilística.
