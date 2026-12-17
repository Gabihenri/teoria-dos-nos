# Etapa 583-CZ.3-AH.7.272 — obstrução no nível dos conjuntos de 212 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D212(m) e D211(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{212}(m)=D_{212}(m)-D_{211}(m)
=\binom{m}{212}-\binom{m}{211}-\sum_{r=2}^{210}\binom{m}{r}.
\]
\[
\frac{\Delta_{212}(m)}{\binom{m}{211}}
=\frac{m-210}{212}-\sum_{r=2}^{210}\frac{\binom{m}{r}}{\binom{m}{211}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=633\): a diferença é negativa para todo inteiro 212≤m≤632 e positiva em 633.

\[
\Delta_{212}(633)=2834884740852624950985260514414878387259788025168625396905176396682060749904642190585400692198078380697276666514613298125158426859040520397600722001743218109282343765036698
\]
\[
D_{212}(633)=22772258643658664845320642212065153994438068923575045598150857075689572887844832377333147987423339949614635628525194876175115428466633004573156290529824535228331463437064889
\]
O limite condicional em 633 é
\[
\max\{2^{633}-D_{212}(633),3\cdot2^{631}\}=35644067325173400122861894525874861130407705500814220463211872622513041645666935006387870950572131683437495056120366357500119877110550733186233488093696793772562417863615034694190991189861703.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=633,...,648. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce na faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_272_212set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_272_212set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-272.yml`
- Certificado: `artifacts/ah7272-212set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificado:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D212(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI principal: [50004565902](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50004565902) — sucesso; cinco testes aprovados; artefato 17093136466; SHA-256 do ZIP: `d3c078a3edad53e2aed4b6462f83b969df86ca4fb470c722bc47d6ea3ca4c3d0`.
- CI de validação: [50004573744](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50004573744) — sucesso; cinco testes aprovados; artefato 17093131447; SHA-256 do ZIP: `5bb6b763ebd19839a787e4dc950ff6a74d4d6422c119ea363d3c153414282163`.
- Homologação computacional restrita aos cálculos e testes descritos; não amplia o escopo lógico registrado acima.
- CI final de registro: [50004678829](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50004678829) — sucesso; cinco testes aprovados; artefato final 17092477289; SHA-256 do ZIP: `54fb13c7a3ec1cd47fe06158ec1bfc011afbccfbd1547a7e91dd7926d5a1912a`.
