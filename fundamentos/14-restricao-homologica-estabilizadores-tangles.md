# Restrição homológica dos estabilizadores de tangles de quatro extremidades

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** proposição necessária demonstrada para tangles de dois arcos próprios; não determina, por si só, se o estabilizador é trivial ou cíclico infinito.

## 1. Configuração e definição

Seja \(T\subset B^3\) um tangle de Conway, isto é, a união de dois arcos próprios disjuntos com quatro extremidades marcadas \(P\subset S^2=\partial B^3\). Consideramos isotopias que fixam ponto a ponto a fronteira marcada.

Seja
\[
\Sigma_T\longrightarrow B^3
\]
a cobertura dupla ramificada sobre os dois arcos. A fronteira de \(\Sigma_T\) é a cobertura dupla de \(S^2\) ramificada nos quatro pontos de \(P\), portanto é um toro:
\[
\partial\Sigma_T\cong T^2.
\]
Escrevemos \(i:\partial\Sigma_T\hookrightarrow\Sigma_T\) para a inclusão.

O estabilizador efetivo é
\[
\operatorname{Stab}_{\operatorname{PMod}(S^2,P)}([T])
=\{[f]: f(T)\sim_\partial T\}.
\]

## 2. Lema de meia vida, meia morte

Como \(\Sigma_T\) é uma 3-variedade compacta, conexa e orientável com fronteira toroidal, o teorema “half lives, half dies” implica
\[
\dim_{\mathbb Q}\ker\left(
i_*:H_1(\partial\Sigma_T;\mathbb Q)
\to H_1(\Sigma_T;\mathbb Q)
\right)=1.
\]
Assim, o núcleo determina uma reta racional em \(H_1(T^2;\mathbb Q)\). Como o núcleo integral é saturado, sua parte primitiva determina uma classe de inclinação não orientada
\[
\lambda_T\in\mathbb QP^1.
\]

A inclinação \(\lambda_T\) será chamada aqui de **inclinação homológica do tangle**. Ela é definida para qualquer tangle de Conway, não apenas para tangles racionais. Não deve ser confundida, sem prova adicional, com uma classificação completa do tangle.

## 3. Proposição — condição necessária para estabilizar

Se uma classe de mapeamento puro \([f]\in\operatorname{PMod}(S^2,P)\) estabiliza \([T]\), então sua ação levantada na cobertura toroidal preserva a reta
\[
\ker(i_*\otimes\mathbb Q)\subset H_1(\partial\Sigma_T;\mathbb Q).
\]
Em particular,
\[
[f]\cdot\lambda_T=\lambda_T.
\]

**Demonstração.** Se \(f(T)\) é isotópico a \(T\) relativamente à fronteira, a isotopia relativa fornece uma equivalência entre os pares ramificados que, composta com \(f\), é um homeomorfismo do par \((B^3,T)\) cuja restrição à fronteira representa \(f\). Esse homeomorfismo levanta à cobertura dupla ramificada um homeomorfismo de \(\Sigma_T\). Na fronteira, a aplicação levantada é a ação natural do grupo de mapeamento da esfera quatro-pontuada sobre sua cobertura toroidal.

O diagrama de inclusões comuta a menos de isotopia. Portanto, a aplicação induzida em homologia leva o núcleo de \(i_*\) nele próprio. Como esse núcleo tem dimensão racional um, sua reta é preservada. \(\square\)

## 4. Consequência para o estabilizador

A ação do grupo de mapeamento orientado da esfera com quatro pontos marcados nas inclinações toroidais é a ação projetiva de \(PSL(2,\mathbb Z)\). O estabilizador de qualquer ponto racional projetivo é conjugado ao estabilizador de \(\infty\), que é parabólico e cíclico infinito.

Logo, a imagem do estabilizador de qualquer tangle de Conway na ação efetiva sobre inclinações está contida em um grupo cíclico:
\[
\operatorname{Stab}_{\operatorname{PMod}(S^2,P)}([T])
\ \subseteq\
\operatorname{Stab}_{PSL(2,\mathbb Z)}(\lambda_T)
\cong\mathbb Z.
\]
Consequentemente, o estabilizador efetivo é **trivial ou cíclico infinito**.

A proposição é uma condição necessária, não suficiente: preservar a inclinação homológica não garante que a transformação se estenda a uma equivalência do par ramificado. O estabilizador pode ser um subgrupo próprio do grupo cíclico, inclusive o trivial.

## 5. Relação com tangles racionais

Para um tangle racional, a cobertura dupla ramificada é um toro sólido. O núcleo de
\[
H_1(\partial\Sigma_T;\mathbb Q)\to H_1(\Sigma_T;\mathbb Q)
\]
é gerado pela classe meridional do toro sólido. Nessa situação, a inclinação homológica coincide, pela convenção de identificação, com a inclinação de Conway. A condição necessária recupera o estabilizador parabólico já calculado.

Para um tangle não racional, a cobertura geralmente não é um toro sólido. A inclinação homológica continua existindo, mas não classifica o tangle. A condição homológica pode, portanto, deixar passar transformações que não preservam a classe do tangle.

## 6. O que falta para tangles não racionais

A questão reduz-se a distinguir dois níveis:

1. **Obstrução homológica:** preservar \(\lambda_T\), condição necessária e calculável.
2. **Obstrução do par ramificado:** a transformação levantada precisa estender-se a um homeomorfismo da cobertura que seja compatível com a involução de deck, condição mais forte.

Uma direção promissora é combinar o grupo de homeomorfismos da cobertura branqueada com invariantes equivariantes do tangle. A literatura sobre multicurvas de Khovanov mostra que a ação do grupo de mapeamento é compatível com esses invariantes e que tangles racionais podem ser caracterizados por um único componente racional em um contexto apontado. Isso oferece uma ferramenta para refinar a obstrução homológica, mas ainda não fornece automaticamente o estabilizador de um tangle específico.

## 7. Limites e hipóteses

- Dois arcos próprios, quatro pontos marcados e isotopias que fixam a fronteira ponto a ponto.
- Categoria suave ou PL, com cobertura dupla ramificada bem definida.
- A conclusão trivial-ou-cíclico refere-se ao estabilizador efetivo no grupo de mapeamento puro.
- No grupo de tranças puras esféricas, deve-se ainda tomar a pré-imagem pelo núcleo central \(\mathbb Z/2\).
- Não se conclui que todo tangle não racional tenha estabilizador trivial.
- Não se conclui que a inclinação homológica seja um invariante completo.

## Referências

- A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), 2903–2930. DOI: https://doi.org/10.1007/s00208-023-02697-5. Equivariância dos invariantes de multicurvas e caracterização de tangles racionais no contexto apontado.
- “Half lives, half dies”, lema para 3-variedades compactas orientáveis; notas de topologia tridimensional, Cornell: https://pi.math.cornell.edu/~jfmanning/Limited2Cornell/lecture16.pdf.
- A. Maloney, H. Maxfield e G. S. Ng, “A conformal block Farey tail”, seção 5.2, para a parametrização modular de tangles racionais: https://arxiv.org/abs/1609.02165.
- “Rational tangles”, *Encyclopedia of Mathematics*: cobertura dupla ramificada de um tangle racional como toro sólido e identificação da inclinação com a classe meridional: https://encyclopediaofmath.org/wiki/Rational_tangles.
