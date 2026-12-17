# Etapa 583-CZ.3-AH.7.154 — obstrução no nível dos conjuntos de 94 elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — derivação, testes de regressão, auditoria finita e artefato GitHub Actions aprovados.

## Estrutura extremal e contagem

Uma subfamília geradora mínima de um conjunto de 94 elementos possui no máximo 93 membros. Se possui 93, os geradores são pares com elementos privados distintos e um único elemento restante comum a todos; a configuração excepcional é uma estrela de 93 pares.

Com (q=g_2) e (a=\sum_{s=2}^{93}g_s):
\[
N_{94}\le g_{94}+\sum_{r=2}^{92}\binom ar+\binom q{93}.
\]
O termo \(\binom q{93}\) corresponde à escolha das 93 folhas.

## Déficit e limiar

\[
D_{94}\ge\binom m{94}-\sum_{r=2}^{92}(93-r)\binom mr.
\]
A diferença em relação à etapa anterior:
\[
D_{94}-D_{93}=\binom m{94}-\binom m{93}-\sum_{r=2}^{92}\binom mr.
\]
É negativa em (m=278):
`-10665908114196725294657826832745093620815196640739302861721661350501672617`
e positiva em (m=279):
`122353777372834723582446512627238319083014858235831040375971764522658504888`.

Razões normalizadas por \(\binom m{94}\):
- (m=278): `-39573569830168058498810210828637076965487648980002682023744574079577/32875403420917370967724222805340800494283527110073407425756299925148000`.
- (m=279): `36676791778427674934786124888260887015292223691795875412461560108710583/4005623562624166726011355355282899007251801076471761716800240740947407700`.

Como as razões \(\binom mr/\binom m{94}\), para (r<94), decrescem com (m), o primeiro limiar de melhoria é (m=279).

## Limite universal

\[
\mu(G)\le\max\{2^m-D_{94},3\cdot2^{m-2}\},\qquad m\ge279.
\]

Primeiros cinco limites superiores:
- 279: `971334445120935080839435501008581557875909712790256473037151038729337637005948643999`
- 280: `1942668890364223939051705725599609628379057744663527804310133117834647038534555818275`
- 281: `3885337781116841026450309072535874448305320633817730576609237962520652693338090521927`
- 282: `7770675563118040451755760683916432024523137069373229994075688632508290598953778676939`
- 283: `15541351128004797701221806445522230304871265742221997669865802679950551622462752594287`

## Implementação e certificação

- Script: `scripts/analyze_stage583cz3ah7_154_94set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_154_94set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-154.yml`.
- CI: [run 49980387659](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49980387659), `completed/success`; job `audit-ah7-154` aprovado.
- Sete testes aprovados; auditoria de 2.178 vetores (462 para (m=6), 1.716 para (m=7)). Mínimos observados: -5.058 e -10.599, acima dos déficits-alvo -5.115 e -10.719.
- Artefato `ah7154-94set-obstruction`, ID `17082776325`, SHA-256 `c3c859ca926bf1f6a1cf61c32d5e9aa2468c055b951cb5b7f4929092b2729ad4`.

## Escopo lógico

O resultado fornece um limite combinatório superior condicionado à estrutura geradora adotada. A enumeração finita verifica os parâmetros inteiros para (m=6,7), sem demonstrar atingibilidade, optimalidade ou novidade matemática.
