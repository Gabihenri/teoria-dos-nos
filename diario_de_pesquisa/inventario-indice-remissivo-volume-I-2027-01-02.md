# Inventário do índice remissivo — Volume I (02/01/2027)

## Escopo da varredura

Foram lidos os 43 arquivos de capítulo efetivamente incluídos por `latex/volume-I/main.tex`, além do fragmento separado da tabela do Capítulo 5. O preâmbulo carrega `makeidx` e executa `\\makeindex`; o mestre termina com `\\printindex`.

## Entradas explícitas encontradas

A varredura das macros `\\index{...}` encontrou 12 ocorrências, distribuídas em apenas quatro capítulos:

| Capítulo | Termo literal no fonte |
|---|---|
| 1 | `mathematical method` |
| 1 | `knot theory!program and method` |
| 2 | `normal planes` |
| 2 | `orthogonal projection!normal planes` |
| 3 | `Reidemeister theorem` |
| 4 | `Reidemeister moves` |
| 4 | `link!diagram` |
| 4 | `crossing!number` |
| 4 | `ambient isotopy` |
| 4 | `planar isotopy` |
| 4 | `over/under information` |
| 4 | `tame link` |

**Contagem:** 12 macros de índice; capítulos 1–4 possuem entradas; capítulos 5–43 não apresentam macros `\\index` nas fontes consultadas. O arquivo `ch05-table-unknot-hopf-unlink.tex` é fragmento de teste separado e não é incluído pelo mestre; não foi contado como capítulo adicional.

## Lacunas evidentes para uma revisão editorial futura

O inventário indica que o índice está muito incompleto em relação ao escopo dos capítulos. Entre os assuntos presentes no manuscrito e que devem ser avaliados para indexação, sem inserção automática nesta etapa, estão:

- diagramas de nós e enlaces, movimentos de Reidemeister I–III, projeções regulares, cruzamentos e número de cruzamentos;
- invariantes de Alexander e Jones, cálculo de Fox e grupos de nós;
- nós toroidais, superfícies de Seifert, gênero e cirurgias de Dehn;
- espaços lenticulares, equivalências de homotopia simples e torção de Reidemeister;
- grupos de Whitehead, unidades de anéis de grupo, grupos ciclotômicos e unidades de Bass;
- quadrados de Milnor, sequências de Mayer–Vietoris e mapas celulares;
- torção de Whitehead para grupos cíclicos e comparação C15/C21;
- isotopia ambiente, categorias PL/suave, modelos auxiliares, auditoria AH e problemas em aberto.

Esta lista é uma **pauta de candidatos para curadoria**, não uma lista de entradas aprovadas. Não foram criadas macros para esses termos porque ainda é necessário determinar forma preferida, sinônimos, hierarquia, pontos de entrada e páginas após a prova final.

## Próximo procedimento editorial

1. Definir vocabulário controlado e forma preferida de cada conceito, com remissivas apenas quando justificadas.
2. Selecionar termos a partir do conteúdo de cada capítulo, não somente dos títulos.
3. Inserir macros `\\index` nos pontos de primeira definição, discussão substancial e resultados relevantes; evitar indexar toda ocorrência.
4. Depois do build, inspecionar o `.idx` e o `.ind`, verificar agrupamento, subentradas, ordenação, duplicatas e páginas.
5. Repetir a inspeção após mudanças de paginação e registrar o artefato/commit.

## Estado

O índice remissivo **não está editorialmente completo**. A geração técnica MakeIndex pode funcionar, mas isso não substitui a curadoria de conteúdo. Nenhuma entrada fictícia ou página presumida foi adicionada. A revisão visual do índice final depende do PDF atualizado.


## Confirmação no artefato build 218

O PDF do build 218 (artefato 18451240600) tem 213 páginas. O índice aparece na página física 213 (página impressa 195) e reproduz exatamente as 12 entradas inventariadas acima. A renderização do índice foi legível, sem entradas cortadas. Isso confirma a geração MakeIndex, mas também confirma que o índice atual cobre somente os termos já indexados nos capítulos 1–4; a lacuna editorial dos capítulos 5–43 permanece.

## Pauta de candidatos por capítulo (curadoria pendente)

Os termos abaixo foram extraídos dos títulos e seções das fontes LaTeX atuais. São **candidatos de trabalho**, não macros `\\index` inseridas. A forma final deve ser normalizada (singular/plural, sinônimos, hierarquia e remissivas) e confirmada pela leitura do texto de cada capítulo.

| Cap. | Candidatos a avaliar |
|---:|---|
| 5 | unknot; Hopf link; linking number; crossing number; Alexander polynomial; Jones polynomial |
| 6 | Borromean rings; unlink; pretzel links; distinguishing power of invariants; Alexander polynomial; Jones polynomial |
| 7 | Dehn surgery; trefoil; Seifert fibered spaces; rational Euler number; orbifold base |
| 8 | torus knots; braid closure; Seifert surface; Euler characteristic |
| 9 | ribbon graph; darts; permutations; Seifert surface |
| 10 | triangulation; genus-one surface; cell counts; Euler characteristic |
| 11 | ribbon thickening; simplicial complex; regular neighborhood |
| 12 | braid closure; Seifert smoothing; bands; trefoil |
| 13 | Seifert matrix; Alexander polynomial; minimal genus; genus bound |
| 14 | Fox derivatives; free group ring; Alexander ideal; group presentation |
| 15 | trefoil group; central element; quotient group; abelianization; meridian |
| 16 | peripheral subgroup; regular fiber; Dehn filling slopes; peripheral structure |
| 17 | Seifert geometry; orbifold base; rational Euler number; trefoil surgery |
| 18 | exceptional Dehn fillings; lens-space criterion; fundamental group; first homology |
| 19 | lens spaces; Reidemeister classification; fundamental group; homology |
| 20 | Reidemeister torsion; local coefficients; cellular chain complex |
| 21 | simple homotopy; elementary expansions and collapses; Whitehead torsion; homotopy equivalence |
| 22 | Whitehead group of C7; group ring; Bass units; rank |
| 23 | Bass units; character evaluation; logarithmic map; real embeddings |
| 24 | real cyclotomic subfield; cyclotomic units; logarithmic embedding; regulator |
| 25 | multiplicative independence; real cubic field; logarithmic determinant; finite index |
| 26 | fundamental units; Galois action; regulator; unit index |
| 27 | Bass character determinants; real unit lattice; determinant |
| 28 | cyclotomic Milnor square; Mayer–Vietoris sequence; algebraic K-theory; pullback square |
| 29 | Bass-unit index; residual reduction; Whitehead group; unit coordinates |
| 30 | integral C15 gluing; external boundary; residual unit; Whitehead class; AH.854; AH.886 |
| 31 | arithmetic multiplier orbits; sign involution; Chinese remainder theorem; odd orders |
| 32 | C21; Whitehead torsion; residual unit; integral unit; multiplier orbits |
| 33 | Reidemeister III; spatial normal form; ambient isotopy; marked boundary; tangle |
| 34 | SVG; exact crossings; marked planar boundary; spatial isotopy; crossing census |
| 35 | Milnor square; Mayer–Vietoris sequence; algebraic K-theory; pullback |
| 36 | integral unit lattice; logarithmic map; regulator; saturation; Smith normal form |
| 37 | cellular chain maps; universal cover; chain identities; lens spaces |
| 38 | mapping cone; elementary cancellations; Reidemeister torsion; Whitehead torsion; local coefficients |
| 39 | C15; integral pullback; external boundary; residual unit; auxiliary models; topological identification |
| 40 | C21; admissible multipliers; residual unit; Whitehead torsion; order |
| 41 | arithmetic orbits; topological classification; lens-space criteria; sign orbits |
| 42 | levels of evidence; open problems; AH.854; AH.886; audit protocols |
| 43 | research directions; geometric C15 problem; Whitehead torsion; epistemic status |

## Priorização editorial sugerida

1. **Fundamentos (5–21):** conceitos topológicos e invariantes clássicos; devem receber as entradas mais usadas pelo leitor.
2. **Álgebra e K-teoria (22–29, 35–38):** separar termos principais de exemplos específicos (`C_7`, `C_{21}`, lens spaces) e criar subentradas quando houver distinção conceitual real.
3. **C15/C21 e pesquisa recente (30–34, 39–43):** indexar identificadores AH apenas quando forem úteis como trilha de auditoria; não transformar cada código AH em entrada do índice geral.
4. Evitar entradas repetidas para variantes de escrita como “Whitehead torsion” e “torsion of Whitehead”; escolher forma preferida e remissivas justificadas.

A pauta não altera o índice gerado no build 218. Nenhum termo desta lista foi inserido automaticamente.
