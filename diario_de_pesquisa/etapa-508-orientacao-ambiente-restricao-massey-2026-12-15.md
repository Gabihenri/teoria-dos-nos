# Etapa 508 — orientação ambiente da restrição de Massey — 15/12/2026

## Objetivo
Resolver a ambiguidade de sinais da Etapa 507 transportando a orientação do núcleo tridimensional compacto para os três toros de fronteira.

## Dados prévios reutilizados
- Etapa 507: representante integral M = u1 cup P23 + P12 cup u3, com avaliações internas (0,1,1) na ordem de fronteira (m2,m1,m3).
- Etapa 435: ciclos fundamentais coerentemente orientados em cada toro, com a primeira face lexicográfica positiva.
- Etapa 437: orientação coerente dos oito tetraedros e transporte da orientação ambiente aos toros pela convenção normal exterior primeiro.

## Verificação nova
O script compara os ciclos das Etapas 507 e 435 coeficiente por coeficiente, e não apenas até sinal. Em seguida, aplica as razões de orientação da Etapa 437:
- fronteira 1, associada a m2: razão -1;
- fronteira 2, associada a m1: razão +1;
- fronteira 3, associada a m3: razão -1.

A avaliação ambiente na ordem (m2,m1,m3) é (0,1,-1). Reordenando para a base de meridianos de Wirtinger (m1,m2,m3), obtemos:

    (1,0,-1)

## Convenções e interpretação
A orientação global do núcleo é fixada atribuindo sinal +1 ao tetraedro 0 e propagando a orientação pelas identificações de faces. A orientação de cada fronteira é a induzida pela convenção normal exterior primeiro. A cochain de Massey mantém a convenção da Etapa 507. Inverter a orientação global do núcleo troca simultaneamente o sinal de todas as avaliações.

## Limites
A identificação dos sinais está resolvida no modelo semissimplicial orientado e na base meridiana de Wirtinger. Isso não constrói uma isotopia ambiente entre a triangulação e um diagrama desenhado separadamente, nem reivindica novidade topológica. É uma realização exata, finita e reproduzível do padrão clássico de Massey dos Borromeanos.

## Arquivos
- scripts/borromean_stage508_oriented_massey_boundary_restriction.py
- certificados/borromean_stage508_oriented_massey_boundary_restriction.json
- .github/workflows/borromean-stage508.yml

Status inicial: aguardando CI.
