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
