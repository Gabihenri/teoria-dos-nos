# Etapa 404 — Ideal de Magnus truncado no grau 4 — 15/12/2026

## Objetivo

Prosseguir a comparação marcada das apresentações semissimplicial reduzida e candidata do fecho da trança, depois da igualdade exata dos reticulados de relações no terceiro nível central inferior (Etapa 403).

## Invariante calculado

Não identificamos automaticamente o quociente da álgebra de grupo truncada com o quociente nilpotente de classe 4. Em vez disso, calculamos um invariante integral preciso: o ideal bilateral gerado pelos elementos \(r-1\) no anel de Magnus não comutativo truncado em grau 5, isto é, conservando monômios de graus até 4.

A expansão é
\[
x_i\mapsto 1+X_i,\qquad
x_i^{-1}\mapsto 1-X_i+X_i^2-X_i^3+X_i^4.
\]
Como os relatores começam no grau 3, o ideal bilateral até o grau 4 é gerado pelos elementos \(r-1\), \(X_i(r-1)\) e \((r-1)X_i\), para \(i=1,2,3\). Não há contribuição de multiplicadores de grau 2 ou superior nessa truncagem.

A base ambiente contém todos os monômios de graus 3 e 4 em três variáveis, totalizando \(3^3+3^4=108\) coordenadas. A forma normal de Hermite foi calculada sobre os inteiros com SymPy 1.14.0.

## Resultado certificado

| Dado | Semissimplicial | Candidata |
|---|---:|---:|
| Relatores | 2 | 3 |
| Geradores do ideal na truncagem | 14 | 21 |
| Posto do reticulado | 14 | 14 |

Os reticulados dos termos líderes de grau 3 coincidem, com posto 2. Porém, os reticulados bilaterais integrais completos, incluindo grau 4, **não coincidem**.

As formas normais de Hermite têm dimensão \(108\times14\), mas são diferentes. Na ordenação canônica usada no certificado, a primeira diferença aparece na entrada (linha 3, coluna 9, índices iniciados em 1): o valor é 0 para a apresentação semissimplicial e 1 para a apresentação candidata.

## Interpretação

A álgebra de Magnus truncada no grau 4 distingue as duas apresentações sob a identificação comum provisória. Isso é uma obstrução à igualdade desses quocientes de álgebra marcados.

**Não concluímos** que os quocientes nilpotentes de classe 4 dos grupos sejam diferentes: a equivalência entre a truncagem da álgebra de grupo e o quociente nilpotente integral não foi estabelecida aqui. Tampouco há conclusão sobre isomorfismo abstrato dos grupos originais. A marcação candidata do fecho da trança continua provisória.

## Reprodutibilidade

- Script: `scripts/borromean_stage404_magnus_ideal_degree4.py`.
- Certificado: `certificados/borromean_stage404_magnus_ideal_degree4.json`.
- Workflow: `.github/workflows/borromean-stage404.yml`.
- Execução CI: [49517503461](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49517503461), conclusão `success`.

**Classificação:** diferença exata de ideais bilaterais integrais na álgebra de Magnus truncada até grau 4; não é, sem argumento adicional, uma diferença provada dos quocientes nilpotentes de classe 4.
