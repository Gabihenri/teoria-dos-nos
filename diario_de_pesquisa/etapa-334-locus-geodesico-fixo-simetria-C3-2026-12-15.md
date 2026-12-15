# Etapa 334 — Locus geodésico fixo da simetria \(C_3\) — 15/12/2026

## Resultado

A CI [49487856058](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49487856058) passou, e o certificado foi preservado em `certificados/borromean_stage334_fixed_geodesic_locus.json`.

A partir da simetria geométrica de ordem três estabelecida nas Etapas 331–332, obtemos uma consequência orbifold: a ação de \(C_3\) não é livre e possui um locus fixo não vazio, de dimensão um e totalmente geodésico.

## 1. Argumento de extensão de grupos

Seja \(G=\pi_1(M)\), onde \(M\) é o complemento hiperbólico completo de volume finito do enlace de Borromean. A Etapa 332 fornece um representante automórfico exato \(\sigma\) com

\[
\sigma^3=\mathrm{id}.
\]

A isometria de Mostow–Prasad representa sua classe externa; escolhendo o caminho de basamento apropriado, a ação induz exatamente \(\sigma\).

No grupo de extensão orbifold

\[
1\longrightarrow G\longrightarrow\Pi\longrightarrow C_3\longrightarrow1,
\]

seja \(t\) um levantamento do gerador de \(C_3\). A conjugação por \(t\) em \(G\) é \(\sigma\). Logo, a conjugação por \(t^3\) é \(\sigma^3=\mathrm{id}\), e portanto

\[
t^3\in Z(G).
\]

O grupo \(G\) é uma rede hiperbólica não elementar, cujo centro é trivial. Assim,

\[
\boxed{t^3=1.}
\]

A extensão contém um elemento de ordem três e é cindida. Se a ação fosse livre, o quociente seria uma variedade e seu grupo fundamental seria livre de torção, contradizendo a presença de \(t\). Portanto, a ação não é livre.

## 2. Geometria do conjunto fixo

Uma isometria não trivial de ordem três que preserva a orientação em dimensão três tem, em cada ponto fixo, derivada local conjugada a uma rotação de 120 graus em torno de um eixo. Seu conjunto fixo é, portanto, uma subvariedade totalmente geodésica de dimensão um.

Como a isometria permuta ciclicamente as três cúspides, podemos escolher bairros horosféricos disjuntos que também são permutados. Nenhum ponto desses bairros é fixo. O conjunto fixo está inteiramente no núcleo compacto e é uma união não vazia de geodésicas fechadas.

Conclusão registrada no certificado:

- conjunto fixo não vazio;
- dimensão um;
- união de geodésicas fechadas;
- isotropia local \(C_3\);
- locus compacto e afastado das extremidades cuspídeas.

## 3. Orbifold quociente

O quociente tem:
- uma cúspide toroidal, proveniente da órbita das três cúspides originais;
- um locus singular interior formado por geodésicas com isotropia \(C_3\);
- volume hiperbólico igual a um terço do volume do complemento original.

## 4. Limites

Ainda não foram determinados:
1. o número de componentes do enlace geodésico singular;
2. os comprimentos geodésicos;
3. os parâmetros de holonomia;
4. coordenadas explícitas para o locus fixo;
5. a apresentação reduzida e o centralizador do elemento de ordem três no grupo orbifold.

A conclusão depende da identificação hiperbólica do complemento Borromeano e da realização da classe de simetria por Mostow–Prasad, documentadas nas etapas anteriores.

## Próxima etapa

Etapa 335: escrever a apresentação explícita do grupo orbifold \(G\rtimes_\sigma C_3\), identificar o subgrupo periférico da única cúspide e registrar a fórmula exata do volume \(\operatorname{Vol}(M/C_3)=\operatorname{Vol}(M)/3\). Em seguida, investigar o centralizador do elemento de ordem três para localizar o grupo cíclico que estabiliza o eixo singular e obter restrições sobre o número de componentes do enlace geodésico.
