# Etapa 583-CZ.3-AH.7.278 — obstrução no nível dos conjuntos de 218 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D218(m) e D217(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{218}(m)=D_{218}(m)-D_{217}(m)
=\binom{m}{218}-\binom{m}{217}-\sum_{r=2}^{216}\binom{m}{r}.
\]
\[
\frac{\Delta_{218}(m)}{\binom{m}{217}}
=\frac{m-217}{218}-\sum_{r=2}^{216}\frac{\binom{m}{r}}{\binom{m}{217}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=651\): a diferença é negativa para todo inteiro 218≤m≤650 e positiva em 651.

\[
\Delta_{218}(651)=257637693683182311067524798128943102136429246050418806145478618125696767658094991963295585158999953447249777010292280599286621786701044935348122265528764543952848575047863492268
\]
\[
D_{218}(651)=2069248743514118798629697488881361682729895477665245315573107866742374153287233774348351226248537834328118698644876889347135237442844161828452870607651974840345703702747413990497
\]
O limite condicional em 651 é
\[
\max\{2^{651}-D_{218}(651),3\cdot2^{649}\}
=9343878384890255805707870704960077834751634493963689055096290798992470226870263420821735284290742852398308223758183511844171768624500007673286212939946932829087214485437847777424022642973630542751.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=651,...,666. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce nessa faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_278_218set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_278_218set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-278.yml`
- Certificado: `artifacts/ah7278-218set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificável:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D218(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.
