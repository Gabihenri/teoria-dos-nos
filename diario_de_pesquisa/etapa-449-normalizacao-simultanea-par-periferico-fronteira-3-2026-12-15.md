# Etapa 449 — normalização simultânea do par periférico da fronteira 3 — 15/12/2026

## Objetivo
Aplicar à terceira fronteira o procedimento da Etapa 448: identificar o cisalhamento da elevação meridiana homológica, removê-lo usando a longitude baseada e certificar uma conjugação simultânea do par periférico.

## Dados
A fronteira 3 corresponde homológica e algebricamente ao componente 3 de Wirtinger. Sob a marcação global única da Etapa 445, a longitude baseada satisfaz
[
\lambda_b=q\lambda_3^{-1}q^{-1},
]
com
[
q=m_2m_3^{-1}m_1m_2^{-1}m_1^{-1}m_2m_3^{-1}.
]
A elevação meridiana da Etapa 447 é
[
\mu_b=m_1m_2m_1^{-1}m_3m_2^{-1}.
]

## Remoção do cisalhamento
Definimos
[
\mu_{\mathrm{norm}}=\mu_b\lambda_b.
]
A verificação livre exata fornece
[
\mu_{\mathrm{norm}}=qm_3q^{-1}.
]
Simultaneamente,
[
\lambda_b=q\lambda_3^{-1}q^{-1}.
]
Logo o par inteiro, com a orientação longitudinal atual, é conjugado por um mesmo (q) ao par padrão ((m_3,\lambda_3^{-1})).

## Certificado de van Kampen
A relação definidora Stage329/443 é
[
R_3=\lambda_3^{-1}m_3\lambda_3m_3^{-1}.
]
O comutador baseado satisfaz a identidade exata
[
[\mu_b,\lambda_b]=qR_3^{-1}q^{-1}.
]
Portanto sua trivialidade no grupo apresentado tem certificado de clausura normal com uma única célula relatora.

## Verificação e resultados
- CI aprovada: [run 49536145701](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49536145701), job `verify-stage449` (ID `152512817310`).
- A longitude baseada é exatamente (q\lambda_3^{-1}q^{-1}).
- A correção (mu_{\mathrm{norm}}=\mu_b\lambda_b) produz exatamente (qm_3q^{-1}) como palavra livre reduzida.
- O comutador baseado é exatamente (qR_3^{-1}q^{-1}), com um único relator conjugado. Não foi usada busca de Dehn.
- Todas as seis verificações do certificado passaram.

## Limites
- A normalização simultânea da fronteira 2 continua pendente.
- A identificação é algébrica na apresentação de Wirtinger; não constrói homeomorfismo ambiente nem isotopia com o diagrama.
- A longitude obtida é a inversa da longitude preferencial sob a convenção de orientação atual.

**Status:** verificado.
