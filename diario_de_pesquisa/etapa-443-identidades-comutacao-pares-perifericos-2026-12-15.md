# Etapa 443 — identidades de comutação dos pares periféricos de Wirtinger — 15/12/2026

## Objetivo
Extrair dos três relatores da apresentação de Wirtinger certificados explícitos de que cada longitude preferencial candidata comuta com o meridiano correspondente.

## Identidades
Defina
[
\lambda_1=m_3^{-1}m_2m_3m_2^{-1},\quad
\lambda_2=m_1^{-1}m_3m_1m_3^{-1},\quad
\lambda_3=m_2^{-1}m_1m_2m_1^{-1}.
]
Seja (A_i=\lambda_i^{-1}). A inspeção e reconstrução exata dos relatores dá
[
R_i=A_i m_i A_i^{-1}m_i^{-1}=[\lambda_i^{-1},m_i].
]
Logo, no grupo apresentado, (\lambda_i) comuta com (m_i).

Mais precisamente, o comutador ([\lambda_i,m_i]) tem certificado explícito:
[
[\lambda_i,m_i]=A_i^{-1}R_i^{-1}A_i.
]
Assim, cada comutador é um conjugado de um relator inverso, não apenas uma igualdade inferida por abelianização.

## Verificação
O script reconstrói termo a termo os três relatores, calcula os três comutadores e verifica as identidades de conjugação no grupo livre. O certificado guarda os conjugadores (A_i^{-1}), as palavras e os relatores utilizados.

## Interpretação e limites
Temos três pares algébricos ((m_i,\lambda_i)) comutantes na apresentação de Wirtinger. Isso é necessário e compatível com pares meridiano/longitude periféricos, mas não suficiente para identificá-los como os subgrupos periféricos geométricos dos três toros da triangulação.

A etapa não compara ainda os seis laços baseados da Etapa 439 com esses candidatos por conjugação no grupo quociente. Também não prova a normalização geométrica de linking zero para os três componentes, nem constrói homeomorfismo ambiente.

**Status:** verificado — GitHub Actions run [49533339319](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49533339319), job `verify-stage443`, success.

A execução confirmou os três relatores termo a termo e verificou que cada comutador `[lambda_i,m_i]` é o conjugado `lambda_i^-1 R_i^-1 lambda_i`. Os três certificados são positivos e explícitos.
