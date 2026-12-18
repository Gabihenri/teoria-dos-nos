# AH.7.668 — substituição combinatória validada de patches de crossings

**Data:** 18/12/2026  
**Branch:** \`main\`

## 1. Objetivo

Passar da auditoria de dois diagramas locais para uma operação explícita de substituição de um subgrafo de crossings dentro de um tangle orientado maior, preservando os dados exteriores.

## 2. Implementação

Criados:
- \`scripts/replace_crossing_patch.py\`
- \`scripts/tests/test_replace_crossing_patch.py\`

Estruturas:
- \`CrossingPatchReplacement\`: crossings selecionados, crossings substitutos, arcos internos substitutos e mapa ordenado de attachments;
- \`PatchReplacementResult\`: tangle resultante ou erros, com indicadores de preservação exterior/fronteira.

Função pública:
\`\`\`python
replace_crossing_patch(tangle, replacement)
\`\`\`

## 3. Operação definida

1. Valida o tangle de entrada.
2. Identifica os crossings selecionados.
3. Classifica os arcos em internos ao patch, incidentes à interface e totalmente exteriores.
4. Constrói a palavra de interface pela ordem dos crossings selecionados no tangle e pela rotação cíclica local de cada crossing.
5. Exige que as chaves do mapa de attachments coincidam exatamente com essa palavra, sem repetições; os destinos devem ser distintos.
6. Substitui somente a extremidade interna de cada arco de interface, preservando ID do arco, endpoint exterior e posição source/target.
7. Remove crossings e arcos internos antigos, insere os novos crossings e arcos internos.
8. Valida o tangle global resultante.

A substituição é atômica: em caso de erro, nenhum tangle parcial é devolvido.

## 4. Testes

Sete testes verificam:
- substituição válida e preservação de todos os arcos exteriores;
- rejeição de palavra de interface fora de ordem;
- rejeição de mapa não injetivo;
- rejeição de incidência incompleta;
- crossing selecionado inexistente;
- colisão de IDs;
- rejeição de crossing substituto que torna o mapa global inválido.

A suíte foi incorporada ao workflow \`verify-oriented-tangle-transcription.yml\`.

## 5. Limites matemáticos

**O que o verificador estabelece:** validade combinatória do tangle resultante, preservação dos endpoints exteriores e suas orientações, ordem declarada dos attachments, unicidade de identificadores e consistência de incidência global.

**O que ainda não estabelece:** que a interface combinatória usada corresponda à fronteira geométrica de um disco; que o subgrafo selecionado seja um patch planar; que a substituição seja um movimento R1/R2/R3; ou que exista isotopia ambiente relativa ao exterior.

A ordem da interface é uma convenção finita derivada da ordem de entrada dos crossings selecionados e das suas rotações. Para patches com vários crossings, ainda precisamos provar que essa palavra coincide com a ordem geométrica de fronteira do patch. O código não deve ser usado como certificado de Reidemeister sem essa camada adicional.

A etapa é uma operação combinatória segura, não uma prova geométrica de G2.
