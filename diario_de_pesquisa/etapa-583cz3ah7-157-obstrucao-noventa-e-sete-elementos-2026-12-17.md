# Etapa 583-CZ.3-AH.7.157 — obstrução no nível dos conjuntos de 97 elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — derivação estrutural, sete testes, auditoria paramétrica e artefato CI aprovados.

## Contagem geradora

Uma subfamília geradora mínima de um conjunto de 97 elementos possui no máximo 96 membros. No caso extremo de 96 geradores, os geradores são pares que compartilham um ponto comum e têm 96 folhas privadas: a estrela de 96 pares.

Com (q=g_2) e (a=\sum_{s=2}^{96}g_s):
\[
N_{97}\le g_{97}+\sum_{r=2}^{95}\binom ar+\binom q{96}.
\]
A exceção da estrela é escolher 96 folhas entre os (q) pares.

## Déficit e limiar

\[
D_{97}\ge\binom m{97}-\sum_{r=2}^{95}(96-r)\binom mr.
\]
Comparação com AH.7.156:
\[
D_{97}-D_{96}=\binom m{97}-\binom m{96}-\sum_{r=2}^{95}\binom mr.
\]

Valores exatos:
- (m=285): `-25640856428973599364004894243157254725414110730354417429111771796996469444802`.
- (m=286): `-20222639266649012395271626267673349534492017245834880638179378295181769494889`.
- (m=287): `-3043615177039998301435402453109344390785489626600494299800309114742509739664`.
- (m=288): `36063073506833826443100214623632570875404082433742255990473757786888941494985`.

Razões normalizadas por \(\binom m{97}\):
- (m=285): `-1424492023831866631333605235730958595856339485019689857172876210944248302489/65224054541726191298750140659146435824306028851235303862092747127503455729500`.
- (m=286): `-29695505531055818495259363094968207833321611227363995063405841843145035969/2608779749518731656729255328790417543633525522893965024062446776933919074000`.
- (m=287): `-380451897129999787679425306638668048848186203325061787475038639342813717458/335446168226439175074186030425066274770093199258589988196008575796976106089525`.
- (m=288): `70025385450162769792427601210937030826027344531538361146550985993959109699/7857144020675198082355762863816933838970108586303983457567262325382330589440`.

Para cada (r<97), \(\binom mr/\binom m{97}\) decresce com (m); em particular \(\binom m{96}/\binom m{97}=97/(m-96)\). Portanto, a diferença normalizada cresce com (m). O primeiro limiar positivo é (m=288).

## Limite universal

\[
\mu(G)\le\max\{2^m-D_{97},3\cdot2^{m-2}\},\qquad m\ge288.
\]

Cinco primeiros limites superiores:
- 288: `497323236117599585159542411209022204601959089281940713286816524112329821997252440470208`
- 289: `994646472271262243825918648861144623827550749439285509007375304215133401781393822462473`
- 290: `1989292944656800938526418773654460696432217900286354244569178365001288695152939488916394`
- 291: `3978585889573712907858487791557423939755785220074455752681218972902474786617612911181223`
- 292: `7957171779667647877328276071611852973294269279152406032448162431604744365858693689031860`

## Auditoria computacional

- Script: `scripts/analyze_stage583cz3ah7_157_97set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_157_97set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-157.yml`.
- CI final: [run 49981338670](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49981338670), `completed/success`; job `audit-ah7-157` aprovado.
- Sete testes aprovados.
- 2.178 vetores inteiros auditados: 462 para (m=6), 1.716 para (m=7).
- Mínimos observados: -5.229 e -10.959; déficits-alvo: -5.286 e -11.079.
- Artefato `ah7157-97set-obstruction`, ID `17083296443`, SHA-256 `cd781fe6d9d4b395453a467380ec2e6c5708d5973800bfe8c7b2b93e4f179d40`.

## Escopo lógico

A etapa estabelece um limite combinatório superior sob a estrutura geradora considerada e identifica a primeira melhoria de déficit em (m=288). A auditoria finita cobre os parâmetros inteiros para (m=6,7); não demonstra atingibilidade, optimalidade ou novidade matemática.
