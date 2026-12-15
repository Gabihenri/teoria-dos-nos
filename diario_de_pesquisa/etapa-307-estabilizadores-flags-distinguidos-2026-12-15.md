# Etapa 307 — Estabilizadores de flags distinguidos — 15/12/2026

## Objetivo
Calcular os estabilizadores da ação de D₈ nos 144 flags baricêntricos da cúspide knot-strand e determinar se uma marcação pontual pode impedir a conjugação entre r e r⁻¹.

## Conjugadores
Na ação de D₈, os elementos que satisfazem h r h⁻¹ = r⁻¹ são exatamente os índices canônicos:
\[
\{2,3,4,5,6,7\}.
\]
Há seis conjugadores; portanto, não basta fixar apenas a reflexão s como conjugador escolhido na Etapa 306.

## Órbitas e estabilizadores
A enumeração exaustiva dos 144 flags produziu:
- 18 órbitas, todas de tamanho 8;
- estabilizador trivial para cada um dos 144 flags;
- distribuição dos tamanhos dos estabilizadores: 144 flags com ordem 1.

Assim, a ação de D₈ no conjunto de flags é livre. Em particular, para qualquer flag distinguido f:
\[
\operatorname{Stab}_{D_8}(f)=\{1\}.
\]
Nenhum dos seis conjugadores de r para r⁻¹ preserva f. A conclusão vale para todos os 144 flags, não apenas para um exemplo.

Exemplo de flag:
\[
f=(v_0,e_{02},T_{0,1}),
\]
com estabilizador trivial (índices canônicos: [0]).

## Consequência
Como estrutura combinatória apontada (toro triangulado mais um flag distinguido), o objeto não possui automorfismos não triviais provenientes do D₈ considerado. A conjugação entre r e r⁻¹ deixa de ser permitida na categoria de estruturas que devem preservar o flag escolhido.

Isso resolve a questão combinatória da marcação pontual, mas não a questão topológica original. O flag é uma marcação combinatória no toro da cúspide; não foi identificado com um ponto-base, arco, meridiano ou longitude geometricamente especificado no complemento do enlace. Portanto, ainda não se pode afirmar que esta marcação corresponde à marcação periférica de Meilhan ou que distingue classes de isotopia ambiente.

## Auditoria e CI
A primeira execução falhou apenas na serialização: o vértice de um flag é um inteiro, não uma sequência. A representação foi corrigida e o workflow foi repetido.

CI [49476121913](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49476121913) success; o log confirma:
- conjugadores [2,3,4,5,6,7];
- 18 órbitas de tamanho 8;
- 144 estabilizadores triviais;
- 144 flags sem conjugador no estabilizador;
- Etapa 307 PASS.

Verificador: `scripts/borromean_semisimplicial_pointed_flag_stabilizers.py`.

## Limites
O resultado é exato para a ação combinatória do grupo de automorfismos simpliciais já enumerado. Não prova que todo automorfismo topológico ou hiperbólico esteja no grupo calculado; não fornece realização geométrica da marcação; não identifica o flag com meridianos nomeados.

## Próxima etapa
Etapa 308: determinar quais marcações periféricas genuinamente topológicas podem ser extraídas dos dados do link e do toro cuspídeo — em particular, distinguir (i) ponto-base no toro, (ii) flag combinatório, (iii) base de H₁ e (iv) par meridiano–longitude. Construir mapas de transporte entre essas estruturas somente quando houver dados explícitos de colagem e orientação.
