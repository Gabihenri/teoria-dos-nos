# Etapa 442 — certificado explícito de van Kampen para a redundância de R1 — 15/12/2026

## Objetivo
Transformar a identidade de redundância já registrada na Etapa 329 em uma decomposição explícita como produto de conjugados de relatores, verificável de forma independente. Esta etapa estabelece o formato de certificado que será necessário para investigar as diferenças periféricas das Etapas 439–440.

## Identidade
Com os relatores da apresentação de Wirtinger e as palavras (U,V) do certificado da Etapa 329, temos
[
P=(m_2^{-1}R_2m_2)(VR_3V^{-1}),qquad R_1=UP^{-1}U^{-1}.
]
Expandindo o inverso do produto:
[
R_1=(UV)R_3^{-1}(UV)^{-1}
       (Um_2^{-1})R_2^{-1}(Um_2^{-1})^{-1}.
]
Portanto, (R_1) é produto de exatamente dois conjugados de relatores inversos.

## Certificação
O script reconstrói (P), verifica a identidade compacta e expande os dois conjugados. Em seguida reduz livremente a palavra produto e compara termo a termo com (R_1). O certificado lista cada célula, relator, orientação e conjugador (whisker).

## Interpretação e limites
Isto é um certificado explícito de clausura normal (equivalentemente, um certificado de palavra para um diagrama de van Kampen) e dá uma cota superior de área de duas células para a palavra (R_1). Não é ainda uma prova para as diferenças entre os meridianos/longitudes das fronteiras e os elementos preferenciais. A identidade de redundância já constava da Etapa 329; a contribuição aqui é a expansão verificável em duas células e o formato reutilizável do certificado.

Não inferir que a busca periférica está resolvida. O próximo passo deve tentar obter fatorizações semelhantes para palavras de diferença concretas, ou documentar que a busca limitada não encontrou certificado.

**Status:** verificado — GitHub Actions run [49533021465](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49533021465), job `verify-stage442`, success.

O verificador confirmou a reconstrução de P, a identidade compacta e a expansão em dois conjugados; a palavra produto reduz livremente exatamente a R1. O certificado inclui os dois reladores-célula e seus conjugadores.
