# Etapa 448 — normalização simultânea do par periférico da fronteira 1 — 15/12/2026

## Objetivo
Eliminar a ambiguidade de cisalhamento da elevação meridiana da fronteira 1, usando a longitude baseada já identificada na Etapa 445. A meta não é apenas comparar meridianos e longitudes separadamente, mas provar uma conjugação simultânea do par.

## Dados de entrada
Sob a marcação global única da Etapa 445, a fronteira 1 corresponde homologicamente ao componente de Wirtinger 2. Escreva
[
\lambda_2=m_1^{-1}m_3m_1m_3^{-1}.
]
As palavras baseadas verificadas na Etapa 445 satisfazem:
[
\mu_b=m_2\lambda_2,
\qquad
\lambda_b=q\lambda_2^{-1}q^{-1},
]
onde
[
q=m_3m_1^{-1}m_3^{-1}m_1m_2^{-1}=\mu_b^{-1}.
]
As duas igualdades são verificadas no grupo livre.

## Correção do cisalhamento
Como a longitude baseada representa a inversa da longitude preferencial, definimos a elevação normalizada
[
\mu_{\mathrm{norm}}=\mu_b\lambda_b.
]
Usando (q=\mu_b^{-1}), obtemos como igualdade livre
[
\mu_{\mathrm{norm}}=\lambda_2^{-1}\mu_b
=\lambda_2^{-1}m_2\lambda_2.
]

A relação definidora da apresentação de Wirtinger é
[
R_2=\lambda_2^{-1}m_2\lambda_2m_2^{-1}.
]
Logo
[
\mu_{\mathrm{norm}}=R_2m_2=m_2
]
no grupo apresentado. Além disso,
[
qm_2q^{-1}m_2^{-1}=R_2.
]
Portanto, o mesmo conjugador (q) satisfaz
[
\mu_{\mathrm{norm}}=qm_2q^{-1},
\qquad
\lambda_b=q\lambda_2^{-1}q^{-1}.
]
Isso é uma conjugação simultânea do par periférico, não duas buscas independentes.

## Resultado
A elevação meridiana da fronteira 1 continha exatamente o cisalhamento (+\lambda_2). Multiplicar pela longitude baseada remove esse termo e recupera o meridiano padrão (m_2), com um certificado de clausura normal que usa apenas uma célula correspondente a (R_2).

## Verificação e resultados
- CI aprovada: [run 49535798532](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49535798532), job `verify-stage448` (ID `152511632748`).
- O mesmo conjugador (q=\lambda_2^{-1}m_2^{-1}=\mu_b^{-1}) alinha simultaneamente o meridiano normalizado e a longitude:
  [
  \mu_{\mathrm{norm}}=q m_2 q^{-1},\qquad
  \lambda_b=q\lambda_2^{-1}q^{-1}.
  ]
- A relação (R_2=\lambda_2^{-1}m_2\lambda_2m_2^{-1}) fornece o certificado de uma célula:
  [
  \mu_{\mathrm{norm}}=R_2m_2,\qquad
  qm_2q^{-1}m_2^{-1}=R_2.
  ]
- O comutador baseado não é reduzido livremente a vazio; o script verifica a identidade exata
  [
  [\mu_b,\lambda_b]
  =(\lambda_2^{-1}m_2^{-1})R_2^{-1}
  (\lambda_2^{-1}m_2^{-1})^{-1}.
  ]
  Portanto ele é trivial no grupo apresentado por um certificado explícito de uma célula, sem usar o redutor de Dehn.

## Limites
- A normalização simultânea foi concluída apenas para a fronteira 1.
- A identificação é algébrica na apresentação de Wirtinger; não constrói homeomorfismo ambiente nem isotopia com o diagrama.
- As fronteiras 2 e 3 ainda exigem normalizações e certificados simultâneos equivalentes.

**Status:** verificado.
