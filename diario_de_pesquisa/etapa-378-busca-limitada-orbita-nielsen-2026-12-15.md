# Etapa 378 — Busca limitada na órbita de Nielsen — 15/12/2026

## Objetivo

Investigar se a apresentação candidata dos relatores de fecho da trança pode ser levada à apresentação de Wirtinger por uma mudança curta de base em F_3, sob a identificação direta dos três geradores.

## Método

Foi implementada uma busca em largura na órbita da base livre (x1,x2,x3), usando movimentos elementares de Nielsen:
- inverter um elemento da base;
- permutar dois elementos;
- multiplicar à esquerda ou à direita um elemento por outro elemento ou seu inverso.

A busca testa profundidade máxima 2. Para cada automorfismo enumerado, aplica-se a substituição aos três relatores candidatos e verifica-se se há uma bijeção entre os três relatores transformados e os três relatores de Wirtinger, permitindo conjugação cíclica livre e inversão de cada relator.

## Alcance lógico

Um encontro positivo forneceria uma correspondência direta entre os sistemas de relatores, após automorfismo de F_3 e conjugação/inversão individual. A ausência de encontro na profundidade 2 não prova que as apresentações não sejam Nielsen-equivalentes: a equivalência pode exigir sequências mais longas, operações de Andrews–Curtis sobre os relatores ou uma mudança de marcação diferente.

A busca não decide igualdade dos fechos normais e não compara a periferia nem a ação C3.

## Verificação

O script `scripts/borromean_stage378_bounded_nielsen_orbit.py` é executado por workflow próprio. O certificado registra o número de bases distintas examinadas, profundidades, comprimentos e eventuais testemunhos. A CI é a verificação reprodutível desta etapa.

## Próximo passo

Se não houver correspondência, ampliar o estudo para operações de Andrews–Curtis sobre a tripla de relatores, preservando palavras-testemunho e evitando interpretar busca finita negativa como prova de não equivalência.

## Resultado da execução

A CI 49507009330 terminou com sucesso. A busca examinou 645 bases distintas de F3: 1 na profundidade zero, 30 na profundidade um e 614 na profundidade dois.

Não foi encontrada correspondência simultânea dos três relatores candidatos com os três relatores de Wirtinger por conjugação cíclica, inversão e permutação após qualquer uma dessas mudanças de base.

Comprimentos antes da transformação: candidatos (16, 10, 26); Wirtinger (10, 10, 10).

Esse resultado negativo é estritamente limitado. Não prova ausência de equivalência de Nielsen em profundidade maior, não executa movimentos de Andrews–Curtis sobre a tripla de relatores e não demonstra desigualdade dos fechos normais.

Certificado: `certificados/borromean_stage378_bounded_nielsen_orbit.json`.
