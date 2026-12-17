# Etapa 583-CZ.3-AH.7.271 — obstrução no nível dos conjuntos de 211 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D211(m) e D210(m), determinar o primeiro limiar positivo e registrar auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{211}(m)=D_{211}(m)-D_{210}(m)
=\binom{m}{211}-\binom{m}{210}-\sum_{r=2}^{209}\binom{m}{r}.
\]
\[
\frac{\Delta_{211}(m)}{\binom{m}{209}}
=\frac{m-209}{210}-\sum_{r=2}^{209}\frac{\binom{m}{r}}{\binom{m}{209}}.
\]

## Resultado exato
O primeiro limiar positivo é \(m=630\): a diferença é negativa para todo inteiro 211≤m≤629 e positiva em 630.

\[
\Delta_{211}(630)=422832670406926575281997098576230013281269799922878738307119468374420080567885841421800527101561905798404917862839120446124272798347599746236203654420055535868456237878639
\]
\[
D_{211}(630)=3396651107559730696029612103010632895738311362031548255758918191152499526819899992571094464247953192028291229645640404701426902669078721654905552301409683732167057967126040
\]
O limite condicional em 630 é
\[
\max\{2^{630}-D_{211}(630),3\cdot2^{628}\}=4455508415646675014807618038631960050936431361099288911467931331229462649718305819107180952982220515025235916195010096361053208558827796468741711900962503138309286247770262508148248861239784.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=630,...,645. O termo linear cresce estritamente e cada razão de binomiais inferiores decresce na faixa.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_271_211set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_271_211set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-271.yml`
- Certificado: `artifacts/ah7271-211set-obstruction.json`

Cinco testes cobrem a definição no bordo, identidade da diferença, limiar, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.
**Computacionalmente verificado:** sinais inteiros até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.
**Condicional:** μ(G)≤max{2^m−D211(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- CI principal: [50004144675](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50004144675) — sucesso; cinco testes aprovados; artefato 17093225648; SHA-256 do ZIP: `faa84fc3212f58e46882e8ecc1ff8c84ba9df03faba79dc7b3c67cd0ecc57469`.
- CI de validação: [50004133970](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50004133970) — sucesso; cinco testes aprovados; artefato 17093385326; SHA-256 do ZIP: `61c91df817ff1d07089decfca8b5c9af263d1c4ef3f784fa9287aefc56906fdf`.
- Homologação computacional restrita aos cálculos e testes descritos; não amplia o escopo lógico registrado acima.
