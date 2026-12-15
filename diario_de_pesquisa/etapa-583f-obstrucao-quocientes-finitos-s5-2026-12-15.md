# Etapa 583-F — obstrução exaustiva por quocientes finitos em S5

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49646800907](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49646800907), concluída com sucesso.  
**Artefato:** `borromean-stage583f-s5-finite-quotient-obstruction` (ID 16929992773; SHA-256 do ZIP: `d58f4ae07a9a649c6ca3e3f44f56a6c65b030b8e3b96006bafd9fbe768c00851`).

## Objetivo

Aplicar uma obstrução por quocientes finitos maior aos 684 mapas que sobreviveram a todos os homomorfismos válidos para (S_4). Para cada candidato, basta encontrar um homomorfismo (ho:G\to S_5) que mate os três relatores da apresentação, mas para o qual alguma imagem de relator sob o candidato seja não identidade. Isso prova que aquele candidato não induz um endomorfismo do grupo apresentado.

## Enumeração exaustiva de homomorfismos para S5

Foram enumeradas todas as (120^3=1.728.000) atribuições dos três geradores a permutações de cinco elementos. A filtragem exata pelos três relatores produziu:
- **68.880 homomorfismos** (G\to S_5);
- **64.200 não abelianos**;
- 4.680 abelianos.

O verificador foi implementado em C++17 com tabela de composição e inversas das 120 permutações. Os candidatos foram preparados a partir das listas certificadas das Etapas 582 e 583. Para cada candidato, o teste percorreu os homomorfismos válidos até encontrar a primeira imagem de relator não trivial ou até esgotar toda a família.

## Resultado

Dos 684 candidatos que haviam sobrevivido a (S_4):
- **72 são separados por (S_5)** e, portanto, não descendem ao grupo apresentado;
- **612 não são separados por nenhum dos 68.880 homomorfismos para (S_5)**; isso não prova que descendam;
- os 72 testemunhos separadores são não abelianos;
- foram realizados 43.202.520 exames candidato–representação, interrompendo cada candidato assim que apareceu uma obstrução.

| Padrão de sinais | Candidatos testados | Separados por S5 | Sem obstrução em S5 |
|---|---:|---:|---:|
| ((+,-,-)) | 228 | 24 | 204 |
| ((-,+,-)) | 228 | 24 | 204 |
| ((-,-,+)) | 228 | 24 | 204 |
| **Total** | **684** | **72** | **612** |

Cada testemunho guarda as imagens dos três geradores em (S_5), o relator cuja imagem não é identidade e a permutação resultante. A etapa de validação da CI reavaliou os três relatores originais em cada testemunho, verificou que a atribuição é não abeliana e confirmou a imagem não trivial da palavra correspondente ao candidato.

## Interpretação e limites

A separação por um homomorfismo válido para (S_5) é uma obstrução rigorosa: o candidato específico não pode induzir um endomorfismo da apresentação. Assim, 72 mapas adicionais foram eliminados além dos filtros anteriores.

Os 612 candidatos restantes apenas não foram separados por (S_5). Não se conclui que preservem o fecho normal completo, que descendam ao grupo, que sejam automorfismos do grupo ou que admitam realização geométrica. Quocientes finitos maiores e métodos de fecho normal continuam necessários.

## Reprodutibilidade

- Preparação dos candidatos: `scripts/borromean_stage583f_prepare_s5_candidates.py`.
- Verificador compilado: `scripts/borromean_stage583f_s5_finite_quotient.cpp`.
- Workflow: `.github/workflows/borromean-stage583f-s5-finite-quotient-test.yml`.
- Entradas: arquivos de candidatos das Etapas 582 e 583, mais a apresentação de Wirtinger da Etapa 329.
- CI: run `49646800907`, job `verify`, success.
- Certificado: `borromean-stage583f-s5-finite-quotient-obstruction`, artefato ID `16929992773`.

## Próximo passo

Aplicar um teste independente de (S_6) ou ampliar o método de van Kampen para conjugadores de célula de raio 3. A escolha deve ser precedida por estimativa de custo e implementação com testemunhos verificáveis; a família de 612 sobreviventes não deve ser tratada como classificada.
