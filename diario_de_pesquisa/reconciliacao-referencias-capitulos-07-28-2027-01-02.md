# Reconciliação de referências cruzadas — segunda etapa — 02/01/2027

## Alvos de capítulos: objeto e rótulo real

Foi aberta a fonte LaTeX de cada capítulo indicado e confirmado o rótulo imediatamente associado ao objeto `\chapter`. Os seguintes alvos são válidos no estado atual:

| Alvo citado | Objeto real | Arquivo | Ação |
|---|---|---|---|
| `ch:trefoil-ribbon-seifert` | Capítulo 9 — superfície de Seifert do trevo, modelo ribbon-graph | `ch09-trefoil-ribbon-seifert-surface.tex` | Rótulo já correto |
| `ch:trefoil-braid-closure` | Capítulo 12 — fecho de trança e superfície de Seifert | `ch12-trefoil-braid-closure-seifert.tex` | Rótulo já correto |
| `ch:fox-calculus-trefoil` | Capítulo 14 — cálculo de Fox do trevo | `ch14-fox-calculus-trefoil.tex` | Rótulo já correto |
| `ch:trefoil-group-structure` | Capítulo 15 — estrutura algébrica do grupo do trevo | `ch15-trefoil-group-structure.tex` | Rótulo já correto |
| `ch:dehn-surgery-trefoil` | Capítulo 7 — cirurgias de Dehn no trevo | `ch07-dehn-surgery-trefoil.tex` | Rótulo já correto |
| `ch:trefoil-peripheral-structure` | Capítulo 16 — estrutura periférica do complemento | `ch16-trefoil-peripheral-structure.tex` | Rótulo já correto |
| `ch:exceptional-trefoil-fillings` | Capítulo 18 — preenchimentos excepcionais | `ch18-exceptional-trefoil-fillings.tex` | Rótulo já correto |
| `ch:lens-space-classification` | Capítulo 19 — classificação de espaços lente | `ch19-lens-space-classification.tex` | Rótulo já correto |
| `ch:simple-homotopy-whitehead` | Capítulo 21 — homotopia simples e torção de Whitehead | `ch21-simple-homotopy-whitehead-torsion.tex` | Rótulo já correto |
| `ch:whitehead-group-c7` | Capítulo 22 — grupo de Whitehead de C7 | `ch22-whitehead-group-c7.tex` | Rótulo já correto |
| `ch:real-cyclotomic-subfield-c7` | Capítulo 24 — subcorpo ciclotômico real | `ch24-real-cyclotomic-subfield-c7.tex` | Rótulo já correto |
| `ch:index-cyclotomic-units-c7` | Capítulo 26 — índice das unidades ciclotômicas reais | `ch26-cyclotomic-unit-index-c7.tex` | Rótulo já correto |
| `ch:milnor-square-c7` | Capítulo 28 — quadrado de Milnor ciclotômico | `ch28-milnor-square-c7.tex` | Rótulo já correto |
| `ch:bass-determinant-c7` | Capítulo 27 — determinantes das unidades de Bass | `ch27-bass-determinant-c7.tex` | Rótulo já correto |

Esses alvos não requerem rótulos novos. A correspondência entre chave e arquivo foi confirmada pela fonte do capítulo, não por semelhança do nome do arquivo.

## Estado dos sete alvos anteriores
Os alvos `fig:chapter-map`, `fig:generic-crossing`, `lem:type-I`, `lem:type-II`, `lem:type-III`, `tab:move-comparison` e `sec:ch05-conventions` também permanecem resolvidos: os objetos existem e têm rótulos corretos nos capítulos 4 e 5.

## Itens que ainda exigem rastreamento
A contagem de 39 referências do log é de ocorrências, não de 39 nomes distintos. Os 21 nomes distintos incluem os alvos acima, mas ainda é necessário:
1. extrair do log completo do build bem-sucedido a lista exata de ocorrências e seus arquivos de origem;
2. comparar todas as chaves restantes com o conjunto global de `\label` em capítulos 1–43;
3. separar rótulos ausentes de ocorrências duplicadas, labels condicionais e referências de execução antiga;
4. corrigir somente referências com destino real inequívoco; registrar lacunas editoriais para objetos ausentes.

Não foram feitos commits de código nesta etapa porque os rótulos verificados já estão corretos. Nenhuma figura, lema, tabela ou capítulo fictício foi criado.

## Execuções
Pages `53259232199` e verificação AH `53259232161` concluíram com sucesso no commit `d9c8136`. Não houve novo build LaTeX nessa dupla; o último PDF comprovado continua sendo o artefato `18449409753` do build `53258676226`.

## Ressalvas
A torção da colagem geométrica original C15 permanece em aberto. AH.854 não está homologada como auditoria completa. AH.886 permanece homologada apenas no escopo restrito registrado. PDF/UA não certificado.
