# Etapa 504 — síntese cruzada dos invariantes do enlace Borromeano — 15/12/2026

## Objetivo
Confrontar os certificados anteriores de Alexander multivariável, Milnor e Jones para responder com precisão o que cada um distingue no enlace Borromeano e o que não se pode concluir.

## Entradas
- Etapa 367: auditoria das indeterminações de Milnor no enlace com eixo auxiliar.
- Etapa 455: cálculo exato do polinômio de Alexander multivariável via menores máximos da matriz de Fox abelianizada.
- Etapa 497: identificação bibliográfica do fecho Borromeano e cálculo de mu_123=+1 sob convenções registradas.
- Etapa 503: comparação de Jones entre Borromeu e unlink de três componentes.

## Síntese
Para o subenlace Borromeano:
- três componentes;
- números de ligação par a par nulos;
- |mu_123|=1, com sinal dependente das orientações e basing declarados;
- polinômio de Alexander multivariável (x-1)(y-1)(z-1), até unidade de Laurent na normalização da Etapa 455;
- polinômio de Jones conforme certificado da Etapa 503.

Para o unlink de três componentes:
- três componentes;
- números de ligação par a par nulos;
- polinômio de Jones diferente do Borromeu.

A comparação demonstra concretamente que os números de ligação par a par não distinguem esses dois exemplos. O invariante triplo de Milnor e o polinômio de Jones os distinguem sob as convenções usadas.

## Cuidado com o eixo auxiliar
A Etapa 367 mostrou que os triplos clássicos que envolvem o eixo têm indeterminação igual a um. Isso significa que o resíduo clássico correspondente é trivial módulo sua indeterminação; não autoriza afirmar que um coeficiente inteiro baseado seja zero. Nenhum inteiro de Magnus para o string link de quatro componentes com eixo foi calculado.

## Natureza e limites
Esta etapa é uma síntese e uma verificação de consistência entre certificados anteriores. Não recalcula os invariantes a partir de diagramas e não constitui prova de completude de qualquer invariante. O polinômio de Alexander é apresentado com a ressalva de unidade de Laurent; o sinal de mu_123 depende da convenção de orientação e meridianos registrada na Etapa 497.

## Reprodutibilidade
- Verificador: scripts/borromean_stage504_cross_invariant_synthesis.py
- Certificado: certificados/borromean_stage504_cross_invariant_synthesis.json
- Workflow: .github/workflows/borromean-stage504.yml

Status inicial: aguardando CI.
