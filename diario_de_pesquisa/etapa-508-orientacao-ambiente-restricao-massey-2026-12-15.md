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

## Resultado e homologação
A primeira execução (`49603983664`) revelou uma falha no verificador: o certificado-resumo da Etapa 507 guarda o hash do ciclo, não o vetor completo de coeficientes. Corrigimos o teste para comparar o hash canônico com a cadeia integral orientada da Etapa 435; o alinhamento com a Etapa 437 continua sendo verificado termo a termo.

A execução final `49604102135` terminou com **success**. O artefato `borromean-stage508-oriented-massey-boundary-restriction`, ID `16911321129`, foi baixado e inspecionado.

Resultados certificados:
- ciclos fundamentais da Etapa 507 e da Etapa 435 coincidem pelo hash integral canônico;
- os três ciclos induzidos pela orientação ambiente coincidem termo a termo com os ciclos da Etapa 435 multiplicados pelas razões ((-1,+1,-1));
- vetor na ordem de fronteira ((m_2,m_1,m_3)): ((0,1,-1));
- vetor assinado na ordem meridiana de Wirtinger ((m_1,m_2,m_3)):
[
oxed{(1,0,-1)}.
]

A ambiguidade de sinal da Etapa 507 está resolvida no modelo semissimplicial e sob a convenção de orientação ambiente fixada. A inversão da orientação global troca simultaneamente os três sinais.

SHA-256 do ZIP: `a5114ce2b55b566cf362fdc91dc7269f5da283623a8147021f4d66c5c3f7a65d`. SHA-256 do JSON: `041ebdc86ba3e4a8f6d2e4ba8af4f8dc339bc408b50813bcb8b80ecd674f8ac2`.

Certificado-resumo versionado: `certificados/borromean_stage508_oriented_massey_boundary_restriction.json`.
