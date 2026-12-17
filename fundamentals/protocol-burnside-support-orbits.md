# AH.7.508 — lema de Burnside para órbitas do suporte

## Objetivo
Derivar o número de órbitas do suporte de cada histograma representante sem depender apenas da enumeração de representantes canônicos usada em AH.506.

## Fórmula
Para um grupo finito (G\) agindo em um conjunto finito (S\), o lema de Burnside afirma:
[
|S/G|=\frac{1}{|G|}\sum_{g\in G}|\operatorname{Fix}(g)|.
]
Aqui, (G) é o estabilizador da assinatura representante e (S\) é o suporte do histograma tridimensional. A covariância AH.504 garante que o suporte é preservado pela ação. A AH.507 classifica os tamanhos de órbita possíveis.

## Verificação
Para cada um dos quatro representantes, o verificador calcula o número de pontos fixos de cada elemento do estabilizador, aplica Burnside e compara com a contagem direta por representantes canônicos. Também confirma que as multiplicidades são constantes em cada órbita. As somas esperadas são 486 termos de entrada (AH.505) e 187 órbitas (AH.506).

## Limites
É uma aplicação do lema de Burnside ao suporte finito de histogramas auxiliares. Não é invariante de nós/links nem afirma compressão universal.
