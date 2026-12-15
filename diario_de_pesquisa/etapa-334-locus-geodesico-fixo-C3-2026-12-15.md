# Etapa 334 — Locus geodésico fixo da ação \(C_3\) — 15/12/2026

## Objetivo

Determinar se a isometria de ordem três da Etapa 332 age livremente ou possui pontos fixos. A resposta decide se o quociente é uma variedade ou um orbifold singular.

## Argumento pelo grupo de extensão

Seja \(G=\pi_1(M)\), onde \(M\) é o complemento hiperbólico dos Borromeanos. O automorfismo \(\sigma\) da Etapa 332 satisfaz \(\sigma^3=\mathrm{id}\) exatamente. A isometria de Mostow–Prasad representa sua classe externa; escolhendo o caminho de basamento apropriado, a ação induz exatamente \(\sigma\).

No grupo de extensão orbifold

[
1\longrightarrow G\longrightarrow\Pi\longrightarrow C_3\longrightarrow1,
]

seja \(t\) um levantamento do gerador de \(C_3\). A conjugação por \(t\) em \(G\) é \(\sigma\). Logo, a conjugação por \(t^3\) é \(\sigma^3=\mathrm{id}\), e portanto

[
t^3\in Z(G).
]

O grupo \(G\) é uma rede hiperbólica não elementar, cujo centro é trivial. Assim,

[
\boxed{t^3=1.}
]

A extensão contém um elemento de ordem três e é cindida. Se a ação fosse livre, o quociente seria uma variedade e seu grupo fundamental seria livre de torção, contradizendo a presença de \(t\). Portanto, a ação não é livre.

## Geometria do conjunto fixo

Uma isometria não trivial de ordem três que preserva a orientação em dimensão três tem, em cada ponto fixo, derivada local conjugada a uma rotação de 120 graus em torno de um eixo. Seu conjunto fixo é, portanto, uma subvariedade totalmente geodésica de dimensão um.

Como a isometria permuta ciclicamente as três cúspides, podemos escolher bairros horosféricos disjuntos que também são permutados. Nenhum ponto desses bairros é fixo. O conjunto fixo está inteiramente no núcleo compacto e é uma união não vazia de geodésicas fechadas.

## Orbifold quociente

O quociente por \(C_3\) tem:
- uma cúspide toroidal, proveniente da órbita das três cúspides;
- um locus singular interior formado por geodésicas com isotropia \(C_3\);
- volume hiperbólico igual a um terço do volume do complemento original.

A CI [49487856058](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49487856058) concluiu com sucesso.

Certificado: `certificados/borromean_stage334_fixed_geodesic_locus.json`.
Verificador: `scripts/borromean_stage334_fixed_geodesic_locus.py`.

## Conclusão e limites

**Demonstrado:** a ação de ordem três não é livre; o conjunto fixo é uma união não vazia de geodésicas fechadas no interior; o quociente é um orbifold hiperbólico com uma cúspide toroidal e locus singular de ordem três.

Ainda não determinamos:
1. o número de componentes geodésicas do locus singular;
2. os comprimentos dessas geodésicas;
3. os parâmetros de holonomia ou as coordenadas do eixo;
4. uma triangulação explícita do orbifold quociente.

## Próxima etapa

Etapa 335: escrever a apresentação explícita do grupo orbifold \(G\rtimes_\sigma C_3\), identificar o subgrupo periférico da única cúspide e registrar a fórmula exata do volume \(\operatorname{Vol}(M/C_3)=\operatorname{Vol}(M)/3\). Depois, investigar o centralizador do elemento de ordem três para localizar o grupo cíclico que estabiliza o eixo singular.
