# Etapa 583-CZ.3-AH.7.150 — obstrução no nível dos conjuntos de 90 elementos

**Data:** 17/12/2026  
**Escopo:** limite combinatório superior; aritmética exata e auditoria finita dos parâmetros.

## Estrutura

Uma subfamília geradora mínima de um conjunto de 90 elementos tem no máximo 89 membros. No caso de igualdade, cada gerador é um par e os 89 pares compartilham o único elemento restante: a configuração é uma estrela.

Com (q=g_2) e (a=\sum_{s=2}^{89}g_s), a contagem satisfaz
\[
N_{90}\le g_{90}+\sum_{r=2}^{88}\binom ar+\binom q{89}.
\]
O último termo é a exceção exata da estrela: escolher 89 folhas.

## Déficit

\[
D_{90}\ge\binom m{90}-\sum_{r=2}^{88}(89-r)\binom mr.
\]
A comparação com a etapa anterior é
\[
D_{90}-D_{89}=\binom m{90}-\binom m{89}-\sum_{r=2}^{88}\binom mr.
\]
O valor é negativo em (m=266) e positivo em (m=267); portanto, o primeiro limiar de melhoria é (m=267).

Razões exatas:
- (m=266): (-1133043315797737859597143162411656052683013311769287812238502737521/866921794961422837071623825612825159673056058863062740462461433539280).
- (m=267): (29095862736433341630490644267290407867788244441227063485714119383927/3061718618112462478611198935482860664959332322396778117909675148225740).

## Consequência

\[
\mu(G)\le\max\{2^m-D_{90},3\cdot2^{m-2}\},\qquad m\ge267.
\]

Limites universais calculados:
- 267: `237142198250894907899406068361443901508125500879316094057799523758684795740154879`
- 268: `474284396564287728956670954545181706902390797858641337175354779884683519917008183`
- 269: `948568793327465347057212009949073191390737420595195869419752253686803685678051487`
- 270: `1897137587108027815524915229094294116473121771274921571386736178507343108418834999`
- 271: `3794275175122249873870812876580883700329537402718902807867935699282157690963110463`

Os valores são limites superiores; não se afirma atingibilidade, sharpness ou optimalidade.

## Auditoria reprodutível e homologação CI

- Script: `scripts/analyze_stage583cz3ah7_150_90set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_150_90set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-150.yml`.
- Execução: [49979186782](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49979186782), conclusão `success`; job `audit-ah7-150` concluído.
- Sete testes aprovados; auditoria de 2.178 vetores para (m=6,7).
- Artefato `ah7150-90set-obstruction`, ID `17082660334`, SHA-256 `dac20de55fbc74d486862f0556265fbc64a40aa1c3fdab8edf2d939e3a03c8cf`.

## Escopo lógico

A etapa estabelece um limite combinatório superior sob as hipóteses registradas. A CI certifica os testes, a enumeração paramétrica finita e a geração do certificado; não substitui a demonstração estrutural nem estabelece atingibilidade.
