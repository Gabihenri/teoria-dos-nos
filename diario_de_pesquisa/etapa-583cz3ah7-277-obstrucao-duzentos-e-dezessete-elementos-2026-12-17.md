# Etapa 583-CZ.3-AH.7.277 — obstrução no nível dos conjuntos de 217 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D217(m) e D216(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{217}(m)=D_{217}(m)-D_{216}(m)
=\binom{m}{217}-\binom{m}{216}-\sum_{r=2}^{215}\binom{m}{r}.
\]
\[
\frac{\Delta_{217}(m)}{\binom{m}{216}}
=\frac{m-216}{217}-\sum_{r=2}^{215}\frac{\binom{m}{r}}{\binom{m}{216}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=648\): a diferença é negativa para todo inteiro 217≤m≤647 e positiva em 648.

\[
\Delta_{217}(648)=38420690916775679442973109637713525179354929733312560860830202923715887861827175074751499748068366742415696136632149282712362815383768523882527701647418641289260038054796765001
\]
\[
D_{217}(648)=308588244787879228614158348139667268378255907162903051916545051010855221189028027915876392655344858710178714101147754063989122818906106992345545017720268630521936074588125928720
\]
O limite condicional em 648 é
\[
\max\{2^{648}-D_{217}(648),3\cdot2^{646}\}
=1167984798111281975663551686271395350558508149715964073850017377419311390888876359934658458508219050427456038595495309561357594307524358063563558478942779839846965618915959196699279718627004637936.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=648,...,663. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce nessa faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_277_217set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_277_217set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-277.yml`
- Certificado: `artifacts/ah7277-217set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificável:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D217(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI inicial: [50006648547](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50006648547) — sucesso; cinco testes aprovados; artefato 17094540534; SHA-256 do ZIP: `649e4fac3ec6f8d494c39c34e1fc5e0c8b70f9132fb7fd8e3f381eed98926451`.
- CI após registro do diário: [50006655116](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50006655116) — sucesso; cinco testes aprovados; artefato 17094120865; SHA-256 do ZIP: `e2c213740a11c1be60897a3da014d7e0f13f1d79d1f167190568af189ae16d6f`.
- Homologação computacional restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.
