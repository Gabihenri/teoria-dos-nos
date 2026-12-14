# Segunda auditoria da família especial: Figura 14 e equivariância — 14/12/2026

**Autor do estudo:** Leandro Sabino dos Santos  
**Estado:** fonte complementar auditada; nenhuma conclusão de estabilização de \(s_2(0)\).

## 1. Fonte complementar primária

Artem Kotelskiy, Liam Watson e Claudius Zibrowius, *Thin links and Conway spheres*, arXiv:2105.06308v3 (2022; versão publicada posteriormente em Compositio Mathematica). A Seção 5.3, pp. 1499–1501 da versão Cambridge, apresenta a Figura 14, a definição das curvas \(r_n(0)\), \(s_{2n}(0)\) e a cobertura planar. A Figura 14(d) mostra os levantamentos, com dois blocos de \(2n\) punctures para \(\widetilde{s}_{2n}(0)\); em cada bloco, os punctures especiais (quadrados/asteriscos) e não especiais (pontos) alternam.

Links:
- https://arxiv.org/abs/2105.06308
- https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf
- DOI: 10.1112/S0010437X24007152

## 2. Resultado geométrico adicional: linearidade

A Seção 5.3 declara que cada componente de \(\widetilde{\operatorname{Kh}}(T)\) admite um levantamento homotópico a uma reta de inclinação racional que passa por punctures; o Teorema 5.13 afirma que cada componente é racional ou especial. Logo, para a família especial, temos uma restrição forte sobre a classe de homotopia no recobrimento: o levantamento pode ser deformado para uma vizinhança arbitrariamente pequena de uma reta horizontal quando a inclinação é zero.

**Cuidado categorial:** linearidade é uma afirmação de homotopia da curva no recobrimento. Não fornece, isoladamente, uma homotopia regular explícita entre a imersão original e sua imagem por \(D\), nem controla a rotação local ou a bigraduação. Não converter o teorema de linearidade em igualdade de parametrizações.

## 3. Equivariância da ação de mapping class group

O Teorema 5.2 da mesma fonte afirma a equivariância dos invariantes: para todo \(\tau\in\operatorname{Mod}(S^2_{4,*})\), a aplicação de \(\tau\) ao tangle corresponde à aplicação de \(\tau\) à multicurva invariante. A discussão da Seção 7.1 explicita que o grupo é gerado por dois cisalhamentos do plano e usa essa naturalidade para relacionar tangles obtidos por movimento de braid inferior.

Isso valida a ação de mapping class group sobre as multicurvas como ferramenta natural e confirma que o cisalhamento matricial deve ser aplicado geometricamente aos levantamentos. Porém, equivariância é diferente de estabilização: ela diz como o invariante muda quando o tangle muda; não diz que a curva especial fixa \(s_2(0)\) sob \(D\).

## 4. Consequência para o teste \(D=T_2\)

Com a convenção da Definição 5.11, \(D=\begin{pmatrix}1&2\\0&1\end{pmatrix}\) representa um elemento da mapping class group que fixa o puncture especial. A ação no plano é um cisalhamento horizontal. A curva \(s_2(0)\) tem levantamento homotópico a uma reta horizontal que atravessa os blocos de punctures especiais/não especiais.

Isso restringe o problema: não basta comparar apenas inclinação ou reta suporte, pois ambos permanecem horizontais. A comparação tem de preservar a informação de como a imersão passa pelos punctures e dos dados de regular homotopy/bigrading. A figura não especifica uma parametrização, palavra cíclica ou sequência orientada de passagens que permita calcular \(D_*(w)\) sem escolhas adicionais.

## 5. Protocolo de continuação

1. Recuperar a convenção completa dos dois cisalhamentos e a identificação do quadrado especial no modelo planar, a partir das Figuras 13 e 14 e da definição de mapping class group.
2. Ler a curva especial como um traço combinatório no grafo dual da decomposição do plano em faces, anotando passagens por punctures e orientação. Não atribuir coordenadas métricas não fornecidas.
3. Construir uma palavra em geradores de \(\pi_1\) apenas depois de fixar base, arcos e convenção de contorno.
4. Aplicar o automorfismo do twist à palavra e comparar classes livres.
5. Se a classe livre coincidir, testar homotopia regular e bigraduação nos arcos parametrizadores.

**Conclusão desta etapa:** a fonte complementar confirma a linearidade e a equivariância, mas não resolve se \(D(s_2(0))\) é equivalente a \(s_2(0)\) na categoria relevante. Nenhuma palavra de grupo foi inventada; nenhum resultado \(\Delta_D(0)=1\) foi afirmado. Estudo em andamento, sem alegação de originalidade/prioridade.
