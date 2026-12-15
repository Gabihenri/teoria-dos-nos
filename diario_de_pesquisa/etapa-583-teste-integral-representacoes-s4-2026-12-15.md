# Etapa 583 — teste integral das representações de S4

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução [49641941291](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49641941291), concluída com sucesso.  
**Artefato agregado:** `borromean-stage583-complete-s4-test` (ID 16927268834; digest `sha256:fae35383aa8d63c4786c98fbfefd7a88f51a65ea788dda17cac26c76e1c4f100`).

## Objetivo

Completar o filtro da Etapa 582 aplicando a cada um dos 19.160 candidatos sobreviventes todas as representações válidas do grupo de Borromeu em (S_4), e não apenas a representação testemunha usada inicialmente.

## Cobertura

A enumeração das (24^3=13.824) atribuições de imagens dos três meridianos produziu exatamente 3.168 homomorfismos válidos (G\to S_4). Para cada candidato, a representação testemunha da Etapa 582 já havia sido testada; esta etapa examinou as outras 3.167.

A execução foi particionada por três padrões de sinais, com certificados individuais e agregação final. O código foi corrigido para não interromper o teste de um candidato após encontrar uma representação separadora: cada candidato foi contado contra todas as 3.167 representações adicionais.

## Resultado

- Candidatos reexaminados: 19.160.
- Representações válidas (G\to S_4): 3.168.
- Testes adicionais realizados: **60.679.720**, exatamente (19.160\times3.167).
- Candidatos separados por alguma representação adicional: 18.476.
- Candidatos que sobreviveram a todas as 3.168 representações: **684**.

| Padrão de sinais | Candidatos iniciais | Testes adicionais | Sobreviventes |
|---|---:|---:|---:|
| ((+,-,-)) | 6.406 | 20.287.802 | 228 |
| ((-,+,-)) | 6.348 | 20.104.116 | 228 |
| ((-,-,+)) | 6.406 | 20.287.802 | 228 |
| **Total** | **19.160** | **60.679.720** | **684** |

As listas reconstruídas dos sobreviventes da Etapa 582 coincidem elemento a elemento com o arquivo integral arquivado. A validação CI exige a cobertura exata (19.160\times3.167), além da completude dos três padrões.

## Interpretação e limites

Sobreviver a todos os homomorfismos (G\to S_4) é apenas uma condição necessária para descida ao grupo apresentado. Não demonstra pertinência ao fecho normal dos relatores, existência de aplicação inversa, preservação periférica ou homeomorfismo dos complementos.

Os 684 candidatos são encaminhados às etapas 583-A, 583-B e 583-C para filtros independentes: automorfismos de (F_3), conjugação estrita dos relatores e certificados limitados de van Kampen.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583_complete_s4_survivor_test.py`.
- Workflow: `.github/workflows/borromean-stage583-complete-s4-survivor-test.yml`.
- Commit do código de cobertura integral: `bbf8119589d8074fee41b2fc93a47a6515e2dda0`.
- CI: run `49641941291`; três shards e agregação concluídos com sucesso.
