# Etapa editorial 040 — correção do layout da tabela do Capítulo 5

**Data:** 02/01/2027

A inspeção visual do artefato da execução LaTeX 53236566753 revelou falha concreta: a tabela compilava, mas as duas colunas de invariantes ficavam estreitas e as fórmulas de Alexander/Jones se misturavam visualmente. A tabela foi reorganizada em quatro colunas, com uma coluna ampla para os invariantes e rótulos explícitos Alexander/Jones em linhas separadas.

O teste anterior comprovou apenas compilabilidade, não qualidade visual. A nova versão exige nova CI e nova inspeção de PDF antes de qualquer aprovação. A tabela continua fora do main.tex.
