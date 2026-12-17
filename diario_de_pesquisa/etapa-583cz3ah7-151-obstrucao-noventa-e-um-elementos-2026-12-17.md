# Etapa 583-CZ.3-AH.7.151 — obstrução no nível dos conjuntos de 91 elementos

**Data:** 17/12/2026  
**Escopo:** limite combinatório superior, aritmética exata e auditoria finita dos parâmetros.

## Estrutura de contagem

Uma subfamília geradora mínima de um conjunto de 91 elementos tem no máximo 90 membros. Se possui exatamente 90, cada gerador é um par e os 90 pares compartilham o único elemento restante; a configuração é uma estrela.

Com (q=g_2) e (a=\sum_{s=2}^{90}g_s), a estimativa é
\[
N_{91}\le g_{91}+\sum_{r=2}^{89}\binom ar+\binom q{90}.
\]
O termo excepcional \(\binom q{90}\) corresponde à escolha das 90 folhas da estrela.

## Déficit e limiar

\[
D_{91}\ge\binom m{91}-\sum_{r=2}^{89}(90-r)\binom mr.
\]
A comparação consecutiva:
\[
D_{91}-D_{90}=\binom m{91}-\binom m{90}-\sum_{r=2}^{89}\binom mr.
\]
O sinal é negativo em (m=269) e positivo em (m=270). A razão pela escala \(\binom m{91}\) é:
- (m=269): `-69636379176137975376530828454726512267075110551553751154296363100301/54405518785562804058749142610069314169439099951852663244485591879498160`.
- (m=270): `243899472402818459108437017444834454532025962491085257164407504021/25908189533366474442971817480643079505537749378508541402972948560960`.

Como as razões \(\binom mr/\binom m{91}\), para (r<91), decrescem com (m), a expressão normalizada é crescente. O primeiro limiar de melhoria é (m=270).

## Consequência universal

\[
\mu(G)\le\max\{2^m-D_{91},3\cdot2^{m-2}\},\qquad m\ge270.
\]

Limites superiores calculados:
- 270: `1897137586692395066111186250650719968490117704790078148316240425494618814704088584`
- 271: `3794275173800422881636101479745014084963239476064999719702976604001961923122947343`
- 272: `7588550348922672755506914356325897785292776878783902527570912303284119614086081654`
- 273: `15177100700856243044415200904738185291808421804490038307683055550410499509408567693`
- 274: `30354201407734281155633146193649150026062579702824543120448572988505519581289920036`

## Implementação e homologação

- Script: `scripts/analyze_stage583cz3ah7_151_91set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_151_91set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-151.yml`.
- CI run: [49979434650](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49979434650), `completed/success`.
- Job `audit-ah7-151`: sucesso; sete testes aprovados.
- Auditoria de parâmetros (m=6,7): 2.178 vetores.
- Artefato: `ah7151-91set-obstruction`, ID `17081792334`.
- SHA-256: `117c824e80043fd6f1abcdc158d4210b719225fe599edbd67e2534e612f106c6`.

## Escopo lógico

A etapa fornece um limite combinatório superior sob as hipóteses estruturais enunciadas. A CI certifica a implementação, os testes e a enumeração paramétrica finita; não estabelece atingibilidade, sharpness ou optimalidade.
