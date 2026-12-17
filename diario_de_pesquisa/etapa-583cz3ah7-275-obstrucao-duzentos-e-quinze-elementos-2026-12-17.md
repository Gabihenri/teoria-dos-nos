# Etapa 583-CZ.3-AH.7.275 — obstrução no nível dos conjuntos de 215 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D215(m) e D214(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{215}(m)=D_{215}(m)-D_{214}(m)
=\binom{m}{215}-\binom{m}{214}-\sum_{r=2}^{213}\binom{m}{r}.
\]
\[
\frac{\Delta_{215}(m)}{\binom{m}{214}}
=\frac{m-214}{215}-\sum_{r=2}^{213}\frac{\binom{m}{r}}{\binom{m}{214}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=642\): a diferença é negativa para todo inteiro 215≤m≤641 e positiva em 642.

\[
\Delta_{215}(642)=854505073782116299862181882430212852148961735158358590769533654553132144371814111389862980599308700143248787000013242053296741246733919322170706676365680980168168184158971411
\]
\[
D_{215}(642)=6863585628919044144204743526186587792393237297104881701167963426376958015652722360348545183065198271771517410215503645651729173124045278473658294543225713578472222811065650384
\]
O limite condicional em 642 é
\[
\max\{2^{642}-D_{215}(642),3\cdot2^{640}\}=18249762470488780867701100793882121155368170502807651929923532774492218967666746119646693229616763238766024055229179357471237408669998106341281472154843578279349684154215346221859273957920764720.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=642,...,657. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce nessa faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_275_215set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_275_215set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-275.yml`
- Certificado: `artifacts/ah7275-215set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificável:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D215(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI inicial: [50005902759](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50005902759) — sucesso; cinco testes aprovados; artefato 17093046965; SHA-256 do ZIP: `22b516b1745e8b2312265b7199c23be2c8e665407e202a3d3d0349197ed8d563`.
- CI após registro do diário: [50005908993](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50005908993) — sucesso; cinco testes aprovados; artefato 17093935691; SHA-256 do ZIP: `28814b8dab22f79da70abba73b4bb80940311d6c77d4dfcf98fdcb1177fc7f87`.
- Homologação computacional restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.
