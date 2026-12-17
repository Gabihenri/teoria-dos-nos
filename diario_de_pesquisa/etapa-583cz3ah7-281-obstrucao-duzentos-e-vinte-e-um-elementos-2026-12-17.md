# Etapa 583-CZ.3-AH.7.281 — obstrução no nível dos conjuntos de 221 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D221(m) e D220(m), determinar o primeiro limiar positivo e registrar uma auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{221}(m)=D_{221}(m)-D_{220}(m)
=\binom{m}{221}-\binom{m}{220}-\sum_{r=2}^{219}\binom{m}{r}.
\]
\[
\frac{\Delta_{221}(m)}{\binom{m}{220}}
=\frac{m-220}{221}-\sum_{r=2}^{219}\frac{\binom{m}{r}}{\binom{m}{220}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=660\): a diferença é negativa para todo inteiro 221≤m≤659 e positiva em 660.

\[
\Delta_{221}(660)=77699220351805707752968534658183238118283308336112476384760504706602051608126821554368289887200247062373792589954768453548493947475160312270933728627080041631976879425865574604053
\]
\[
D_{221}(660)=624004852080548295303140599557280056402216103616161725054072438107557102584820856443177339802490790849005586025853630772673276476685990258841311701371343101484341649548261696011640
\]
O limite condicional em 660 é
\[
\max\{2^{660}-D_{221}(660),3\cdot2^{658}\}
=4784065733063810972957880305538240380988101375659385921364791270032588632676933661125266929455103176451112298600950538391207133216067340501782506119303050205819211866290646078813758239460913105011336.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=660,...,675.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_281_221set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_281_221set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-281.yml`
- Certificado: `artifacts/ah7281-221set-obstruction.json`

Cinco testes cobrem definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.  
**Computacionalmente verificável:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.  
**Condicional:** μ(G)≤max{2^m−D221(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.  
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI inicial: [50008165438](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50008165438) — sucesso; cinco testes aprovados; artefato 17094451987; SHA-256 do ZIP: `f6e0f71469f30ac6fad203f368cc8d5c5d9add9725ea8c84b39c3257c374efa6`.
- CI após o primeiro registro do diário: [50008276721](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50008276721) — sucesso; cinco testes aprovados; artefato 17094850835; SHA-256 do ZIP: `07511edba806d54d6616cb98d8f09bb7fff504eab5dbb55b07fcab7a10d5085e`.
- A execução final de registro, disparada por esta atualização do diário, será conferida e referenciada no índice mestre.
- Homologação computacional restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.
