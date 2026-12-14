# Critério geral de rigidez dos estabilizadores por multicurvas

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** teorema abstrato demonstrado; aplicação depende da naturalidade do invariante escolhido.

## 1. Contexto

Seja \(T\) um tangle de Conway apontado, com quatro extremidades e uma extremidade distinguida. O grupo de mapeamento relevante é
\[
G=\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z),
\]
que atua nas inclinações \(\mathbb QP^1\) por transformações de Möbius.

Considere um invariante de multicurvas \(\mathcal I(T)\) com as propriedades:

1. é natural sob a ação de \(G\): \(\mathcal I(gT)=g\mathcal I(T)\);
2. cada componente tem uma assinatura preservada pela ação, por exemplo tipo, comprimento e graduação;
3. cada componente linear tem uma inclinação em \(\mathbb QP^1\), transformada pela ação de \(G\).

Para o invariante \(\widetilde{\mathrm{Kh}}\), essas propriedades são estabelecidas por Kotelskiy–Lidman–Moore–Watson–Zibrowius.

## 2. Lema de rigidez de duas inclinações

Se \(x,y\in\mathbb QP^1\) são distintos, então
\[
\operatorname{Stab}_G(x)\cap\operatorname{Stab}_G(y)=\{1\}.
\]

**Prova.** Conjugue a ação para que \(x=\infty\). Seu estabilizador em \(PSL(2,\mathbb Z)\) é o grupo parabólico de translações. Todo elemento não identidade desse grupo tem \(\infty\) como único ponto fixo em \(\mathbb{RP}^1\), logo não fixa \(y\ne\infty\). \(\square\)

## 3. Teorema — duas componentes distinguíveis implicam estabilizador trivial

Suponha que \(\mathcal I(T)\) contenha duas componentes \(C_1,C_2\) com inclinações distintas \(x\ne y\), e que suas assinaturas sejam distintas de modo que nenhuma ação de \(G\) possa permutá-las. Se \(g\in G\) estabiliza \(T\), então, pela naturalidade,
\[
g\mathcal I(T)=\mathcal I(T).
\]
A preservação das assinaturas força \(g(C_1)=C_1\) e \(g(C_2)=C_2\). Portanto \(g(x)=x\) e \(g(y)=y\). Pelo lema,
\[
\boxed{\operatorname{Stab}_G(T)=\{1\}.}
\]

A conclusão vale também para qualquer subgrupo de \(G\), em particular para o subgrupo que fixa individualmente as quatro extremidades.

## 4. Variante — duas inclinações não distinguíveis

Suponha apenas que o conjunto de inclinações detectado pelo invariante seja exatamente \(\{x,y\}\), com \(x\ne y\), e que a ação possa permutar as componentes. Todo estabilizador induz uma permutação desse conjunto. O núcleo da representação
\[
\operatorname{Stab}_G(T)\longrightarrow S_{\{x,y\}}
\]
fixa \(x\) e \(y\) individualmente e, pelo lema, é trivial. Assim,
\[
\operatorname{Stab}_G(T)\hookrightarrow S_2.
\]
Consequentemente, o estabilizador é trivial ou tem ordem dois.

Não se afirma que a permutação não trivial exista: sua existência exige que a transformação correspondente também preserve todas as demais informações do invariante e, sobretudo, a classe do tangle.

## 5. Generalização para conjuntos finitos de inclinações

Se um invariante natural determina um conjunto finito \(S\subset\mathbb QP^1\), com pelo menos três inclinações distintas, então a ação do estabilizador em \(S\) é fiel. De fato, uma transformação de Möbius que fixa três pontos distintos é a identidade. Logo,
\[
\operatorname{Stab}_G(T)\hookrightarrow \operatorname{Sym}(S),
\]
e o estabilizador é finito, de ordem no máximo \(|S|!\).

Se três inclinações forem individualmente distinguidas por assinaturas preservadas, o estabilizador é trivial. A hipótese de distinção individual é mais forte que apenas conhecer o conjunto \(S\).

## 6. Aplicação a \(P_{2,-3}\)

O cálculo publicado
\[
\widetilde{\mathrm{Kh}}(P_{2,-3})
=\mathbf{s}_4(0)\cup\mathbf{r}_1(1/2)
\]
fornece duas componentes com tipos diferentes e inclinações \(0\) e \(1/2\). Portanto satisfaz o Teorema da Seção 3 e recupera o estabilizador trivial demonstrado no Fundamento XV.

## 7. Limitações e hipóteses indispensáveis

- A naturalidade deve valer para a ação exata do grupo de mapeamento adotado e para a equivalência de tangles escolhida.
- As assinaturas usadas para distinguir componentes devem ser realmente preservadas; deslocamentos globais de graduação não podem ser confundidos com dados absolutos.
- A inclinação de cada componente deve ser definida na parametrização compatível com a ação modular.
- O critério é suficiente, não necessário: um tangle pode ter estabilizador trivial mesmo sem duas inclinações distinguíveis.
- Para componentes com sistemas locais, a ação sobre os sistemas locais também deve ser considerada; ignorá-los pode enfraquecer ou invalidar uma conclusão.
- Nenhuma classificação de todos os tangles não racionais é obtida.

## Referência principal

A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), 2903–2930. DOI: https://doi.org/10.1007/s00208-023-02697-5. Em particular, Teorema 2.5 e a discussão da naturalidade das multicurvas sob a ação de \(\operatorname{Mod}(S^2_{4,*})\).
