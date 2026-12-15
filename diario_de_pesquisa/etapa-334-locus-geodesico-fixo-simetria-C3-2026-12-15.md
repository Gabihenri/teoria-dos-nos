# Etapa 334 — Locus geodésico fixo da simetria C3 — 15/12/2026

## Resultado

A verificação da CI [49487856058](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49487856058) passou, e o certificado foi preservado em:

`certificados/borromean_stage334_fixed_geodesic_locus.json`.

A partir da simetria geométrica de ordem três estabelecida nas Etapas 331–332, obtemos uma consequência orbifold: a ação de \(C_3\) não é livre e possui um locus fixo não vazio, de dimensão um e totalmente geodésico.

## 1. Argumento de extensão de grupos

Seja \(G=\pi_1(M)\), onde \(M\) é o complemento hiperbólico completo de volume finito do enlace de Borromean. A Etapa 332 fornece um representante automórfico exato \(\sigma\) com:

[
\sigma^3=\mathrm{id}.
]

O grupo \(G\) é não elementar, torsion-free e Kleinian de volume finito; em particular, seu centro é trivial. Na extensão que representa a ação orbifold, se \(t\) levanta o gerador de \(C_3\), então:

[
tgt^{-1}=\sigma(g),\qquad
t^3\in Z(G).
]

Como \(Z(G)=1\), segue que \(t^3=1\). Portanto, a extensão é split e contém efetivamente um elemento de ordem três. A ação não pode ser livre.

## 2. Geometria do conjunto fixo

Uma isometria não trivial, orient-preserving, de ordem três em uma variedade hiperbólica tridimensional tem conjunto fixo localmente geodésico e de dimensão um. Como a isometria permuta ciclicamente as três cúspides, nenhuma extremidade cuspídea é preservada individualmente. O conjunto fixo fica, assim, contido em uma parte compacta do núcleo truncado.

Conclusão registrada no certificado:

- conjunto fixo não vazio;
- dimensão um;
- união de geodésicas fechadas;
- isotropia local \(C_3\);
- locus compacto e afastado das extremidades cuspídeas.

## 3. Orbifold quociente

O quociente tem uma única cúspide toroidal, obtida da órbita das três cúspides originais, e um locus singular interior formado por um enlace geodésico com isotropia de ordem três.

## 4. Limites

Ainda não foram determinados:
1. o número de componentes do enlace geodésico singular;
2. os comprimentos geodésicos;
3. os parâmetros de holonomia;
4. coordenadas explícitas para o locus fixo.

A conclusão depende da identificação hiperbólica do complemento de Borromean e da realização da classe de simetria por Mostow–Prasad, documentadas nas etapas anteriores.

## Próxima etapa

Etapa 335: determinar restrições aritméticas e topológicas sobre o enlace singular do orbifold quociente: número de componentes, classes de conjugação dos estabilizadores, ação no grupo periférico da cúspide e possíveis vínculos com a homologia do orbifold. Não inferir o número de componentes apenas da existência do locus fixo.
