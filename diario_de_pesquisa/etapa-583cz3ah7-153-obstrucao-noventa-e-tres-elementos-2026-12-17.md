# Etapa 583-CZ.3-AH.7.153 — obstrução no nível dos conjuntos de 93 elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — derivação, regressões, auditoria finita e artefato CI aprovados.

## Estrutura extremal e contagem

Uma subfamília geradora mínima de um conjunto de 93 elementos tem no máximo 92 membros. Se possui exatamente 92, os geradores são pares com elementos privados distintos e um único elemento restante comum a todos; a configuração é uma estrela de 92 pares.

Com (q=g_2) e (a=\sum_{s=2}^{92}g_s):
\[
N_{93}\le g_{93}+\sum_{r=2}^{91}\binom ar+\binom q{92}.
\]
O último termo é a exceção da estrela: escolha das 92 folhas.

## Déficit e limiar

\[
D_{93}\ge\binom m{93}-\sum_{r=2}^{91}(92-r)\binom mr.
\]
A diferença em relação à etapa anterior é
\[
D_{93}-D_{92}=\binom m{93}-\binom m{92}-\sum_{r=2}^{91}\binom mr.
\]
É negativa em (m=275):
`-1620898294207617657799815303639868706926880442305555172690575293157753836`
e positiva em (m=276):
`18390218862548394781162907998634509311384799953817191740766494764431876053`.

Razões normalizadas por \(\binom m{93}\):
- (m=275): `-2957843602568645360948568072335526837457811026105027687391560753937507/2407943325745951525369552655037899726714511334204610268713515267145238000`.
- (m=276): `18390218862548394781162907998634509311384799953817191740766494764431876053/1990145421488653968902153551744110698721947597135403791925583372268759328000`.

Pela monotonicidade das razões \(\binom mr/\binom m{93}\) para (r<93), o primeiro limiar de melhoria é (m=276).

## Limite universal

\[
\mu(G)\le\max\{2^m-D_{93},3\cdot2^{m-2}\},\qquad m\ge276.
\]

Primeiros cinco limites superiores:
- 276: `121416805614985423865365544658886923730282506403485719386127199721148590854812127624`
- 277: `242833611248361066593279484098936755459199522118356238726071591183063676474056156141`
- 278: `485667222555134586362619387856961865521582309584720638198205867933807987827723473042`
- 279: `971334445243288858212270224591028070503148031873271331272982079105309401528607148887`
- 280: `1942668890752617087398603346936264819926262889154202772299104844686005654803534678172`

## Implementação e certificação

- Script: `scripts/analyze_stage583cz3ah7_153_93set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_153_93set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-153.yml`.
- CI: [run 49980057753](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49980057753), `completed/success`; job `audit-ah7-153` aprovado.
- Sete testes aprovados; auditoria de 2.178 vetores, 462 para (m=6) e 1.716 para (m=7). Mínimos observados: -5.001 e -10.479, acima dos déficits-alvo -5.058 e -10.599.
- Artefato `ah7153-93set-obstruction`, ID `17081209216`, SHA-256 `d28a5d401d634d6ac6f57b592dfd161b279c50b409f489a20d48ef702c4cf693`.

## Escopo lógico

O resultado é um limite combinatório superior condicionado às hipóteses estruturais da família geradora. A enumeração finita valida o tratamento computacional dos parâmetros para (m=6,7), mas não prova atingibilidade, optimalidade ou novidade matemática.
