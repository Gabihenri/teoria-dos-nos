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


## Curadoria efetiva dos capítulos 5–10 (02/01/2027)

A pauta foi confrontada com o texto LaTeX real. Foram inseridos **36 comandos `\\index{...}`** em ocorrências conceitualmente centrais dos capítulos 5–10. As entradas hierárquicas agrupam exemplos sob conceitos principais; duas remissivas `see` foram usadas somente para variantes úteis de consulta (`trefoil` e `Seifert genus`). Não foi feita indexação mecânica de toda ocorrência.

| Capítulo | Entradas inseridas | Local no fonte LaTeX |
|---:|---|---|
| 5 | `Jones polynomial`; `Alexander polynomial`; `knot!unknot`; `link!Hopf link`; `linking number`; `link!unlink` | `ch05-unknot-hopf-link.tex`: linhas 12, 17, 21, 41, 49 e 58; convenções, definições e seções do unknot/Hopf. |
| 6 | `topological invariant`; `Alexander invariant!Fox calculus`; `link!Borromean rings`; `Milnor invariant!triple linking number`; `Alexander polynomial`; `Jones polynomial`; `knot!pretzel` | `ch06-invariant-limits.tex`: linhas 5, 7–10 e 12; definição, comparação Borromean/unlink, polinômios e exemplo pretzel. |
| 7 | `Dehn surgery`; `knot!trefoil`; `trefoil|see{knot}`; `Seifert fiber`; `Dehn filling`; `orbifold base`; `rational Euler number` | `ch07-dehn-surgery-trefoil.tex`: linhas 3, 14, 21 e 36; título, convenções periféricas, preenchimento e dados Seifert. |
| 8 | `knot!torus knot`; `braid!closure`; `Seifert surface`; `Seifert algorithm`; `genus!Seifert surface`; `Seifert genus|see{genus}` | `ch08-torus-knots-seifert-surfaces.tex`: linhas 3, 50, 63–64, 73 e 81; definição, descrição por trança e construção da superfície. |
| 9 | `ribbon graph`; `ribbon graph!darts`; `ribbon graph!permutation model`; `Euler characteristic`; `genus`; `Seifert surface!ribbon model` | `ch09-trefoil-ribbon-seifert-surface.tex`: linhas 3, 19, 47–48; modelo combinatório e auditoria da superfície. |
| 10 | `triangulation`; `surface!punctured torus`; `Euler characteristic`; `triangulation!punctured torus` | `ch10-triangulated-genus-one-surface.tex`: linhas 3, 8, 29 e 67; construção, identificação da superfície e contagem celular. |

**Contagem:** 36 macros; 34 entradas principais/subentradas e 2 remissivas. As páginas impressas ainda não são registradas neste relatório, pois dependem do MakeIndex no novo PDF.

### Critério editorial e limites

- Os termos foram colocados na primeira definição ou na passagem que sustenta a discussão principal, não em cada repetição.
- Exemplos específicos foram subordinados a categorias (`knot!`, `link!`, `ribbon graph!`, `genus!`, `triangulation!`) quando a relação hierárquica ajuda a navegação.
- As remissivas apontam para entradas que também existem: `trefoil` para `knot!trefoil`, e `Seifert genus` para `genus`.
- Não foram adicionados termos de títulos que não fossem desenvolvidos no texto, nem números de página antecipados.
- O MakeIndex ainda precisa ser validado no build posterior a estes commits, inclusive quanto à ordenação e renderização das remissivas.

## Confirmação das execuções CI e publicação (02/01/2027)

- **Build 233** — run `53262258805`, commit `a889cd6`: concluído com sucesso; PDF 213 páginas. O log confirma abertura de `main.idx` e leitura de `main.ind`; BibTeX processou 19 entradas com zero warnings; não há mensagens de referências/citações indefinidas. Overfulls no PDF: 0,31857 pt (cap. 21), 0,10214 pt (cap. 30), 3,70724 pt (cap. 33) e 1,30823 pt (cap. 41). **Este build precede as macros dos capítulos 5–10**, portanto seu índice ainda não valida as 36 inserções.
- **Pages 5117** — run `53262258850`, commit `a889cd6`: concluído com sucesso e artefato `18451860290` gerado. O HTML do artefato foi inspecionado: a página mostra o inventário antigo de 12 entradas e não contém a curadoria dos capítulos 5–10, pois é anterior a ela.
- **Build 242** — run `53262448126`, commit `715147b`: em execução na última consulta; a compilação do mestre concluiu e o teste dos ambientes matemáticos estava em andamento. Este commit contém as macros dos capítulos 5–10. Ainda sem PDF final/artefato para confirmar o índice gerado, a ordenação das remissivas, os overfulls e as referências/citações da revisão nova.
- **Pages 5129** — run `53262519295`, commit `89dee13`: em execução; ainda sem artefato publicado. Pages 5117 não é a publicação da curadoria atual.

A tentativa de abrir diretamente `https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/` nesta sessão retornou erro de acesso. Portanto, a verificação do site público servido **não foi concluída**. A inspeção de artefato HTML de Pages é evidência da saída construída, não substitui o acesso direto ao domínio.

### Inspeção visual do índice no PDF do build 233

A página física 213 (página impressa 195) foi renderizada e inspecionada. A tipografia, hierarquia das subentradas e espaçamento estão legíveis; não há corte, colisão ou extrapolação da mancha. O conteúdo ainda contém somente as 12 entradas dos capítulos 1–4, como esperado para o commit anterior à curadoria 5–10. A nova renderização com 36 macros adicionais depende do build 242.


## Revalidação da remissiva trefoil

No PDF do build 242 a subentrada `knot / trefoil` apareceu corretamente, mas a remissiva autônoma `trefoil` não foi renderizada. Para evitar uma remissiva apontando para subentrada aninhada que o MakeIndex não apresentou, a fonte foi ajustada para `\\index{trefoil|see{knot}}`, apontando para o termo-pai visível. O ajuste está no commit `cba532b4` e depende de novo build para validação. A remissiva `Seifert genus, see genus` foi renderizada corretamente no build 242.

## Curadoria efetiva dos capítulos 11–16 (02/01/2027)

A leitura das seis fontes LaTeX reais resultou em **36 macros `\\index{...}`**. Foram escolhidas definições, resultados ou passagens que introduzem efetivamente os conceitos; não houve indexação de repetições. A hierarquia foi usada quando há relação clara de espécie/tema. Não foram criadas remissivas artificiais: nos seis capítulos não apareceu uma variante lexical independente que justificasse um `see` adicional sem duplicar a entrada principal.

| Capítulo | Entradas inseridas | Local no fonte LaTeX |
|---:|---|---|
| 11 | `triangulation!ribbon surface`; `simplicial complex`; `Euler characteristic`; `surface!orientability`; `genus`; `surface!boundary components` | `ch11-triangulated-ribbon-thickening.tex`: linhas 6, 9, 26, 26, 28 e 30; construção da triangulação abstrata, contagens e classificação da superfície. |
| 12 | `braid group`; `braid!closure`; `braid!endpoint permutation`; `Seifert algorithm!oriented smoothing`; `Seifert surface!bands`; `Seifert surface` | `ch12-trefoil-braid-closure-seifert.tex`: linhas 16, 21, 23, 36, 38 e 54; apresentação da trança, fecho, permutação e construção de Seifert. |
| 13 | `Alexander polynomial!span inequality`; `Seifert matrix`; `Seifert surface!push-off`; `Alexander polynomial`; `Laurent polynomial!span`; `Seifert algorithm` | `ch13-trefoil-minimal-genus-alexander.tex`: linhas 10, 19, 25, 36, 46 e 59; limite inferior, matriz, normalização e argumento de gênero mínimo. |
| 14 | `Wirtinger presentation`; `abelianization`; `Fox calculus`; `Alexander matrix`; `Alexander ideal`; `Alexander polynomial` | `ch14-fox-calculus-trefoil.tex`: linhas 13, 21, 27, 57, 63 e 64; apresentação, derivadas, matriz e ideal de Alexander. |
| 15 | `knot group!trefoil`; `braid relation`; `group center`; `quotient group`; `abelianization` | `ch15-trefoil-group-structure.tex`: linhas 11, 20, 33, 48 e 65; transformação de apresentação, elemento central, quociente e abelianização. |
| 16 | `peripheral subgroup`; `meridian`; `longitude!preferred`; `Seifert fiber!peripheral slope`; `boundary torus`; `slope`; `slope!distance` | `ch16-trefoil-peripheral-structure.tex`: linhas 12, 14 (duas entradas), 27, 42, 65 e 71; definição periférica, meridiano/longitude e distância entre inclinações. |

**Contagem acumulada:** 84 macros nos capítulos 1–16 (12 preexistentes nos capítulos 1–4, 36 inseridas nos capítulos 5–10 e 36 inseridas nos capítulos 11–16). Esta é uma contagem de macros na fonte, não de linhas finais do índice: MakeIndex consolida termos repetidos e distribui referências de página. A conferência da paginação e de possíveis colisões fica condicionada ao próximo PDF de prova.

### Critérios e ressalvas

- O capítulo 11 descreve uma triangulação da superfície abstrata; a entrada não implica uma realização espacial da curva trevo.
- O capítulo 12 trata do fecho de trança e da construção diagramática de Seifert, não de uma malha PL coordenada em `R^3`.
- Os capítulos 13–14 indexam métodos independentes para o polinômio de Alexander; as verificações computacionais não são apresentadas como prova dos teoremas gerais.
- O capítulo 15 distingue consequências algébricas da apresentação e interpretação topológica clássica.
- O capítulo 16 distingue dados algébricos de entradas topológicas clássicas sobre o subgrupo periférico.
- Não foram inseridas remissivas `see` adicionais porque não se identificou sinônimo/variante de consulta que melhorasse a navegação sem duplicar termos já indexados.

## Build 243 — confirmação da remissiva trefoil (02/01/2027)

- Run `53262708517`, build 243, commit `cba532b4`, artefato `18451940288`; o job de compilação e validação concluiu com sucesso.
- PDF: 214 páginas.
- O índice gerado agora apresenta explicitamente `trefoil, see knot` na página impressa 196; a remissiva `Seifert genus, see genus` também permanece correta.
- As páginas físicas 213–214 foram renderizadas e inspecionadas. A página 213 tem duas colunas com hierarquia legível; a página 214 contém três entradas finais, sem cortes ou colisões. A segunda página continua visualmente esparsa, compatível com a cobertura parcial do índice.
- BibTeX: 19 entradas, `warning$ -- 0`. Não foram encontradas referências/citações indefinidas.
- Overfulls residuais inalterados: 0,31857 pt (cap. 21); 0,10214 pt (cap. 30); 3,70724 pt (cap. 33); 1,30823 pt (cap. 41).
- **Limite de escopo:** build 243 precede a curadoria dos capítulos 11–16; portanto, não valida as 36 macros novas desta rodada. A próxima compilação deverá confirmar as entradas dos capítulos 11–16 e sua paginação.

### Publicação e acesso direto (02/01/2027)

- Pages 5135 (run `53262772933`, commit `340cd6a3`) concluiu com sucesso. O artefato HTML foi inspecionado e confirma a página de estado com build 242, auditoria do índice e 48 macros nos capítulos 1–10. Ele antecede a curadoria 11–16.
- Pages 5145 (run `53263013027`, commit `2ff05b56`) está pendente na última consulta; é a publicação que contém o inventário atualizado até o capítulo 16.
- A abertura direta de `https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/` foi tentada novamente e retornou “URL is not accessible via this tool”. Assim, não declaro o site público diretamente verificado; a evidência disponível é o artefato Pages 5135, anterior às alterações mais recentes.

### Estado do ciclo seguinte (consulta final desta rodada)

- Build 250 (run `53263001653`, commit `e7812c41`) está em execução, ainda na etapa de compilação LaTeX; não há artefato PDF disponível. Esse commit já contém as macros dos capítulos 11–16. Portanto, ainda não é possível certificar a paginação dessas novas entradas nem medir eventuais alterações nos overfulls.
- Pages 5145 foi cancelado por concorrência. Pages 5146 (run `53263041211`, commit `3f4c3dda`) está pendente e corresponde ao inventário público mais recente.

## Curadoria efetiva dos capítulos 17–22 (02/01/2027)

A leitura das fontes LaTeX dos capítulos 17–22 resultou em **37 macros `\\index{...}`**. Foram indexados conceitos introduzidos ou usados como pivôs de argumentos, classificações e cálculos; não foram indexadas repetições de contexto.

| Capítulo | Entradas inseridas | Local no fonte LaTeX |
|---:|---|---|
| 17 | `orbifold Euler characteristic`; `slope`; `orbifold!base`; `Seifert geometry!spherical`; `Seifert geometry!Euclidean`; `Seifert geometry!hyperbolic`; `Seifert manifold!rational Euler number`; `geometrization theorem` | `ch17-trefoil-surgery-geometries.tex`, linhas 10, 13, 32, 32, 32, 33, 35 e 45; classificação do orbifold base e geometria do preenchimento. |
| 18 | `Dehn filling`; `slope!distance`; `lens space!trefoil surgery`; `Dehn surgery!fundamental group`; `homology!first homology` | `ch18-exceptional-trefoil-fillings.tex`, linhas 5, 7, 9, 19 e 27; critério de inclinação excepcional, grupo e homologia. |
| 19 | `lens space`; `universal cover`; `lens space!Reidemeister classification`; `Heegaard splitting`; `modular orbit`; `Reidemeister torsion` | `ch19-lens-space-classification.tex`, linhas 5, 7, 11, 15, 17 e 22; classificação orientada/não orientada e separação de exemplos. |
| 20 | `CW complex!lens-space structure`; `local coefficient system`; `acyclic chain complex`; `Reidemeister torsion!lens space`; `Reidemeister torsion!indeterminacy`; `cyclotomic integer` | `ch20-reidemeister-torsion-lens-spaces.tex`, linhas 5, 9, 11, 13, 15 e 19; complexo celular, representação, aciclicidade e fórmula de torção. |
| 21 | `homotopy equivalence`; `simple homotopy!elementary expansion`; `simple-homotopy equivalence`; `Whitehead torsion`; `Whitehead criterion`; `lens space!simple-homotopy classification` | `ch21-simple-homotopy-whitehead-torsion.tex`, linhas 5, 7, 7, 9, 11 e 15; distinções de equivalência e critério de Whitehead. |
| 22 | `group ring!augmentation`; `Whitehead group`; `Whitehead group!rank formula`; `Bass unit`; `mapping cylinder!relative chain complex`; `Whitehead criterion` | `ch22-whitehead-group-c7.tex`, linhas 6, 6, 10, 14, 23 e 25; anel de grupo, posto, unidades de Bass e obstrução de torção. |

**Contagem acumulada:** 121 macros nos capítulos 1–22: 12 preexistentes nos capítulos 1–4, 36 inseridas nos capítulos 5–10, 36 nos capítulos 11–16 e 37 nos capítulos 17–22. A contagem é de comandos na fonte, não de linhas distintas no índice final: entradas repetidas são consolidadas pelo MakeIndex.

### Hierarquia e limites

- Foram usadas subentradas onde há relação taxonômica/temática clara: geometrias de Seifert, preenchimentos, classificação de lens spaces, torção de Reidemeister e grupo de Whitehead.
- Não foram acrescentadas remissivas `see` novas: os capítulos não introduzem sinônimos independentes que justifiquem remissão adicional sem duplicação.
- O capítulo 17 distingue geometria do orbifold base e geometria tridimensional do espaço total.
- Os capítulos 21–22 se referem ao exemplo de lens spaces com grupo cíclico (C_7), não à colagem geométrica C15.
- A torção de Whitehead de uma equivalência celular específica entre (L(7,1)) e (L(7,2)) continua sem coordenadas explícitas. O cálculo de `Wh(C_7)` não resolve esse problema.
- A identificação da colagem C15 e `Wh(C15)` permanecem em aberto.
- O build 250 ainda não terminou; a paginação e a renderização das novas entradas 11–22 não estão validadas por PDF nesta rodada.

## Verificação do build 250 e Pages 5146 (02/01/2027)

- **Build 250** — run `53263001653`, commit `e7812c41`, sucesso; PDF de 214 páginas, artefato `18450878544`. O MakeIndex gerou índice e as entradas dos capítulos 11–16 foram confirmadas no PDF. As páginas físicas 213–214 foram renderizadas e inspecionadas: duas colunas na primeira, continuação em uma coluna na segunda, recuos e hierarquia legíveis, sem cortes/colisões. As remissivas `Seifert genus, see genus` e `trefoil, see knot` aparecem corretamente.
- BibTeX: 19 itens, zero warnings; nenhuma referência/citação indefinida.
- Overfulls residuais: 0,31857 pt (cap. 21); 0,10214 pt (cap. 30); 3,70724 pt (cap. 33); 1,30823 pt (cap. 41), sem mudança em relação ao build 243.
- **Limite:** build 250 é anterior às 37 macros dos capítulos 17–22; valida apenas as inserções até o capítulo 16. Auditoria dedicada: [build 250 — índice e inspeção visual](auditoria-indice-remissivo-build250-2027-01-02.md).
- **Pages 5146** — run `53263041211`, commit `3f4c3dda`, sucesso; artefato `18451521422`. O HTML `livro-volume-I/index.html` foi inspecionado e contém o estado de 84 macros nos capítulos 1–16. É anterior à curadoria 17–22.
- A tentativa de abrir diretamente `https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/` falhou: a URL não ficou acessível nesta sessão. Não declaro verificação direta do site público.
- **Build 257** — run `53263213177`, commit `347e8275`, em execução na última consulta; inclui as 37 macros dos capítulos 17–22. Ainda sem PDF/artefato final.
- **Pages 5156** — run `53263213094`, commit `347e8275`, pendente na última consulta; é a publicação que inclui a página editorial atualizada até 121 macros nos capítulos 1–22.

## Curadoria efetiva dos capítulos 23–28 (02/01/2027)

A leitura direta dos seis arquivos LaTeX dos capítulos 23–28 resultou em **35 macros `\\index{...}`**. As inserções acompanham definições, teoremas, construções e invariantes que estruturam cada capítulo; não foram repetidas mecanicamente nas ocorrências subsequentes.

| Capítulo | Entradas inseridas | Local no fonte LaTeX |
|---:|---|---|
| 23 | `character!cyclotomic evaluation`; `cyclotomic unit`; `unit!logarithmic map`; `character!complex conjugation`; `group ring!augmentation`; `unit lattice!logarithmic embedding` | `ch23-bass-character-evaluations-c7.tex`, linhas 4, 20, 21, 22, 26 e 30; avaliação dos Bass units e mapa logarítmico real. |
| 24 | `cyclotomic field!maximal real subfield`; `Dirichlet unit theorem`; `minimal polynomial`; `field discriminant`; `unit!logarithmic embedding`; `regulator`; `unit group!fundamental units` | `ch24-real-cyclotomic-subfield-c7.tex`, linhas 4, 9, 26, 32, 47 (duas entradas) e 67; subcampo real, unidade, discriminante e regulador candidato. |
| 25 | `unit group!finite index`; `real embedding`; `algebraic number!isolating interval`; `unit!logarithmic determinant`; `unit!multiplicative independence`; `interval arithmetic` | `ch25-cyclotomic-unit-independence-c7.tex`, linhas 10, 12 (duas entradas), 33, 46 e 48; isolamento racional e certificado do determinante logarítmico. |
| 26 | `ring of integers!integral basis`; `Galois group!action on units`; `unit group!fundamental units`; `unit group!index one`; `regulator`; `unit lattice` | `ch26-cyclotomic-unit-index-c7.tex`, linhas 30 (duas entradas), 58, 99, 104 e 138; base integral, ação de Galois e identificação da base fundamental. |
| 27 | `group algebra!rational decomposition`; `Whitehead group!trivial units`; `field norm!relative norm`; `lattice!determinant`; `Hasse unit index` | `ch27-bass-determinant-c7.tex`, linhas 19, 27, 30, 97 e 111; decomposição racional, norma relativa e comparação de reticulados. |
| 28 | `ring!fiber product`; `Milnor square`; `algebraic K-theory!Mayer--Vietoris sequence`; `finite field!residue field`; `SK1`; `Bass unit!Milnor-square compatibility` | `ch28-milnor-square-c7.tex`, linhas 20, 60, 62, 80, 84 e 88; quadrado cartesiano, sequência exata e condição de colagem. |

**Contagem acumulada:** 156 macros nos capítulos 1–28: 12 preexistentes nos capítulos 1–4, 36 inseridas nos capítulos 5–10, 36 nos capítulos 11–16, 37 nos capítulos 17–22 e 35 nos capítulos 23–28. Contagem de comandos no fonte, não de termos únicos renderizados: o MakeIndex consolida entradas iguais e páginas.

### Hierarquia e cautelas

- Subentradas separam as especializações conceituais: avaliações por caracteres, unidades, embeddings, grupos de Whitehead e compatibilidade do quadrado de Milnor.
- Não foram inseridas remissivas `see` adicionais; não há neste bloco sinônimos independentes com vantagem editorial clara.
- O capítulo 26 atribui o resultado de base fundamental ao teorema/tabela externa citada, não ao verificador computacional.
- O capítulo 27 mantém a ressalva de que o determinante 18 descreve a sub-rede das unidades Bass sob a identificação indicada; não prova que elas formem uma base integral de `Wh(C_7)`.
- O capítulo 28 registra a condição de colagem do quadrado de Milnor, sem afirmar geração integral de `K_1(R)` ou `Wh(C_7)`.
- Nada disso resolve a colagem geométrica C15 nem `Wh(C15)`, que continuam em aberto.

## Build 257 e Pages 5160 (02/01/2027)

- **Build 257** — run `53263213177`, commit `347e8275`, sucesso; artefato `18452275054`; PDF de 215 páginas.
- O PDF contém e confirma as entradas dos capítulos 17–22 no índice. Foram conferidas no texto extraído, entre outras, `Whitehead criterion`, `Whitehead group`, `Whitehead torsion`, `Bass unit`, `mapping cylinder`, `Seifert geometry` e `rational Euler number`.
- Inspeção visual dedicada das páginas físicas 214–215 (páginas impressas 196–197): a página 214 mantém duas colunas legíveis, com recuos coerentes; a página 215 contém quatro entradas finais no alto da página e grande área em branco. Não há corte nem sobreposição; a última página é esparsa, mas a composição está íntegra.
- PDF de 215 páginas; `Tagged: no` (PDF/UA pendente). BibTeX: 19 entradas, zero warnings. Nenhuma referência/citação indefinida.
- Overfulls residuais: 0,31857 pt (cap. 21, linha 14); 0,10214 pt (cap. 30, linhas 179–182); 3,70724 pt (cap. 33, linhas 6–12); 1,30823 pt (cap. 41, linhas 48–59). Não houve alteração material em relação ao build 250.
- **Limite:** build 257 antecede a curadoria dos capítulos 23–28. Não valida as 35 macros inseridas nesta rodada.
- **Pages 5160** — run `53263351826`, commit `c9504118`, sucesso; artefato `18451252664`. O artefato HTML foi gerado para a versão editorial que registrava 121 macros até os capítulos 22; é anterior às novas inserções 23–28.
- A tentativa de acesso direto ao site público deve ser repetida após a publicação da atualização corrente. A inspeção de artefato Pages não substitui a verificação direta da URL.

## Curadoria efetiva dos capítulos 29–34 (02/01/2027)

A leitura direta dos fontes dos capítulos 29–34 resultou em **38 macros `\\index{...}`**. Os termos foram inseridos em passagens de definição, argumento estrutural, construção ou certificado, sem replicação de cada ocorrência posterior.

| Capítulo | Entradas inseridas | Local no fonte LaTeX |
|---:|---|---|
| 29 | `group ring!residual reduction`; `Milnor square!compatibility condition`; `Whitehead group!identification`; `Whitehead group!trivial units`; `unit lattice!integral basis`; `Bass units!subgroup index` | `ch29-bass-index-whitehead-c7.tex`, linhas 63, 84, 103, 122, 160 e 184; redução residual, identificação com Wh(C7), quociente por unidades triviais e índice Bass. |
| 30 | `integral gluing!algebraic and geometric distinction`; `Milnor square!boundary map`; `residual quotient!order two`; `Whitehead group!candidate residual unit`; `finite search!bounded classification`; `C15 gluing!topological identification` | `ch30-integral-c15-gluing-synthesis.tex`, linhas 14, 38, 70, 92, 147 e 183; separação entre modelo algébrico e colagem geométrica, classe de fronteira e problema topológico não resolvido. |
| 31 | `involution!sign`; `congruence!roots of unity modulo odd order`; `arithmetic orbit!sign orbit`; `Chinese remainder theorem`; `prime power!square roots of unity`; `Whitehead torsion!arithmetic limitation` | `ch31-arithmetic-multiplier-orbits-odd-orders.tex`, linhas 12, 22, 33, 40, 46 e 86; contagem das soluções e órbitas de sinal para n ímpar. |
| 32 | `lens space!multiplier`; `group ring!residual unit`; `integral group ring!unit certificate`; `Whitehead torsion!lens-space self-equivalence`; `arithmetic orbit!torsion comparison`; `group ring!augmentation`; `Higman theorem` | `ch32-whitehead-torsion-lens-21.tex`, linhas 12, 23, 49, 72, 80 e 84; multiplicadores, unidade residual, certificado integral e comparação de torção. |
| 33 | `Reidemeister III!spatial normal form`; `ambient isotopy!explicit shear`; `knot diagram!projection`; `Reidemeister III!triple point`; `vector field!compact support`; `tangle!marked endpoints` | `ch33-explicit-spatial-reidemeister-iii.tex`, linhas 4, 22, 39, 48, 55 e 74; forma normal espacial, isotopia ambiente, projeção e condição de fronteira marcada. |
| 34 | `Reidemeister III!crossing census`; `marked disk!boundary correspondence`; `piecewise-linear map!disk correspondence`; `piecewise-linear isotopy!event analysis`; `planar graph!marked obstruction`; `ambient isotopy!spatial certificate`; `crossing!projected geometric census` | `ch34-svg-geometric-correspondence-reidemeister-iii.tex`, linhas 13, 50 (duas entradas), 65, 84, 106 e 133; correspondência SVG, análise de eventos, obstruções marcadas e censo de cruzamentos. |

**Contagem acumulada:** 194 macros nos capítulos 1–34: 12 preexistentes nos capítulos 1–4, 36 nos capítulos 5–10, 36 nos capítulos 11–16, 37 nos capítulos 17–22, 35 nos capítulos 23–28 e 38 nos capítulos 29–34. A contagem é de comandos no fonte; termos idênticos em capítulos diferentes são consolidados pelo MakeIndex.

### Hierarquia e limites

- Subentradas distinguem a condição de compatibilidade do quadrado de Milnor, as órbitas aritméticas, os tipos de certificados de unidade e as etapas do argumento de isotopia ambiente.
- Não foram acrescentadas remissivas `see`: não se identificou variante lexical autônoma cuja remissão fosse mais útil do que a entrada hierárquica.
- O capítulo 30 explicita que a classe de fronteira em um modelo de pullback auxiliar não é automaticamente a torção de Whitehead da colagem geométrica original C15.
- Os capítulos 33–34 distinguem censo de cruzamentos projetados, correspondências PL específicas e isotopia ambiente; AH.854 não é homologada por AH.886.
- A colagem C15 e `Wh(C15)` permanecem em aberto.

## Build 264 — falha diagnosticada e correção aplicada

- Build 264: run `53263589405`, commit `8347c690`, falhou na compilação LaTeX antes de produzir PDF ou artefato.
- Causa identificada no log: macro `\\index{minimal polynomial}` foi colocada dentro do ambiente de matemática em `ch24-real-cyclotomic-subfield-c7.tex`, linha 26. O erro fatal foi `Display math should end with $$`.
- Correção aplicada: a expressão matemática original foi restaurada sem macro interna; a macro foi movida para a frase em texto corrido que afirma que (f) é o polinômio minimal.
- O build 264 não produziu PDF; por isso não há validação das entradas 23–28, nem novos resultados confiáveis de BibTeX/referências/overfulls para esse run. As mensagens de referências e citações indefinidas no log ocorreram antes do ciclo normal de resolução, porque a compilação foi interrompida.
- A correção e a curadoria 29–34 são posteriores ao build 264. É necessária uma nova execução para validar as fontes atuais.
- Pages 5169: run `53263589401`, sucesso no commit `8347c690`, anterior às correções e à curadoria 29–34. Não valida a página editorial atual.

- **Pages 5169** — run `53263589401`, sucesso no commit `8347c690`; anterior à correção do erro de matemática e à curadoria 29–34.
- **Pages 5182** — run `53263860049`, pendente na última consulta, commit `9f1d34ca`; é a execução que incorpora a página editorial atualizada com 194 macros até o capítulo 34. Ainda não há artefato de publicação confirmado.
- Acesso direto à página `https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/` foi tentado novamente nesta rodada e retornou “URL is not accessible via this tool”. Não há declaração de verificação direta do site.

## Curadoria efetiva dos capítulos 35–40 e varredura preventiva (02/01/2027)

Foram inseridas **35 macros** em ocorrências conceitualmente centrais dos capítulos 35–40. As entradas foram associadas aos títulos das seções correspondentes, sempre fora de expressões matemáticas.

| Capítulo | Entradas inseridas | Local no fonte LaTeX |
|---:|---|---|
| 35 | `Milnor square!definition and surjectivity`; `algebraic K-theory!Mayer--Vietoris sequence`; `Milnor square!integral group-ring example`; `group ring!residual compatibility`; `ring!pullback`; `Milnor square!limits of patching` | `ch35-milnor-squares-mayer-vietoris.tex`, seções Definitions, Milnor Mayer–Vietoris sequence, example Z[C7], Residual compatibility, formal pullback example e Limits. |
| 36 | `unit group!logarithmic embedding`; `regulator!lattice covolume`; `unit lattice!integral coordinates`; `lattice!saturation`; `Smith normal form!invariant factors`; `unit lattice!finite-index quotient` | `ch36-integral-unit-lattices.tex`, seções Embeddings, Regulator, Integral coordinates, Saturation, Smith normal form e exemplo C7. |
| 37 | `cellular chain map!conventions`; `lens space!universal-cover chain complex`; `cellular chain map!components`; `chain map!commuting boundary identities`; `chain map!topological realization limits`; `Whitehead torsion!convention dependence` | `ch37-cellular-chain-maps-lens-spaces.tex`, seções Aim/conventions, Universal-cover complexes, Cellular map, Verification, What verification establishes e convention warning. |
| 38 | `Reidemeister torsion!local-coefficient evaluation`; `Whitehead torsion!input data`; `mapping cone!chain complex`; `Whitehead torsion!elementary cancellation`; `Whitehead group!torsion identification`; `computational certificate!torsion verification` | `ch38-reproducible-torsion-method.tex`, seções Two invariants, Required input data, Mapping cone, Elementary cancellations, Identification e reproducible protocol. |
| 39 | `C15 gluing!integral pullback`; `Whitehead group!C15 residual unit`; `C15 gluing!auxiliary algebraic models`; `C15 gluing!topological identification`; `C15 gluing!algebraic and topological status` | `ch39-c15-algebraic-results-topological-gap.tex`, seções Integral pullbacks, Residual unit, Auxiliary models, unresolved topological identification e Epistemic status. |
| 40 | `lens space!degree-one multiplier`; `group ring!integral residual unit`; `Whitehead torsion!infinite-order class`; `cyclic group!C15--C21 comparison`; `multiplier!inversion symmetry`; `C15 gluing!unresolved geometric identification` | `ch40-c21-whitehead-torsion-comparison-c15.tex`, seções Admissible multipliers, residual unit, Torsion and order, comparison, Epistemic status e ressalva C15. |

**Contagem acumulada:** 229 macros nos capítulos 1–40: 12 nos capítulos 1–4; 36 nos 5–10; 36 nos 11–16; 37 nos 17–22; 35 nos 23–28; 38 nos 29–34; e 35 nos 35–40. A contagem é de comandos no fonte, não de termos únicos impressos.

### Varredura preventiva de matemática

A varredura dos fontes dos capítulos 1–40 encontrou uma macro dentro de matemática:
- `ch11-triangulated-ribbon-thickening.tex`, linha 28: `\\index{genus}` aparecia imediatamente após `\\boxed{g=1}` dentro de display math.
- Correção aplicada: macro removida da expressão matemática e movida para a frase em texto corrido “The resulting genus...”.
- A varredura textual por delimitadores `$` e `\\[...\\]` foi repetida nos capítulos 1–40 após a correção; não restaram ocorrências detectadas por esse critério.
- Esta é uma verificação estática preventiva, não substitui compilação LaTeX. Ambientes matemáticos menos comuns e delimitadores multilinha devem ser confirmados no próximo build.

### Estado de build e Pages nesta rodada

- Build 273 (`53263860064`), commit `9f1d34ca`: ainda em execução na última consulta; nenhum artefato PDF disponível.
- Pages 5182 (`53263860049`), commit `9f1d34ca`: artefato HTML gerado, etapa Publicar em execução na última consulta; anterior à curadoria dos capítulos 35–40.
- Pages 5183 (`53263899171`), commit `18a03092`: pendente na última consulta; também anterior à curadoria 35–40.
- As novas macros 35–40 e a correção do capítulo 11 são posteriores ao build 273 e exigem novo build. Ainda não é possível auditar as entradas 23–34 no PDF, os overfulls ou as referências/citações para o estado atual.
- O acesso direto à página pública foi tentado, mas a ferramenta retornou “URL is not accessible via this tool”; não há confirmação direta do site.

`Wh(C15)` e a identificação da colagem geométrica original permanecem em aberto.

### Auditoria do build 273 e status posterior

- Build 273: run `53263860064`, sucesso, commit `9f1d34ca`, artefato `18451996181`. PDF de 216 páginas; `Tagged: no`.
- O índice gerado contém as entradas das curadorias dos capítulos 23–34: páginas impressas 120–146 (distribuídas nas páginas físicas 133–159 do PDF; índice completo nas páginas físicas 215–216, impressas 197–198). A extração de texto confirma os termos principais dos capítulos 23–34, incluindo subentradas de unidades ciclotômicas, quadrado de Milnor, grupo de Whitehead, órbitas aritméticas, Reidemeister III, correspondência de discos e censo geométrico projetado.
- Inspeção visual das páginas físicas 215–216: duas colunas na página 215 e continuação em uma coluna na página 216; hierarquia, recuos e números de página legíveis, sem cortes ou sobreposições. A última página é esparsa, mas íntegra.
- Overfulls: os mesmos quatro residuais do build 257 — 0,31857 pt (cap. 21, linha 14); 0,10214 pt (cap. 30, linhas 179–182); 3,70724 pt (cap. 33, linhas 6–12); 1,30823 pt (cap. 41, linhas 48–59).
- BibTeX: `references.bib` processado por `abbrvnat.bst`; zero warnings BibTeX. Não foram encontradas referências ou citações indefinidas no `main.log`.
- Limitação essencial: build 273 é anterior às 35 macros dos capítulos 35–40 e à correção da macro matemática do capítulo 11. O índice nele não valida os capítulos 35–40.
- A varredura estática posterior nos capítulos 1–40 identificou e corrigiu a macro de genus no display do capítulo 11. O build 273 não inclui essa correção.

### Compilação atual após capítulos 35–40

- Build 281 (`53264130391`), commit `e9e41bfd`, e build 282 (`53264187541`), commit `228a6841`, estavam em execução na última consulta. O 282 é o build que inclui a documentação final no README; ambos incorporam a curadoria 35–40 e a correção no capítulo 11.
- Pages 5194 (`53264187565`), commit `228a6841`, estava em execução na última consulta. Pages 5193 foi cancelado por concorrência. Nenhum status de publicação final foi confirmado.
- A tentativa de acesso direto a `https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/` falhou com “URL is not accessible via this tool”. Não declarar site verificado.

### Auditoria complementar do build 281 e correção pós-build

- Build 281: run 53264130391, sucesso, commit e9e41bfd, PDF de 217 páginas, Tagged: no. O commit inclui as 35 macros dos capítulos 35–40 e a correção de genus no capítulo 11.
- O índice do build 281 contém as entradas 23–40. A extração e inspeção visual das páginas físicas 215–217 confirmam a hierarquia e os números de página; páginas 215–216 em duas colunas e página 217 com cinco linhas finais, esparsa, mas legível e sem cortes/sobreposição.
- Os quatro overfulls permaneceram idênticos aos do build 273: 0,31857 pt (cap. 21); 0,10214 pt (cap. 30); 3,70724 pt (cap. 33); 1,30823 pt (cap. 41). BibTeX sem warnings e sem referências/citações indefinidas no log.
- Ressalva de qualidade: ao inspecionar o texto do PDF 281, detectei quatro sequências malformadas de barra invertida dupla seguida de "index" impressas no corpo do capítulo 35. Eram duplicações não necessárias às entradas do índice (as seis entradas conceituais já estavam nos títulos de seção). Removi essas sequências do fonte no commit 57ff8615. Portanto, build 281 é evidência de que as macros de índice dos capítulos 35–40 foram processadas, mas não é a prova final de qualidade tipográfica do capítulo 35.
- Build 283 (53264351101), commit 57ff8615, estava em execução na última consulta e é o primeiro build posterior à correção do capítulo 35. Aguardando PDF para validação final.
- Pages 5194 (53264187565) concluiu com sucesso no commit 228a6841; Pages 5196 estava em execução no commit 6c4d8037 e Pages 5197 pendente no commit 57ff8615. A publicação mais recente com o fonte corrigido ainda não foi confirmada.

## Curadoria efetiva dos capítulos 41–43 e varredura final 1–43 (02/01/2027)

Foram inseridas **21 macros efetivas** nos capítulos 41–43, sempre junto às seções que tratam os conceitos, fora de matemática.

| Capítulo | Entradas inseridas | Local no fonte LaTeX |
|---:|---|---|
| 41 | arithmetic orbit!relation to topological classification; sign orbit!counting; lens space!homotopy and simple-homotopy criteria; lens space!homotopy without simple-homotopy equivalence; Chinese remainder theorem!sign orbits; Whitehead torsion!dependence on a specific map | ch41-arithmetic-orbits-topological-classification.tex, seções Three distinct relations, Counting sign orbits, What lens-space criteria establish, Example L(7,1)/L(7,2), Composite examples e Levels and implications. |
| 42 | mathematical evidence!proof and computational verification; open problem!Volume I; C15 gluing!original geometric problem; AH.854!event-ledger reconciliation; AH.886!restricted certification scope; Whitehead group!integral identification protocol; cellular map!topological verification protocol; PDF accessibility!structural audit | ch42-limitations-open-problems-verification.tex, seções Levels of evidence, Central open problems, subseções C15/AH.854/AH.886, protocolos algébrico e topológico, e Editorial and visual audit. |
| 43 | mathematical implication!levels of equivalence; Volume I!results and methods; C15 gluing!research direction; AH.854!global audit; Whitehead torsion!integral identification; research direction!Volume I; epistemic status!Volume I | ch43-volume-I-synthesis-directions.tex, seções A path, Results and methods, subseções C15/AH.854/Whitehead torsion, Research directions e Final epistemic status. |

**Contagem total de fonte: 250 macros de índice nos capítulos 1–43.** Distribuição: 12 (capítulos 1–4), 36 (5–10), 36 (11–16), 37 (17–22), 35 (23–28), 38 (29–34), 35 (35–40) e 21 (41–43). Contagem de comandos no fonte, não de termos únicos impressos; MakeIndex consolida repetições e referências de página.

### Varredura preventiva final dos capítulos 1–43

A inspeção estática foi repetida por lotes em todos os fontes de capítulos 1–43, verificando macros index durante matemática inline ($...$ e delimitadores \(...\)), display ($$...$$ e delimitadores \[...\]) e ambientes comuns (equation, align, gather, multline, displaymath, math, flalign, alignat, incluindo variantes com asterisco).

- A ocorrência histórica no capítulo 11 foi corrigida: a macro genus está em texto corrido e usa uma única barra invertida, de modo a ser efetivamente processada pelo LaTeX.
- A inspeção do PDF do build 283 revelou duas sequências literais restantes no capítulo 35, com barra invertida duplicada antes de index, que não eram macros MakeIndex válidas. Ambas foram removidas no commit ac25b6ef.
- Depois da correção, os lotes estáticos 1–15, 16–31 e 32–43 não detectaram nenhuma macro index dentro dos ambientes/delimitadores verificados.
- A varredura é estática e não cobre necessariamente macros matemáticas customizadas definidas em pacotes; a compilação seguinte deve ser usada como validação complementar.

### Build 283: resultado e limites da auditoria

- Build 283: run 53264351101, sucesso, commit 57ff8615, artefato 18452086970, PDF de 217 páginas, Tagged: no.
- O PDF contém os capítulos 35–40 e suas entradas no índice. As entradas novas podem ser vistas nas páginas impressas 150–177, incluindo as subentradas de Milnor square, unidades e lattices, mapping cone, torsion, C15 residual unit, degree-one multiplier e comparação C15–C21.
- O texto extraído ainda mostrava duas strings literais indexgroup ring!residual compatibility e indexMilnor square!limits of patching no corpo do capítulo 35. Essas strings foram removidas no commit posterior ac25b6ef; o PDF 283 não inclui essa correção.
- Inspeção visual das páginas físicas 215–217 (impressas 197–199): as páginas 215 e 216 têm duas colunas, hierarquia e recuos legíveis, sem cortes ou sobreposição. A página 217 contém cinco entradas finais, esparsa, mas legível e sem defeito de composição.
- Overfulls no build 283: os mesmos quatro residuais — 0,31857 pt (cap. 21, linha 14); 0,10214 pt (cap. 30, linhas 179–182); 3,70724 pt (cap. 33, linhas 6–12); 1,30823 pt (cap. 41, linhas 48–59).
- BibTeX: zero warnings; log mestre sem referências ou citações indefinidas.
- Build 283 não contém a curadoria 41–43, nem a correção final de duas strings do capítulo 35. Portanto não valida o índice até o capítulo 43.

### Pages e estado corrente

- Pages 5199: run 53264450905, sucesso, commit 4243753b, artefato 18452610246. É anterior à curadoria dos capítulos 41–43 e à correção final do capítulo 35.
- O acesso direto a https://gabihenri.github.io/teoria-dos-nos/livro-volume-I/ foi tentado novamente, mas retornou “URL is not accessible via this tool”. A publicação do artefato Pages não equivale à confirmação direta do conteúdo servido ao público.
- A atualização do inventário e da página pública nesta rodada deve disparar novos workflows. O próximo build LaTeX é necessário para validar os capítulos 41–43 e a correção final do capítulo 35.

Wh(C15) permanece em aberto; nenhum resultado algébrico auxiliar é tratado como identificação topológica da colagem original.


### Build 288 — validação integrada das entradas 41–43 e correção do capítulo 35

- Build 288: run 53264703586, sucesso, commit ac25b6ef8de1ec710ca2e605a442e1d3dfcf62aa, artefato 18451882838.
- PDF de 217 páginas. Este build inclui as 21 macros dos capítulos 41–43 e a remoção das duas sequências literais duplicadas no capítulo 35.
- Extração de texto do PDF: não foram encontradas as strings literais indexgroup ring!residual compatibility ou indexMilnor square!limits of patching. O texto do capítulo 35 está corrigido quanto a esses dois resíduos.
- As entradas 41–43 aparecem no índice: arithmetic orbit/sign orbit (p. 181), critérios de homotopia e equivalência simples para lens spaces (p. 180), protocolo de acessibilidade PDF (p. 186), agenda de pesquisa (p. 191), identificação integral (p. 190) e síntese do Volume I (p. 189). O índice consolidado ocupa as páginas físicas 215–217 (páginas impressas 197–199).
- Inspeção visual das três páginas finais: duas colunas consistentes nas páginas 215–216; a página 217 termina com as entradas Whitehead torsion e Whitehead group. Recuos e hierarquia legíveis; sem cortes, colisões ou sobreposições. A página 217 tem espaço em branco, mas composição aceitável.
- Overfulls: persistem os mesmos quatro avisos — 0,31857 pt (cap. 21, linha 14); 0,10214 pt (cap. 30, linhas 179–182); 3,70724 pt (cap. 33, linhas 6–12); 1,30823 pt (cap. 41, linhas 48–59). Nenhum novo overfull foi observado.
- BibTeX: 19 entradas processadas, zero warnings; log mestre sem referências/citações indefinidas. Permanecem avisos hyperref sobre tokens não permitidos em strings PDF, que não são erros de referência, mas merecem uma frente de limpeza posterior.
- Tagged: no; PDF/UA e marcação semântica continuam pendentes.

### Publicação Pages 5207

- Pages 5207: run 53264784472, sucesso, commit fd9a124ca2731a45d31dac8f409a87771431d52c, artefato github-pages 18452058296.
- O artefato Pages foi extraído e o HTML gerado para livro-volume-I/index.html foi inspecionado. Ele contém a mensagem editorial de 250 macros e o link para o inventário. Contudo, foi encontrada uma frase histórica contraditória no próprio texto publicado dizendo que os capítulos 41–43 ainda estavam pendentes; a fonte foi corrigida depois do artefato 5207 e exige uma nova publicação.
- A tentativa de acesso direto ao site público continua retornando “URL is not accessible via this tool”. O artefato HTML confirma o conteúdo produzido pelo workflow, não substitui a verificação HTTP direta do endereço público.
- O próximo Pages deve publicar a correção dessa frase histórica e atualizar os resultados do build 288. O build 289, em execução na última consulta, usa a mesma versão dos capítulos do build 288 e inclui a atualização do README; sua conclusão deve ser registrada separadamente.


### Build 289 — reprodução da validação após atualização editorial

- Build 289: run 53264774437, sucesso, commit a9b7361b4f165a04e91d837fdca74642649e7a78, artefato 18452625609.
- PDF de 217 páginas, Tagged: no. O texto extraído não contém as duas strings literais removidas no capítulo 35.
- Confirma novamente as entradas dos capítulos 41–43 no índice. O PDF 289 mantém o mesmo número de páginas e os mesmos quatro overfulls do build 288; a inspeção visual detalhada das páginas 215–217 do build 288 permanece representativa da composição, embora os arquivos PDF dos dois builds não sejam byte a byte idênticos.
- BibTeX sem warnings; log mestre sem referências/citações indefinidas. Permanecem avisos hyperref relativos a tokens em strings PDF e avisos de substituição de tamanho de fonte; acessibilidade estrutural não certificada.
- Pages 5208 (run 53264994514, commit 8fd23692) ainda estava em execução; Pages 5209 (run 53265006025, commit 06331fa4), que contém a correção da frase histórica na página-fonte, estava pendente. A verificação direta do site público continuou inacessível.


### Continuidade editorial: bookmarks PDF, overfulls e Pages 5211 (02/01/2027)

- Pages 5211: run 53265065524, sucesso, commit 1104d194f26e2c001f5e2aa7a818d22f968dae28, artefato 18453050175. O HTML extraído de artifact.tar foi conferido: a página contém o total de 250 macros e o status correto da curadoria 1–43; não contém mais a frase de que os capítulos 41–43 estariam pendentes. A síntese de build ainda estava desatualizada quanto ao estado de Pages e ao build 289, mas foi atualizada na fonte depois.
- Acesso direto ao endereço público foi tentado novamente e continua indisponível via ferramenta. A inspeção do artefato Pages não é confirmação HTTP do conteúdo servido.
- O log do build 289 foi reexaminado. Os avisos hyperref são gerados principalmente por matemática em títulos de capítulos/seções. Foram adicionados textos alternativos com texorpdfstring nos títulos dos capítulos 28, 29, 32 e 35; na seção de K-theory do capítulo 28; no exemplo do capítulo 35; na seção do capítulo 40; e no exemplo do capítulo 41.
- Também foram ajustados pontos de composição: a referência longa do capítulo 30 passou a usar path; a referência longa do capítulo 33 passou a usar path; a equação do critério de homotopia no capítulo 21 foi dividida em alinhamento; a tabela do capítulo 41 teve a largura total reduzida. Essas alterações preservam o conteúdo matemático e as referências.
- Commits de edição correspondentes: 1c63d746, c3186c08, 0387cbde, f733f5e1, bf260cd3, 916bf18e, bddd6d2b, 3451a9b1 e 8da4c702.
- Builds 293–298 foram disparados durante a sequência de commits; builds 297 e 298 estavam em execução na última consulta. O build 298 corresponde ao commit 8da4c702 e é o primeiro a incluir o conjunto completo dessas correções; seus avisos devem ser comparados antes de declarar qualquer redução.
- Os quatro overfulls conhecidos ainda não podem ser declarados resolvidos até a compilação do commit final. A prioridade da próxima auditoria é comparar o log do build 298, não fazer alterações adicionais especulativas.


### Build 298 — auditoria de composição e correção de regressões (02/01/2027)

- Build 298: run 53265229441, sucesso, commit 8da4c702475fbf56dc327de1181eb50118240070, artefato 18451708081. PDF 217 páginas, Tagged: no.
- O texto extraído confirma as entradas dos capítulos 41–43 e não contém as duas strings literais removidas do capítulo 35.
- BibTeX sem warnings (warning$=0); log mestre sem referências/citações indefinidas.
- Overfulls encontrados: 298,28241 pt no capítulo 30, linhas 179–182; 187,4894 pt no capítulo 33, linhas 6–12; 3,70724 pt no capítulo 34, linhas 6–12. Os dois primeiros foram introduzidos pela conversão de referências técnicas longas para \\path, que não quebrou os nomes de arquivo; a tentativa foi revertida para segmentos \\texttt com \\allowbreak. O caminho do capítulo 34 recebeu pontos de quebra mais finos. Builds 300 e 301 foram disparados para validar as correções.
- O build 298 apresenta 15 avisos hyperref e cinco avisos de fonte (incluindo indisponibilidade de tamanhos rsfs e substituições). As alterações de texorpdfstring não eliminaram todos os avisos: há ocorrências em títulos de capítulos/seções que ainda exigem identificação por linha. Não se declara redução global sem comparação com o log 289.
- Inspeção visual das páginas físicas 215–217 (impressas 197–199): as duas primeiras mantêm duas colunas legíveis e hierarquia consistente; a última contém as entradas finais de Whitehead, sem cortes ou sobreposição. A página 217 tem espaço em branco, mas está editorialmente aceitável.

### Pages 5222 e validação pendente

- Pages 5222: run 53265329150, sucesso, commit b153b80ef27e116bc795533c603fbadba63c4e57, artefato 18452701049. Esse artefato antecede as últimas correções dos caminhos longos e não deve ser tratado como publicação do estado atual.
- Pages 5225, commit 84754e0e, estava pendente na última consulta; inclui a reversão dos caminhos longos e a quebra adicional do caminho do capítulo 34.
- Build 301, run 53265551801, estava em execução no commit 84754e0e. A auditoria de overfulls e bookmarks deve aguardar esse resultado.
- O acesso HTTP direto ao site público continua não verificável pela ferramenta.

### Atualização de execução — 02/01/2027, consulta posterior

- AH.7.411–413, run 7287 (53265551863), commit 84754e0eacfa3e242d666bfa4807704f63c7e954: **sucesso**. As verificações de mapas de arestas, holonomia dos ciclos fundamentais, geradores mínimos de Nielsen e testes pytest concluíram sem falha.
- AH.7.411–413, run 7289 (53265619943), commit 6c1636c54e3bba75039dba05de2a5f7fb0399d33: ainda em execução na etapa de testes pytest. Não homologar etapa adicional com base apenas nesse estado.
- Builds LaTeX 299, 300 e 301 ainda apareciam em execução, todos no passo de compilação principal, sem artefato disponível. Não há log pós-correção para confirmar a redução dos overfulls.
- Pages 5225 havia concluído a construção do artefato e estava na etapa de publicação; Pages 5227, disparado pelo commit 6c1636c5, estava pendente. A publicação do commit mais recente não foi confirmada.
- A consulta confirma progresso da verificação AH, mas não muda o estatuto científico da colagem C15 nem homologa resultados topológicos que continuam explicitamente abertos.
### Build 304 — validação editorial e tipográfica (02/01/2027)

- Build 304: run `53266069306`, sucesso, commit `b50507567e3ba3f40d3fea8feb2d1919fb3d9dc5`, artefato `18452063287`.
- PDF: 217 páginas; `Tagged: no`; 19 entradas BibTeX; zero warnings BibTeX; nenhuma referência/citação indefinida.
- Overfulls: somente 0,10214 pt no capítulo 30 (linhas 179–182). Capítulos 33 e 34 sem overfull. O overfull de 3,70724 pt do capítulo 34, observado no build 301, foi eliminado pela quebra forçada antes do caminho técnico. Inspeção da página física 161 confirma que o caminho se distribui por duas linhas.
- Hyperref warnings: 15, contra 36 no build 289; font warnings: 5, sem redução.
- Inspeção visual dedicada: capítulo 5, páginas físicas 39–44, reinspecionado após as duas legendas PT/EN e alt text; ambas as tabelas estão completas e legíveis, sem cortes ou colisões observados. Índice, páginas físicas 215–217, reinspecionado e legível. A prova não é PDF/UA.
- A proposta e checklist foram reconciliados com 43 fontes LaTeX numeradas e 250 macros de índice. A auditoria dedicada das amostras inglesas está registrada em `diario_de_pesquisa/auditoria-submissao-e-amostras-volume-I-2027-01-02.md` e publicada na documentação do livro.
- O gate editorial continua **NÃO SUBMETER** até revisão matemática independente, revisão bibliográfica, copy-editing, direitos, decisões do autor e PDF/UA. `Wh(C15)` e a identificação topológica da colagem geométrica original continuam em aberto.