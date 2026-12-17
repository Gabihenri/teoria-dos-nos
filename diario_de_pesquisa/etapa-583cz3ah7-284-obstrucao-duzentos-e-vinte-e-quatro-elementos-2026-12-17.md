# Etapa 583-CZ.3-AH.7.284 — obstrução no nível dos conjuntos de 224 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D224(m) e D223(m), determinar o primeiro limiar positivo e registrar uma auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{224}(m)=D_{224}(m)-D_{223}(m)
=\binom{m}{224}-\binom{m}{223}-\sum_{r=2}^{222}\binom{m}{r}.
\]
\[
\frac{\Delta_{224}(m)}{\binom{m}{223}}
=\frac{m-447}{224}-\sum_{r=2}^{222}\frac{\binom{m}{r}}{\binom{m}{223}}.
\]

## Resultado exato
O primeiro limiar positivo é m=669: a diferença é negativa para todo inteiro 224≤m≤668 e positiva em 669. A verificação usa inteiros exatos, sem ponto flutuante.

\[
\Delta_{224}(669)=23438700020351841159019906406269848559834109846641091407505511006938209000554487795530124491325179533239546060264015211186826684852888447405667171500890382859927365437913752032707374
\]
\[
D_{224}(669)=188223525121291496098307074498720846609255251612108616452939689794051482080598429811246824756371574453848235747321012333071488407383932419990589529343565063841106666915532659265428245
\]
O limite condicional em 669 é
\[
\max\{2^{669}-D_{224}(669),3\cdot2^{667}\}
=2449441655328671218285701675579528306162808816812212134007452523696051566705335433013154422323842675030629470106190386117140676504542524959449872281762456297915598537299373396471520476257164838858335467.
\]

Correção algébrica: a normalização correta inclui o termo -1 proveniente de -C(m,223), portanto o primeiro termo é (m-447)/224, não (m-223)/224. A monotonicidade permanece válida. A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=669,...,684. A justificativa geral decorre da decomposição normalizada: o termo linear cresce e cada razão binomial de ordem inferior diminui.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_284_224set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_284_224set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-284.yml`
- Certificado: `artifacts/ah7284-224set-obstruction.json`

Cinco testes cobrem definição no bordo, identidade da diferença, limiar exaustivo, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.  
**Computacionalmente verificável:** sinais inteiros no intervalo finito até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.  
**Condicional:** μ(G)≤max{2^m−D224(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.  
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- [CI de integração](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50009323744) — sucesso; cinco testes aprovados; certificado gerado e enviado.
- [CI final de registro](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50009329849) — sucesso; cinco testes aprovados; certificado gerado e enviado.
- Artefato final: [17094932872](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50009329849) — `ah7284-224set-obstruction`; SHA-256 do ZIP: `ee1159adc296ad2fa4c4bb05094b0407d93eb1b087286329e0ec952a086d0cae`.
- Commit auditado pela CI final: `6d3a4b511e6f2025a2aa878254c12b5038f6f597`.

Homologação computacional restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.

## CI de correção da normalização
- [Execução final](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50010044494) — sucesso; cinco testes, incluindo a identidade normalizada corrigida.
- Artefato: `ah7284-224set-obstruction` (ID `17094049757`); digest SHA-256: `cde8f0271db4e0a81ea02e816d5e28fe83f700a08bed15e6b75eec4999be312c`.
- Commit de teste/correção: `52f4cc22955d86836da039832d2d7650ab230afd`.
