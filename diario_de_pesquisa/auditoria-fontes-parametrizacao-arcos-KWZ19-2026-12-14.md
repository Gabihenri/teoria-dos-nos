# Auditoria das fontes da parametrização por dois arcos — KWZ19 — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** fontes primárias localizadas e escopo delimitado; coordenadas/lifts dos dois arcos ainda não extraídos.

## 1. Fonte primária de 2019 localizada

Kotelskiy, Watson e Zibrowius, *Immersed curves in Khovanov homology*, arXiv:1910.14584 (2019), é a referência KWZ19 citada no artigo de 2024. A página do arXiv confirma título, autores e objeto: invariantes de tangles de quatro pontas por multicurvas imersas na esfera quatro-pontuada.

A publicação de 2024 explicita com precisão o papel da referência:
- §5.1: a classificação de complexos bigraduados por multicurvas usa uma parametrização de \(S^2_{4,*}\) dada pelos dois arcos pontilhados da Figura 13(c);
- os pontos de interseção mínima com esses arcos representam geradores, e os caminhos entre interseções representam diferenciais;
- §6.1: no recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), os punctures não especiais são pontos marcados, o puncture especial é representado por quadrados marcados, e os arcos terminam nos vértices desses quadrados;
- Teorema 5.2: a construção é natural sob a ação de \(\operatorname{Mod}(S^2_4)\), mas essa naturalidade transporta a multicurva pela ação do mapping class; não afirma que uma parametrização fixa seja preservada por cada mapping class.

## 2. Fonte auxiliar visual localizada

Foram localizados os materiais de curso *Immersed curves in Khovanov homology*, disponibilizados no sítio de Claudius Zibrowius:
- slides de aula: 2019-ISM/Lectures.pdf;
- handout: 2019-ISM/Handouts.pdf.

Os slides explicam a tradução gráfica entre complexos sobre a álgebra \(\mathcal B\), marcas nos arcos parametrizadores e caminhos que representam morfismos. São material didático auxiliar, não substituem a definição e as figuras do artigo KWZ19.

## 3. Resultado da auditoria: o que as fontes não autorizam

A descrição textual disponível não fornece:
1. coordenadas absolutas dos extremos dos dois arcos no recobrimento;
2. uma orientação explícita para cada arco;
3. uma identificação nomeada entre os três punctures não especiais e os vértices específicos das células quadradas;
4. os lifts iniciais e finais que permitiriam calcular \(Q_{j,2}-P_{j,2}\).

A Figura 13(c) define geometricamente a parametrização, mas o desenho é esquemático e está inserido no exemplo do tangle \(P_{2,-3}\). A Figura 13(d) mostra seu levantamento, porém não fornece uma tabela de coordenadas. A Figura 14(d) mostra lifts das curvas \(s_{2n}(0)\) e \(r_n(0)\), não a sobreposição combinatória dos dois arcos com a curva de suporte do twist.

Consequentemente, não atribuímos valores numéricos aos deslocamentos relativos dos arcos. A ausência de coordenadas na extração textual não prova que a informação não possa ser reconstruída geometricamente a partir das figuras; significa apenas que essa reconstrução ainda não foi feita de modo verificável.

## 4. Distinção conceitual necessária

Há duas operações distintas:

**Transporte simultâneo da parametrização.** Se \(D\) é um representante do mapping class, a parametrização passa de \((a_1,a_2)\) para \((D(a_1),D(a_2))\), e a multicurva passa de \(\gamma\) para \(D(\gamma)\). A naturalidade da construção compara os objetos transportados.

**Ação na multicurva com parametrização fixa.** Mantêm-se \((a_1,a_2)\) e compara-se \(D(\gamma)\) com \(\gamma\) usando esses mesmos arcos. Isso é uma comparação diferente; não decorre automaticamente da naturalidade.

Para o problema em estudo, precisamos dizer qual dessas comparações está sendo calculada antes de interpretar qualquer mudança de geradores ou graduação.

## 5. Próximo passo verificável

A etapa seguinte é obter a imagem vetorial ou uma cópia de alta resolução das Figuras 13(c)–(d), reconstruir os dois arcos no plano de cobertura e registrar para cada um:
\[
(P_j,Q_j),\qquad \nu_j=Q_{j,2}-P_{j,2}.
\]
A reconstrução deve incluir a correspondência dos endpoints aos punctures e ser validada pela projeção ao modelo de esfera quatro-pontuada. Só depois disso será legítimo aplicar o critério homológico e, se necessário, passar ao grupo fundamental.

## Referências

1. Kotelskiy, A.; Watson, L.; Zibrowius, C., *Immersed curves in Khovanov homology*, arXiv:1910.14584 (2019), especialmente a construção de multicurvas e a parametrização.
2. Kotelskiy, A.; Watson, L.; Zibrowius, C., *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §§5.1, 5.3 e 6.1, Figuras 13–14, DOI: 10.1112/S0010437X24007152.
3. Zibrowius, C., *Immersed curves in Khovanov homology*, materiais de curso, Institut de Mathématiques de Jussieu / 2019-ISM, Lectures.pdf e Handouts.pdf (fonte didática auxiliar).
