# Etapa 583-CZ.3-AH.7.152 — obstrução no nível dos conjuntos de 92 elementos

**Data:** 17/12/2026  
**Estado:** derivação exata e implementação registradas; homologação GitHub Actions pendente de execução observável.

## Estrutura extremal

Uma subfamília geradora mínima de um conjunto de 92 elementos tem no máximo 91 membros. Se possui exatamente 91, cada gerador é um par com um elemento privado distinto; o único elemento restante é comum a todos. Portanto, a configuração extrema é uma estrela de 91 pares.

Com (q=g_2) e (a=\sum_{s=2}^{91}g_s), a contagem é
\[
N_{92}\le g_{92}+\sum_{r=2}^{90}\binom ar+\binom q{91}.
\]
O termo \(\binom q{91}\) é a exceção da estrela, escolhendo as 91 folhas.

## Déficit e limiar

\[
D_{92}\ge\binom m{92}-\sum_{r=2}^{90}(91-r)\binom mr.
\]
A diferença em relação à etapa anterior:
\[
D_{92}-D_{91}=\binom m{92}-\binom m{91}-\sum_{r=2}^{90}\binom mr.
\]
É negativa em (m=272) e positiva em (m=273). As razões normalizadas são:
- (m=272): `-909199536962316197433296401714994772682778555857450659574721261831921/725177859819418128619848906939558825446232705600647740637452353650556480`.
- (m=273): `460750743147430750430327732726350743920866710650643635849585136546654931/49402240886758758204127331198995746393175537991208767767569647771757937440`.

Como cada razão \(\binom mr/\binom m{92}\), com (r<92), decresce com (m), o primeiro limiar de melhoria é (m=273).

## Limite universal

\[
\mu(G)\le\max\{2^m-D_{92},3\cdot2^{m-2}\},\qquad m\ge273.
\]

Primeiros cinco limites superiores:
- 273: `15177100698091738585530616402156218895450317340964838043779193735312988690128638107`
- 274: `30354201398947981629945817306894404187258739145454876351462249285723488199537230097`
- 275: `60708402806682262785578963500543554213321318848279419471910822274229007780827174519`
- 276: `121416805633375642727913939440049831728917015714870519339944391461915085619244003677`
- 277: `242833611306773519769339903758025110062382787466364399472134276750744311353667291971`

## Implementação e auditoria finita

- Script: `scripts/analyze_stage583cz3ah7_152_92set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_152_92set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-152.yml` (ativo).
- Verificação local independente da lógica: sete casos de regressão; enumeração exaustiva de 462 vetores para (m=6) e 1.716 para (m=7), totalizando 2.178. Os mínimos observados foram -4.944 e -10.359, respectivamente, ambos acima dos déficits-alvo -5.001 e -10.479.
- A execução GitHub Actions não apareceu na consulta de runs após os commits do conector. Portanto, não declaro CI homologada nem artefato produzido nesta etapa.

## Escopo lógico

O resultado é um limite combinatório superior sob as hipóteses estruturais explicitadas. A enumeração finita testa o programa em (m=6,7), mas não substitui a prova estrutural geral, nem demonstra atingibilidade ou optimalidade.
