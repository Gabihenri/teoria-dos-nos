# Etapa 573 — auditoria das somas de expoentes das palavras periféricas baseadas — 15/12/2026

## Objetivo

Verificar diretamente as palavras baseadas dos três pares periféricos certificados nas Etapas 448–450, comparando suas classes de abelianização com a marcação global sintetizada na Etapa 451 e com as três ações cíclicas assinadas da Etapa 412.

## Convenções e entradas

A base de abelianização é (m1,m2,m3), com vetores-coluna. As matrizes da Etapa 412 usam colunas como imagens dos geradores.

A marcação global da Etapa 451 identifica:
- fronteira 1 com a linha meridiana m2;
- fronteira 2 com a linha meridiana m1;
- fronteira 3 com a linha meridiana m3.

Foram lidas as palavras baseadas efetivas:
- fronteira 1: meridiano em `based_meridian_lift` e longitude em `based_longitude` da Etapa 448;
- fronteira 2: meridiano em `based_meridian` e longitude em `based_longitude` da Etapa 450;
- fronteira 3: meridiano em `based_meridian_lift` e longitude em `based_longitude` da Etapa 449.

## Verificações

Para cada palavra, calculamos o vetor de soma de expoentes em Z^3.

Resultado:
- fronteira 1: meridiano [0,1,0], longitude [0,0,0];
- fronteira 2: meridiano [1,0,0], longitude [0,0,0];
- fronteira 3: meridiano [0,0,1], longitude [0,0,0].

As três ações assinadas foram então aplicadas a cada vetor meridiano. As nove imagens resultantes são vetores unitários assinados, como exigido por uma permutação assinada dos meridianos. As nove imagens longitudinais permanecem nulas na abelianização.

Resumo certificado:
- 3 pares periféricos baseados auditados;
- 3 marcações assinadas;
- 9 ações de pares periféricos verificadas;
- todas as classes meridianas correspondem às linhas nomeadas;
- todas as classes longitudinais têm soma de expoentes zero;
- nenhuma afirmação de transporte não abeliano foi feita.

## Interpretação

A auditoria confirma, usando as palavras baseadas efetivas, a consistência entre as Etapas 448–451 e as matrizes da Etapa 412.

A nulidade homológica das longitudes é compatível com os números de enlace par a par nulos do enlace de Borromeu. Ela não torna as palavras longitudinais triviais no grupo: informação não abeliana pode permanecer mesmo quando a classe em H1 é zero.

A verificação não determina a orientação longitudinal, pois essa informação não é detectável pela abelianização ambiente. Também não testa igualdade, conjugação ou pertencimento ao fecho normal para as palavras não comutativas.

## Limitações

- O teste usa somente somas de expoentes.
- Não estabelece que qualquer ação assinada se estenda a um endomorfismo ou automorfismo do grupo.
- Não certifica transporte baseado simultâneo dos três pares em pi1.
- Os resultados negativos de buscas limitadas anteriores não são promovidos a teoremas de inexistência.

## Próxima etapa

Etapa 574: avançar para testes não abelianos de transporte periférico simultâneo, usando testemunhas explícitas de fecho normal e conjugação. A busca deverá ser incremental e reproduzível; uma falha dentro de um orçamento finito será registrada apenas como falha nesse orçamento.

## Homologação

- Verificador: `scripts/borromean_stage573_based_peripheral_exponent_audit.py`.
- Certificado: `certificados/borromean_stage573_based_peripheral_exponent_audit.json`.
- Workflow: `.github/workflows/borromean-stage573-based-peripheral-exponent-audit.yml`.
- CI inicial: execução 49633082088, etapas de recomputação e validação concluídas com sucesso.
