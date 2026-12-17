# Etapa 583-CZ.3-AH.7.279 — obstrução no nível dos conjuntos de 219 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D219(m) e D218(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{219}(m)=D_{219}(m)-D_{218}(m)
=\binom{m}{219}-\binom{m}{218}-\sum_{r=2}^{217}\binom{m}{r}.
\]
\[
\frac{\Delta_{219}(m)}{\binom{m}{218}}
=\frac{m-218}{219}-\sum_{r=2}^{217}\frac{\binom{m}{r}}{\binom{m}{218}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=654\): a diferença é negativa para todo inteiro 219≤m≤653 e positiva em 654.

\[
\Delta_{219}(654)=1727691252107176159748030017789658300761398111671973305637808044372485792778221379239601243799300526712364870436402177217096669091368845057407585425781448732749357552784250197583
\]
\[
D_{219}(654)=13875819628544508878602011195820785615844197456775067753248988085823212978836398432026523011735399771826647439072642091446992090362614543051241259045594021782211452861907186732984
\]
O limite condicional em 654 é
\[
\max\{2^{654}-D_{219}(654),3\cdot2^{652}\}
=74751027079122046448341135959249064188448644666939620286765292756486656586297982214689662521787414581946752588318370997551676299082373084716379512699714214209079421699124559159946357903861169533000.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=654,...,669. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce nessa faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_279_219set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_279_219set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-279.yml`
- Certificado: `artifacts/ah7279-219set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificável:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D219(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI inicial: [50007397199](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50007397199) — sucesso; cinco testes aprovados; artefato 17093842174; SHA-256 do ZIP: `2ddfc46b4d2917bcccf39bfccbde539f62494f606e60a4eca5a2c69397c881b4`.
- CI após registro do diário: [50007402190](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50007402190) — sucesso; cinco testes aprovados; artefato 17093173054; SHA-256 do ZIP: `31263a4d07e72c5b17f5a3c5bd1f6f9c9d8e22a884a73fe54c03db356e55d17c`.
- Homologação computacional restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.
