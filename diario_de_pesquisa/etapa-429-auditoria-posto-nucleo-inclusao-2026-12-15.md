# Etapa 429 — auditoria de posto e núcleo dos mapas de inclusão — 15/12/2026

## Objetivo

Extrair uma conclusão independente e explícita dos mapas de inclusão calculados na Etapa 428: posto e dimensão do núcleo em cada componente e em cada corpo usado.

## Resultado

O verificador lê o certificado numérico da Etapa 428, reconstrói cada matriz (3\times2) e calcula seu posto por eliminação gaussiana modular exata. As nove matrizes (três componentes × três corpos) têm posto 1. Logo, em todos os casos, o núcleo tem dimensão 1 e a imagem tem dimensão 1.

Isso reforça a conclusão finito-dimensional: cada toro de fronteira testado possui uma direção homológica que se torna nula no núcleo compacto e outra cuja classe sobrevive.

## Limites

Os vetores do núcleo são relativos às bases algorítmicas dependentes do corpo. Não foram transportados para uma base integral comum nem identificados como longitude preferencial. Postos sobre três corpos não substituem Smith normal form e não excluem torsão em todos os primos. Também não há ainda correspondência entre os rótulos combinatórios e os componentes geométricos rotulados.

## Arquivos

- Verificador: `scripts/borromean_stage429_boundary_inclusion_rank_audit.py`.
- Certificado: `certificados/borromean_stage429_boundary_inclusion_rank_audit.json`.
- Workflow: `.github/workflows/borromean-stage429.yml`.

**Classificação:** auditoria finita dos postos e dimensões dos núcleos, baseada nos mapas efetivamente calculados na Etapa 428; não é classificação integral.
