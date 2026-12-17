# Etapa 583-CZ.3-AH.7.276 — obstrução no nível dos conjuntos de 216 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D216(m) e D215(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{216}(m)=D_{216}(m)-D_{215}(m)
=\binom{m}{216}-\binom{m}{215}-\sum_{r=2}^{214}\binom{m}{r}.
\]
\[
\frac{\Delta_{216}(m)}{\binom{m}{215}}
=\frac{m-215}{216}-\sum_{r=2}^{214}\frac{\binom{m}{r}}{\binom{m}{215}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=645\): a diferença é negativa para todo inteiro 216≤m≤644 e positiva em 645.

\[
\Delta_{216}(645)=5729721955242432148008688921066134328614086071262102021401837493306239303126012524670868990797000498635831881892691324682861654953798493302292710476974107087950012320161169990
\]
\[
D_{216}(645)=46021290459598902757621063377901043523903325240059143966117971075074645700989118910451644270324077890793264461765125391301188912837262696455651972576313099716839639130061045765
\]
O limite condicional em 645 é
\[
\max\{2^{645}-D_{216}(645),3\cdot2^{643}\}=145998099763910246950496200922810419638962248854052874254630835332717661384559705293114564261166765882464909636030943143148774089318888624642896249393848157568411857003215378685812335021830275067.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=645,...,660. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce nessa faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_276_216set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_276_216set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-276.yml`
- Certificado: `artifacts/ah7276-216set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificável:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D216(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI inicial: [50006330052](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50006330052) — sucesso; cinco testes aprovados; artefato 17093493418; SHA-256 do ZIP: `94c3b96951511990568904425553aca7ad4187031b84df77885935a23c6de060`.
- CI após registro do diário: [50006335304](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50006335304) — sucesso; cinco testes aprovados; artefato 17092889600; SHA-256 do ZIP: `30f7f8dc63887cc08c20f934a51afbd6a2e7449fb2807b7808fb6429506b1109`.
- Homologação computacional restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.
