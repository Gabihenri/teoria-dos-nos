# Etapa 583-CZ.3-AH.7.273 — obstrução no nível dos conjuntos de 213 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D213(m) e D212(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{213}(m)=D_{213}(m)-D_{212}(m)
=\binom{m}{213}-\binom{m}{212}-\sum_{r=2}^{211}\binom{m}{r}.
\]
\[
\frac{\Delta_{213}(m)}{\binom{m}{212}}
=\frac{m-211}{213}-\sum_{r=2}^{211}\frac{\binom{m}{r}}{\binom{m}{212}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=636\): a diferença é negativa para todo inteiro 213≤m≤635 e positiva em 636.

\[
\Delta_{213}(636)=19007082494891944798108844747587829662535080448592235686556352981576491512155972648585151942590723594088202396810092998336997990946293065819879839265225649137517929795410149
\]
\[
D_{213}(636)=152677344004118470641112188806641592618590163781884840049863553325633883427816642695732173176245184511014307856689717015690535598055975571555050308249378576155396415141896136
\]
O limite condicional em 636 é
\[
\max\{2^{636}-D_{213}(636),3\cdot2^{634}\}=285152538601387201012395881352149737164714592896393403042609368586819857900678783330985667279519069790432971172104465945903736188396247859200255734426662815210699358898137983224783221873516600.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=636,...,651. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce na faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_273_213set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_273_213set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-273.yml`
- Certificado: `artifacts/ah7273-213set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificado:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D213(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI principal: [50005062491](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50005062491) — sucesso; cinco testes aprovados; artefato 17093265993; SHA-256 do ZIP: `c5e2190038efe22d70442032a299ff9fda640e9cb3fb2dfe9589a560436c76da`.
- CI de validação: [50005056351](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50005056351) — sucesso; cinco testes aprovados; artefato 17092891717; SHA-256 do ZIP: `d2a2ba12177e30e258193a8adfd9012fbbe0fe6cb3f57ec6c5c3416d1f4f1367`.
- Homologação computacional restrita aos cálculos e testes descritos; não amplia o escopo lógico registrado acima.
- CI final de registro: [50005145667](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50005145667) — sucesso; cinco testes aprovados; artefato 17092781583; SHA-256 do ZIP: `dd335a513744f2ff97fbf2e22600020f16f8c5654c8c5d70c82ede6fc4e754e5`.
- CI de conferência final do registro: [50005213067](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50005213067) — sucesso; cinco testes aprovados; artefato 17092378622; SHA-256 do ZIP: `87282b8317f69f13ec8ebdb56fe5d080aa362f3c5785b5086f771a40185cf294`.
