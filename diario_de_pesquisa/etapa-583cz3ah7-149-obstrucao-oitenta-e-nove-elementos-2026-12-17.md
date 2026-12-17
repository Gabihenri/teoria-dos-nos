# Etapa 583-CZ.3-AH.7.149 — obstrução no nível dos conjuntos de 89 elementos

**Data:** 17/12/2026  
**Escopo:** limite combinatório superior; aritmética exata e auditoria finita dos parâmetros.

## Estrutura

Uma subfamília geradora mínima de um conjunto de 89 elementos tem no máximo 88 membros. No caso de igualdade, cada gerador é um par e os 88 pares compartilham o único elemento restante: a configuração é uma estrela.

Com (q=g_2) e (a=\sum_{s=2}^{88}g_s), a contagem satisfaz
\[
N_{89}\le g_{89}+\sum_{r=2}^{87}\binom ar+\binom q{88}.
\]
O último termo é a exceção exata da estrela: escolher 88 folhas.

## Déficit

\[
D_{89}\ge\binom m{89}-\sum_{r=2}^{87}(88-r)\binom mr.
\]
A comparação com a etapa anterior é
\[
D_{89}-D_{88}=\binom m{89}-\binom m{88}-\sum_{r=2}^{87}\binom mr.
\]
O valor é negativo em (m=263) e positivo em (m=264); portanto, o primeiro limiar de melhoria é (m=264). A razão exata do déficit relativo é registrada no certificado JSON.

## Consequência

\[
\mu(G)\le\max\{2^m-D_{89},3\cdot2^{m-2}\},\qquad m\ge264.
\]
Os limites numéricos são calculados pelo script e armazenados no artefato CI. Não se afirma atingibilidade, sharpness ou optimalidade.

## Homologação CI

- Execução: [49978984100](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49978984100), conclusão `success`; job `audit-ah7-149` concluído com sucesso.
- Sete testes aprovados; auditoria de 2.178 vetores ((m=6,7)).
- Artefato `ah7149-89set-obstruction`, ID `17081369951`, digest SHA-256 `47f0660e976fc651df5daa003357a06ea0b73d3e6443c29551046a0e85447d57`.
- Limites universais calculados para (m=264,…268):
  - 264: `29642774768467300093777985127835039465654079058905462752287741127587145276846064`
  - 265: `59285549546333690482892887587980538463471609325107974942937315068296317170852153`
  - 266: `118571099122598416532129622332764934272178641295186610056455887675468682736569314`
  - 267: `237142198313392821057264886183737805394265296979325243117555256125998724176830075`
  - 268: `474284396763177618100541055403891484488346622736554532244397473802120165761019988`

## Auditoria reprodutível

- Script: `scripts/analyze_stage583cz3ah7_149_89set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_149_89set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-149.yml`.
- A auditoria enumera os parâmetros inteiros admissíveis para (m=6,7), totalizando 2.178 vetores.
- Homologação condicionada ao sucesso integral da CI, inspeção dos jobs/logs e verificação do artefato e SHA-256.
