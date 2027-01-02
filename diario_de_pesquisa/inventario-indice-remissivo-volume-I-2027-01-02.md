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