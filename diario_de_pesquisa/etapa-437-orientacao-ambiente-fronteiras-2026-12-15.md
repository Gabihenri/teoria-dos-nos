# Etapa 437 — orientação ambiente induzida nas fronteiras — 15/12/2026

## Objetivo

Transportar uma orientação coerente do núcleo compacto semissimplicial aos três toros de fronteira e comparar essa orientação com a convenção interna da Etapa 435. Isso fixa os sinais das formas de interseção da Etapa 436 relativamente à orientação do núcleo.

## Método

A orientação de cada tetraedro truncado é um sinal \(\epsilon_t\in\{\pm1\}\) relativo à ordem padrão dos vértices \(0,1,2,3\). Em cada colagem de faces, a orientação induzida nas duas faces identificadas deve ser oposta. Se \(i,j\) são os vértices omitidos na face fonte e alvo, e \(\sigma\) é o sinal da permutação induzida nos três vértices da face, a compatibilidade impõe
\[
\epsilon_{t'}=-\epsilon_t(-1)^{i-j}\sigma.
\]
Propagamos essas equações por todas as 16 colagens e verificamos ausência de contradições.

Na face de truncamento do vértice \(u\), a convenção outward-normal-first induz a orientação \((-1)^{u+1}\epsilon_t\) na ordem crescente dos três vértices vizinhos. Transportamos essa orientação à subdivisão baricêntrica e comparamos coeficiente a coeficiente com o ciclo Stage 435. A comparação deve ser um único sinal global por toro.

Finalmente, ajustamos o sinal da avaliação cup Stage 436 por esse quociente de orientações.

## Limites

A orientação inicial \(\epsilon_0=+1\) é uma escolha global. Inverter essa escolha inverte simultaneamente as três orientações de fronteira e todos os sinais de interseção, sem alterar a geometria. A comparação fixa a convenção interna do núcleo, não a orientação de um diagrama externo do enlace. Não trata de palavras periféricas não abelianas.

**Status:** aguardando execução do verificador.
