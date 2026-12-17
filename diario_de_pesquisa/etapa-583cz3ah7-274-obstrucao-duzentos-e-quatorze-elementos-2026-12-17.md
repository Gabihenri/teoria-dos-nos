# Etapa 583-CZ.3-AH.7.274 — obstrução no nível dos conjuntos de 214 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D214(m) e D213(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{214}(m)=D_{214}(m)-D_{213}(m)
=\binom{m}{214}-\binom{m}{213}-\sum_{r=2}^{212}\binom{m}{r}.
\]
\[
\frac{\Delta_{214}(m)}{\binom{m}{213}}
=\frac{m-212}{214}-\sum_{r=2}^{212}\frac{\binom{m}{r}}{\binom{m}{213}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=639\): a diferença é negativa para todo inteiro 214≤m≤638 e positiva em 639.

\[
\Delta_{214}(639)=127440826167619837345394580959118028846439254900913922954158560364111004515320447098872434048102062394290932206083738955034165323319926229890571990514043537416248707905884636
\]
\[
D_{214}(639)=1023661300879802366252429872662176931999538876277769768735435514282852859826799853460059536960628468763997615500264099348830705664901985436530791982746379545220478091452596457
\]
O limite condicional em 639 é
\[
\max\{2^{639}-D_{214}(639),3\cdot2^{637}\}=2281220308811097608296924501970343296194184380962103033290057382671867814868903178970103545831885846429261617826168734891346736860423619650295624994959121657595205354433752929820959004670705431.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=639,...,654. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce na faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_274_214set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_274_214set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-274.yml`
- Certificado: `artifacts/ah7274-214set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificável:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D214(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI corrigida: [50005526008](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50005526008) — sucesso; cinco testes aprovados; artefato 17093081818; SHA-256 do ZIP: `a20f8ec6d3670886eefefa4bb55645b84f9de835e34e72b31f6ecbc35d184f21`.
- Uma correção no terminador de linha do certificado JSON foi incorporada antes desta execução; o workflow final foi executado sobre o código corrigido.
- Homologação computacional limitada às verificações descritas; não demonstra extensão estrutural, optimalidade, atingibilidade ou novidade.
- CI final de registro: [50005601989](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50005601989) — sucesso; cinco testes aprovados; artefato 17092334195; SHA-256 do ZIP: `47832da5a4c44144d41418d785f1b6d31dd3e855ad6140d5c708bfe9493fdbc4`.
