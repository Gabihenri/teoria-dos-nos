# Etapa 583-CZ.3-AH.7.282 — obstrução no nível dos conjuntos de 222 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D222(m) e D221(m), determinar o primeiro limiar positivo e registrar uma auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{222}(m)=D_{222}(m)-D_{221}(m)
=\binom{m}{222}-\binom{m}{221}-\sum_{r=2}^{220}\binom{m}{r}.
\]
\[
\frac{\Delta_{222}(m)}{\binom{m}{221}}
=\frac{m-221}{222}-\sum_{r=2}^{220}\frac{\binom{m}{r}}{\binom{m}{221}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=663\): a diferença é negativa para todo inteiro 222≤m≤662 e positiva em 663.

\[
\Delta_{222}(663)=521087005235806660635466753326178519372890182225408438135985948233956871971391541558594450189288914447787763393481304035636559442067760141192127753096204546642790206221773110611800
\]
\[
D_{222}(663)=4184765479954195846408032140929204029386508438041107526490861140513481012506873014850708983989243571412623952607149164488547843667157440865355710502925860548938784013375007443083553
\]
O limite condicional em 663 é
\[
\max\{2^{663}-D_{222}(663),3\cdot2^{661}\}
=38272525864510487784470315780996113563921903660804123792749550551148895335357187653349111243812519248303608123238287062509077801328218605707098417100754882851928478038370052893446015098698390965100255.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=663,...,678.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_282_222set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_282_222set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-282.yml`
- Certificado: `artifacts/ah7282-222set-obstruction.json`

Cinco testes cobrem definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.  
**Computacionalmente verificável:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.  
**Condicional:** μ(G)≤max{2^m−D222(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.  
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI de integração: [50008624454](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50008624454) — sucesso; cinco testes aprovados; artefato 17094657562; SHA-256 do ZIP: `362fd4badd5c06474d5489174c13ebf0299ad6fc5d9bee7f1c6a1eb6e8a54b2b`.
- CI após a criação do diário: [50008631425](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50008631425) — sucesso; cinco testes aprovados; artefato 17093553855; SHA-256 do ZIP: `6bca968eb8181637a493d7c0d3de19d8f4296dcf774ee73cc776ffa281ca0c0c`.
- A conferência final de registro, disparada por esta atualização, será verificada e referenciada no índice mestre.
- Homologação computacional restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.
