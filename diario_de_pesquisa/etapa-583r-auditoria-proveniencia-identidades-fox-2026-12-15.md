# Etapa 583-R — auditoria de proveniência e identidade fundamental de Fox

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49652516168](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49652516168), concluída com sucesso.

## Motivação

Antes de aumentar a dimensão das coberturas finitas, foi realizada uma auditoria independente da base matemática e da proveniência dos dados usados na Etapa 583-Q.

O programa C++ da Etapa 583-Q contém uma cópia literal dos três relatores de Wirtinger. A preparação dos candidatos, por sua vez, lê esses relatores do certificado de apresentação da Etapa 329. A nova etapa verifica que as duas fontes coincidem exatamente, evitando que o cálculo e sua preparação usem apresentações diferentes sem perceber.

## Verificações executadas

1. Os três relatores lidos de `certificados/borromean_stage329_explicit_wirtinger_isomorphism.json` foram comparados termo a termo com as três palavras fixadas no verificador C++ da Etapa 583-Q.
2. Foram reconstruídas as 612 entradas candidatas a partir dos artefatos originais das Etapas 582 e 583-F.
3. Para cada palavra, foram calculadas exatamente sobre (mathbb Z[mathbb Z^3]) as três derivadas de Fox abelianizadas.
4. Foi verificada a identidade fundamental
   [
   sum_{j=1}^{3}
   overline{rac{partial w}{partial m_j}}(m_j-1)
   =overline{w}-1.
   ]
5. Foi confirmado que os três relatores de origem e as 1.836 imagens candidatas de relatores têm abelianização nula.
6. O certificado da Etapa 583-Q foi reconciliado: 612 candidatos, 5.508 verificações candidato–relator, dimensões 24, 81 e 375, postos 5, 28 e 176, e nenhuma obstrução.

## Resultado

<badge color="success">Auditoria aprovada</badge>

- Relatores de origem comparados com a fonte: 3/3.
- Imagens candidatas de relatores verificadas: 1.836/1.836.
- Identidades fundamentais de Fox verificadas exatamente: **1.839**.
- Falhas de abelianização: zero.
- Divergências entre os relatores da fonte e os constantes do verificador: zero.
- Certificado 583-Q reconciliado: 612/612 candidatos.

## Interpretação e limites

A Etapa 583-R confirma a consistência entre a apresentação de Wirtinger registrada na Etapa 329, a preparação das palavras candidatas e a identidade fundamental usada no cálculo de Fox.

Ela não transforma a condição de módulo de Fox em condição suficiente: os 612 candidatos continuam sem prova de pertinência no fecho normal completo. Também não demonstra descida ao grupo apresentado, preservação periférica ou realização geométrica.

## Reprodutibilidade

- Auditor: `scripts/borromean_stage583r_fox_source_identity_audit.py`.
- Workflow: `.github/workflows/borromean-stage583r-fox-source-identity-audit.yml`.
- CI: run `49652516168`, job `verify`, success.
- Fontes: certificado da Etapa 329 e artefatos das Etapas 582, 583-F e 583-Q.

## Próxima etapa

Com a proveniência e a identidade formal verificadas, o próximo avanço pode investigar coberturas abelianas de expoentes maiores. A implementação deverá usar álgebra esparsa e validação independente, sem extrapolar os resultados atuais.
