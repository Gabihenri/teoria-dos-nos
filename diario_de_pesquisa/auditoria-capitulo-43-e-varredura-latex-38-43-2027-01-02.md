# Capítulo 43 e varredura preventiva LaTeX 38–43

Data: 02/01/2027. Branch: main.

## Plano e integração do Capítulo 43
O plano editorial previa “Síntese e direções de pesquisa”. Criados:
- `docs/pesquisa/43-sintese-volume-I-direcoes-pesquisa.md`
- `latex/volume-I/chapters/ch43-volume-I-synthesis-directions.tex`

O capítulo foi incluído em `latex/volume-I/main.tex` após o Capítulo 42. Atualizados mapa editorial, índice do Volume I, índice mestre e navegação MkDocs. A atualização do teste de publicação Pages e do verificador editorial foi tentada, mas bloqueada pela ferramenta; esses dois itens permanecem pendentes.

## Varredura preventiva das fontes LaTeX
Leitura integral textual dos seis arquivos:
- ch38-reproducible-torsion-method.tex
- ch39-c15-algebraic-results-topological-gap.tex
- ch40-c21-whitehead-torsion-comparison-c15.tex
- ch41-arithmetic-orbits-topological-classification.tex
- ch42-limitations-open-problems-verification.tex
- ch43-volume-I-synthesis-directions.tex

Foi aplicada busca por identificadores com sublinhado, expoentes e comandos matemáticos fora de delimitadores inline. As únicas ocorrências sinalizadas nos capítulos 40 e 41 estão em linhas de matemática display (entre `\[` e `\]`), portanto são falsas positivas da heurística, não texto corrido fora do modo matemático. Os capítulos 38, 39, 42 e 43 não apresentaram ocorrências suspeitas na varredura heurística.

A revisão integral confirma que identificadores em prosa que precisam de escape estão em `\texttt{...}` ou em modo matemático. Não foi encontrada outra ocorrência de sublinhado matemático fora de modo matemático nos seis capítulos.

## Correções anteriores incluídas na revisão
O Capítulo 38 já contém as correções dos casos `Wh(C_{11})`, `C_7` e `C_{11}` na lista epistemológica. A falha observada no build `53256802221` (linha 46, C_7/C_11) foi corrigida no commit `d0eabfb`. A varredura não encontrou nova ocorrência semelhante em 38–43.

## Auditoria dos apelos visuais do Capítulo 43
Não foram introduzidos gráficos ou figuras. Há uma tabela comparativa de seis linhas e três colunas para resumir o estado epistemológico do Volume I. Critérios de inspeção no PDF:
- tabela dentro das margens e sem sobreposição;
- colunas legíveis e quebras de linha adequadas;
- fórmulas (\operatorname{Wh}(C_{15})), (SK_1) e (K_1) sem colisões;
- ressalvas C15/AH.854/AH.886 visíveis e sem sinalização gráfica que sugira resolução.

A inspeção visual real permanece pendente até existir PDF.

## Build e publicação
O build `53257084692` corresponde ao commit `d0eabfb`, anterior ao Capítulo 43, e estava em andamento na última consulta. Não é evidência de compilação de 38–43. O novo commit integrado dispara novas execuções; ainda não há PDF contendo 38–43 nem inspeção visual. A publicação Pages também precisa ser confirmada para a revisão final.

## Ressalvas
A torção da colagem geométrica original C15 permanece em aberto. AH.854 continua não homologada como auditoria completa. AH.886 permanece homologada somente em seu escopo restrito. Nenhuma conclusão global foi inferida a partir de verificadores parciais. O Volume I não está aprovado para submissão e PDF/UA continua sem certificação.
