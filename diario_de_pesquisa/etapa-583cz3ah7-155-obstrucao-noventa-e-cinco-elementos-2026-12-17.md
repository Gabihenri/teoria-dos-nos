# Etapa 583-CZ.3-AH.7.155 — obstrução no nível dos conjuntos de 95 elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — derivação combinatória, testes exatos, auditoria paramétrica e artefato de CI aprovados.

## Contagem geradora

Uma subfamília geradora mínima de um conjunto de 95 elementos tem no máximo 94 membros. No caso extremo de 94 geradores, a configuração estrutural é a estrela de 94 pares com um ponto comum.

Definindo (q=g_2) e (a=\sum_{s=2}^{94}g_s):
\[
N_{95}\le g_{95}+\sum_{r=2}^{93}\binom ar+\binom q{94}.
\]
O último termo contabiliza a exceção da estrela: escolher 94 folhas entre os (q) pares.

## Déficit

\[
D_{95}\ge\binom m{95}-\sum_{r=2}^{93}(94-r)\binom mr.
\]
Comparação com AH.7.154:
\[
D_{95}-D_{94}=\binom m{95}-\binom m{94}-\sum_{r=2}^{93}\binom mr.
\]

Valores exatos:
- (m=280): `-458595613934026352728469157125720787528286514639379871208351371575764679303`.
- (m=281): `-70202465587128731391813965578515643037611546650408144356992755306785819686`.
- (m=282): `814155933268013807452869162333980158700157294206804563109992456970811787547`.

Razões normalizadas por \(\binom m{95}\):
- (m=280): `-667533644736574021438819733807453839196923602095167206999055853822073769/57328933691503587764233307442927301075519226990128601615395217517875654400`.
- (m=281): `-124915419194179237351982145157501144195038339235601680350520916915989003/105873595285115496758140543584115741502370185328543949757463748480592942400`.
- (m=282): `54667020295978903340688186553010149647495957443550967777478846234527079/6024892315690156409201015697855037655870929727101078363758405220770297600`.

Para (r<95), as razões \(\binom mr/\binom m{95}\) decrescem com (m); também \(\binom m{94}/\binom m{95}=95/(m-94)\) decresce. Logo a diferença normalizada é crescente e o primeiro limiar é (m=282).

## Limite universal

\[
\mu(G)\le\max\{2^m-D_{95},3\cdot2^{m-2}\},\qquad m\ge282.
\]

Cinco primeiros valores:
- 282: `7770675562303884518487746876463562862189156910673072699868884069398298141982966889392`
- 283: `15541351125421924970243507560379994886712293980046302693944572701906588740936745592275`
- 284: `31082702253426722671465314005902225191583559722268300363810375381857140363399498212598`
- 285: `62165404512733848806572841574355928302707169420928817794978175537437618566111276354265`
- 286: `124330809037228504540430110273814812444494438794642069724671200622321912810847112540348`

## Auditoria computacional

- Script: `scripts/analyze_stage583cz3ah7_155_95set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_155_95set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-155.yml`.
- CI: [run 49980675723](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49980675723), `completed/success`; job `audit-ah7-155` aprovado.
- 7 testes aprovados.
- 2.178 vetores inteiros auditados: 462 para (m=6), 1.716 para (m=7).
- Mínimos observados: -5.115 e -10.719; déficits-alvo: -5.172 e -10.839.
- Artefato `ah7155-95set-obstruction`, ID `17083300466`, SHA-256 `9a51faf119bc04fbc6ee3fcce77b94bb4cb0c95219b61e07abec9c77125c8ff5`.

## Escopo

O resultado estabelece um limite superior estrutural e uma melhoria de déficit a partir de (m=282). A auditoria finita verifica os parâmetros (m=6,7); não prova atingibilidade, optimalidade nem novidade matemática.
