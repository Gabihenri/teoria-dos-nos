# Etapa 583-CZ.3-AH.7.42 — certificação racional exata do suporte de I6

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.41 encontrou 54 células em que I6 é numericamente nulo em {2,3}, mas não em {1,4}. O bloco é exatamente o produto cartesiano das seis classes retiradas pelas nove classes inseridas P03, P06, P08, P12, P15, P19, P21, P22 e P26. Como I6 é soma alternada de logaritmos de razões racionais, a nulidade pode ser testada sem ponto flutuante por produto racional exato.

## Objetivos

1. Para cada uma das 90 trocas, em cada holonomia, recomputar os 64 valores racionais R(E)=n(E)N(E)/(n_w(E)n_c(E)) a partir das contagens inteiras.
2. Construir exatamente:
\[
\Pi_6(Q;c,w)=\prod_{E\subseteq Q}R(E)^{(-1)^{6-|E|}},
\qquad I_6=\log_2\Pi_6.
\]
3. Certificar por aritmética de frações reduzidas quais células têm Π_6=1 exatamente e quais têm produto racional diferente de 1.
4. Reconciliar log2(Π_6) com os valores AH.7.37 em 80 dígitos, sem reutilizar valores arredondados.
5. Verificar se as 54 células nulas em {2,3} são identidades racionais exatas e se o bloco 6×9 é precisamente o das nove classes já identificadas.
6. Produzir certificados compactos de numerador/denominador reduzidos (comprimento decimal e SHA-256), preservando explicitamente o certificado 1/1 para produtos unitários.

## Método e controles

O censo AH.7.37 e os cinco artefatos de origem (AH.7.1, 583-AB, AH.7.16, AH.7.17 e AH.7.20) serão validados. Todas as contagens serão inteiras; o produto será calculado com `fractions.Fraction`, sem aproximação. O logaritmo será aplicado somente depois da redução racional, em precisão arbitrária de 80 dígitos.

A execução cobrirá as 180 células da grade 6×15 nas duas holonomias. Numeradores e denominadores serão reduzidos pelo máximo divisor comum; produtos iguais a 1 deverão resultar exatamente em 1/1, não apenas em log próximo de zero.

## Critério de conclusão

A etapa só poderá ser homologada após:
- testes sintéticos de produto unitário, não unitário e sinais alternados;
- certificação exata das 180 células;
- reconciliação de log2(Π_6) com AH.7.37 dentro de 10^-70;
- confirmação do padrão 90 não unitárias em {1,4} e da eventual estrutura 36/54 em {2,3};
- CI aprovada, artefato baixado e hashes conferidos.

## Limites interpretativos

Produto racional unitário certifica I6=0 exatamente para a função marginal e a célula especificadas. Não implica invariância topológica, causalidade ou universalidade. O resultado permanece condicionado à partição rotulada e à definição de R utilizada no estudo.
