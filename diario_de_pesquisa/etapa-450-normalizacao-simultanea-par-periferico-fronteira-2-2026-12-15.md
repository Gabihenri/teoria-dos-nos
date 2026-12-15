# Etapa 450 — normalização simultânea do par periférico da fronteira 2 — 15/12/2026

## Objetivo
Concluir a identificação algébrica do par periférico da segunda fronteira, correspondente ao componente 1 na apresentação de Wirtinger, usando a marcação global única das Etapas 445–449.

## Palavras baseadas
A Etapa 445 fornece exatamente
[
\mu_b=m_1.
]
A longitude baseada é a palavra de comprimento 14 registrada no certificado. A longitude preferencial do componente 1 é
[
\lambda_1=m_3^{-1}m_2m_3m_2^{-1}.
]

## Identidade exata da diferença
Defina
[
q=m_2m_3^{-1}m_2^{-1}m_3m_2m_1^{-1}m_3^{-1}.
]
A verificação em palavras livres reduzidas estabelece
[
\boxed{\lambda_b\lambda_1=qR_3^{-1}q^{-1}.}
]
Como (R_3=1) no grupo apresentado,
[
\boxed{\lambda_b=qR_3^{-1}q^{-1}\lambda_1^{-1}
=\lambda_1^{-1}.}
]
Portanto o par baseado já coincide, no grupo apresentado, com
[
(\mu_b,\lambda_b)=(m_1,\lambda_1^{-1}).
]
Não é necessário corrigir cisalhamento meridiano: a elevação meridiana é exatamente (m_1).

## Comutatividade e certificado de van Kampen
A relação definidora é
[
R_1=\lambda_1^{-1}m_1\lambda_1m_1^{-1}.
]
O script verifica a identidade exata
[
[m_1,\lambda_b]
=(m_1q)R_3^{-1}(m_1q)^{-1}
R_1^{-1}
qR_3q^{-1}.
]
Assim, o comutador baseado tem um certificado explícito de clausura normal com três células: duas ocorrências de (R_3^{\pm1}) e uma de (R_1^{-1}).

## Verificação e resultados
- CI aprovada: [run 49536661688](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49536661688), job `verify-stage450` (ID `152514646560`).
- A diferença `longitude_based * lambda_1` é exatamente (qR_3^{-1}q^{-1}) como palavra livre reduzida.
- Logo, no grupo apresentado, `longitude_based = lambda_1^{-1}`; o meridiano baseado já é exatamente (m_1).
- O comutador baseado tem testemunha explícita de três células: duas ocorrências de (R_3^{\pm1}) e uma de (R_1^{-1}).
- Todas as sete verificações do certificado passaram; não foi usado redutor de Dehn.

## Limites
- A identificação é algébrica sob a marcação global fixa; não constrói homeomorfismo ambiente nem isotopia com o diagrama.
- A longitude aparece com sinal inverso à longitude preferencial de Wirtinger, conforme a convenção de orientação atual.
- Não é construída nova trajetória geométrica entre os pontos-base diagramático e semissimplicial.

**Status:** verificado.
