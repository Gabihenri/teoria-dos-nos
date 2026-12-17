# Etapa 583-CZ.3-AH.7.156 — obstrução no nível dos conjuntos de 96 elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — derivação estrutural, sete testes, auditoria paramétrica e artefato CI aprovados.

## Contagem geradora

Uma subfamília geradora mínima de um conjunto de 96 elementos possui no máximo 95 membros. No caso extremo de 95 geradores, os geradores são pares que compartilham um ponto comum e têm 95 folhas privadas: a estrela de 95 pares.

Com (q=g_2) e (a=\sum_{s=2}^{95}g_s):
\[
N_{96}\le g_{96}+\sum_{r=2}^{94}\binom ar+\binom q{95}.
\]
A exceção da estrela é escolher 95 folhas entre os (q) pares.

## Déficit

\[
D_{96}\ge\binom m{96}-\sum_{r=2}^{94}(95-r)\binom mr.
\]
Comparação com AH.7.155:
\[
D_{96}-D_{95}=\binom m{96}-\binom m{95}-\sum_{r=2}^{94}\binom mr.
\]

Valores exatos:
- (m=282): `-3859214965563939286413314524549096706345975852965922523944899675994398741453`.
- (m=283): `-3045059032295925478960445362215116547645818558759117960834907219023586954188`.
- (m=284): `-462186301317626593818209944056144785470123582837887982790944337497579952459`.
- (m=285): `5418217162324586968733267975483905190922093484519536790932393501814699950198`.

Razões normalizadas por \(\binom m{96}\):
- (m=282): `-259129454479550076305198047710273061595781632509630197001604759013925921/11735988156604783838756145161446792100498581864248975562737726836292142200`.
- (m=283): `-11255152624657825890268807613492306532097145640548508807438632771351431/977692656659404412942716252485999344151910700245340394781358186812805550`.
- (m=284): `-1633167142465111638933604042601218323215984391653314426823124867482614673/1411954611987526253891485284122121095396916823188355843322967410385233819400`.
- (m=285): `903036193720764494788877995913984198487015580753256131822065583635783325033/100424337945197469142520057840273083729487060294759118644809467799489447710500`.

Para cada (r<96), \(\binom mr/\binom m{96}\) decresce com (m), inclusive (\binom m{95}/\binom m{96}=96/(m-95)\). Assim, a diferença normalizada cresce com (m). O primeiro limiar positivo é (m=285).

## Limite universal

\[
\mu(G)\le\max\{2^m-D_{96},3\cdot2^{m-2}\},\qquad m\ge285.
\]

Cinco primeiros limites superiores:
- 285: `62165404507315631644248254605622660327223264230006724310458638746505225064296576404067`
- 286: `124330809020049480450821096179978588629930433650935542105436814283942843630407852784837`
- 287: `248661618057277984991251206453793401074424872445577611830108014906264756441254965351783`
- 288: `497323236153662658666376237652122419225591660157344795720558780102803579784141381965193`
- 289: `994646472385538694700500124793316072604667150847068735561803060786155293371545666426755`

## Auditoria computacional

- Script: `scripts/analyze_stage583cz3ah7_156_96set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_156_96set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-156.yml`.
- CI: [run 49980991804](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49980991804), `completed/success`; job `audit-ah7-156` aprovado.
- Sete testes aprovados.
- 2.178 vetores inteiros auditados: 462 para (m=6), 1.716 para (m=7).
- Mínimos observados: -5.172 e -10.839; déficits-alvo: -5.229 e -10.959.
- Artefato `ah7156-96set-obstruction`, ID `17083132279`, SHA-256 `566c1d41193eff3fabad7a40a6e183faa01c4faee41145d9b7f1c22ef72471fd`.

## Escopo lógico

A etapa estabelece um limite combinatório superior sob a estrutura geradora considerada e identifica a primeira melhoria de déficit em (m=285). A auditoria finita cobre os parâmetros inteiros para (m=6,7); não demonstra atingibilidade, optimalidade ou novidade matemática.
