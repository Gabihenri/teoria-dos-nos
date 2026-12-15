# Etapa 583-Y — busca da terceira imagem de relator até seis células

**Data:** 15/12/2026  
**Branch:** `main`  
**CI:** [execução 49661440321](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49661440321), concluída com sucesso.  
**Artefato:** `borromean-stage583y-third-relator-six-cell-audit`, ID 16937341642.

## Objetivo

A Etapa 583-X mostrou que 45 dos 594 automorfismos sobreviventes de (F_3) têm exatamente duas imagens de relatores preenchíveis no orçamento de quatro células. Nesta etapa, a busca foi concentrada na única imagem ainda ausente para cada um desses 45 mapas.

## Método

A entrada foi reconstruída a partir dos artefatos das Etapas 582, 583-A, 583-D e 583-F. O verificador recalculou as três imagens de (R_1,R_2,R_3) e confirmou quais candidatos:
- sobrevivem aos testes em (S_5);
- são automorfismos de (F_3);
- têm exatamente duas imagens de relatores na classe de produtos de até quatro células.

Foram identificados exatamente 45 candidatos, 15 por padrão de sinais. Para cada um, a terceira imagem foi testada por igualdade exata de palavras nos conjuntos:
- (D_2D_3), produtos de até cinco células;
- (D_3D_3), produtos de até seis células.

A enumeração mantém 222 células orientadas, conjugadores de célula com comprimento reduzido máximo 2, (|D_2|=49.279) e (|D_3|=10.889.335).

## Resultados

| Padrão de sinais | Candidatos | Terceira imagem preenchível até 5 células | Até 6 células |
|---|---:|---:|---:|
| ((+1,-1,-1)) | 15 | 0 | 0 |
| ((-1,+1,-1)) | 15 | 0 | 0 |
| ((-1,-1,+1)) | 15 | 0 | 0 |
| **Total** | **45** | **0** | **0** |

Nenhuma terceira imagem foi encontrada nos orçamentos de cinco ou seis células. Consequentemente, nenhum dos 45 mapas tem as três imagens de relatores preenchíveis dentro desse orçamento específico.

## Interpretação

O resultado é negativo, mas informativo: a compatibilidade de duas imagens de relatores em até quatro células não se estende automaticamente à terceira imagem, mesmo após ampliar o orçamento para seis células.

A etapa não elimina esses 45 mapas do problema geral. O teste usa conjugadores de célula de comprimento no máximo 2 e no máximo seis células. Um preenchimento no fecho normal completo pode exigir conjugadores maiores ou mais células.

## Limitações e reprodutibilidade

- Não foi decidida a pertença ao fecho normal completo.
- Os 549 automorfismos com apenas uma imagem preenchível em quatro células não foram examinados nesta etapa.
- Os 18 endomorfismos não-sobrejetivos permanecem separados da família de automorfismos.
- O certificado registra resultados de pertinência à busca finita, mas não serializa as palavras fatoradas que testemunhariam cada preenchimento positivo anterior.
- Não há prova de descida ao grupo de Borromeu nem realização por homeomorfismo do complemento.

Arquivos:
- Verificador C++: `scripts/borromean_stage583y_third_relator.cpp`.
- Preparação e reconciliação: `scripts/borromean_stage583y_prepare_finalize.py`.
- Workflow: `.github/workflows/borromean-stage583y-third-relator.yml`.
- Certificado JSON: artefato CI `16937341642`.

## Próximo passo

A próxima investigação deve deixar de ampliar indiscriminadamente o número de células e tentar obter testemunhos explícitos para as duas imagens já preenchidas, além de buscar limites estruturais para a terceira imagem. Uma alternativa é elevar o raio dos conjugadores de célula de 2 para 3 em uma amostra controlada, começando pelos 15 candidatos de cada padrão e medindo o crescimento combinatório antes de uma execução integral.
