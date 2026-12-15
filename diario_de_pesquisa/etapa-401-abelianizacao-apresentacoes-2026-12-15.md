# Etapa 401 — Abelianização das apresentações — 15/12/2026

## Objetivo

Comparar um invariante necessário de isomorfismo entre:
1. a apresentação semissimplicial reduzida certificada na Etapa 329, com três geradores e dois relatores distintos;
2. a apresentação candidata do fecho da trança, com três geradores e três relatores, transportada provisoriamente para a mesma base livre \((g_{665},g_{68},g_{668})\).

## Método

Para cada relator, calculamos o vetor de somas de expoentes. Esses vetores formam a matriz de relações da abelianização. Determinamos o posto racional e os divisores determinantes (MCD dos menores), que fornecem os fatores de Smith não triviais.

O cálculo é implementado sem dependências externas e é reexecutado pelo workflow de CI.

## Resultado certificado

Nas duas apresentações, todos os vetores de somas de expoentes são nulos. Portanto, as matrizes de relações são matrizes nulas (de tamanhos 2×3 e 3×3, respectivamente).

Assim, em ambas:
\[
G_{\mathrm{ab}}\cong \mathbb Z^3.
\]

Não há fatores de torção na abelianização. As duas abelianizações coincidem.

## Interpretação

A abelianização não distingue essas apresentações. Isso é compatível com a expectativa de que os geradores representem meridianos com abelianizações independentes, mas não demonstra equivalência das apresentações nem igualdade dos fechos normais.

Importante: a marcação que transporta os geradores candidatos para a base semissimplicial continua provisória. O resultado é uma comparação algébrica sob essa identificação, não uma prova de que ela seja a identificação geométrica correta.

## Próximo passo

Calcular invariantes mais finos:
- quocientes nilpotentes de classe crescente, com algoritmos e convenções explicitados;
- matriz de Fox e módulos de Alexander, escolhendo cuidadosamente a variável/representação abeliana;
- invariantes de grupos finitamente apresentados que possam produzir obstruções, sem tratar coincidências como provas de isomorfismo.

## Reprodutibilidade

- Script: `scripts/borromean_stage401_abelianization_comparison.py`.
- Certificado: `certificados/borromean_stage401_abelianization_comparison.json`.
- Workflow: `.github/workflows/borromean-stage401.yml`.

**Classificação:** resultado exato e reproduzível; abelianizações iguais a \(\mathbb Z^3\); questão de isomorfismo permanece em aberto.
