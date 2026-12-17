# Etapa 583-CZ.3-AH.7.283 — obstrução no nível dos conjuntos de 223 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D223(m) e D222(m), determinar o primeiro limiar positivo e registrar uma auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{223}(m)=D_{223}(m)-D_{222}(m)
=\binom{m}{223}-\binom{m}{222}-\sum_{r=2}^{221}\binom{m}{r}.
\]
\[
\frac{\Delta_{223}(m)}{\binom{m}{222}}
=\frac{m-222}{223}-\sum_{r=2}^{221}\frac{\binom{m}{r}}{\binom{m}{222}}.
\]

## Resultado exato
O primeiro limiar positivo é m=666: a diferença é negativa para todo inteiro 223≤m≤665 e positiva em 666. A verificação é feita por inteiros exatos, sem ponto flutuante.

\[
\Delta_{223}(666)=3494748259676163398272509084985172117885373235139920040431633595242731372602181709108737773290491536756239623470950057129660842148703363336477778014022532802727785560749074502361755
\]
\[
D_{223}(666)=28065092091900072300370999170669683792895408461355277647784341935183721604187801259667204404159462072263888325720241718667029912329624954282988806696137218172086390823067459188626640
\]
O limite condicional em 666 é
\[
\max\{2^{666}-D_{223}(666),3\cdot2^{664}\}
=306180206916083902281175557995702402982268487243196938784193063452164745247000048415717016446367336845567332453660782999109725705762700442898140173813673635455284701634230089366992002073519728076843824.
\]

A monotonicidade normalizada foi auditada por produtos cruzados inteiros em m=666,...,681.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_283_223set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_283_223set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-283.yml`
- Certificado: `artifacts/ah7283-223set-obstruction.json`

Cinco testes cobrem definição no bordo, identidade da diferença, limiar exaustivo, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.  
**Computacionalmente verificável:** sinais inteiros no intervalo finito até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.  
**Condicional:** μ(G)≤max{2^m−D223(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.  
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI

- [CI final corrigida](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50009044152) — sucesso; cinco testes aprovados; geração do certificado e upload concluídos.
- Artefato: [17093798824](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50009044152) — `ah7283-223set-obstruction`; SHA-256 do ZIP: `d135e57118d7a90eebfe8694a0b72d210c723a15355fa6b5d9adc541a0872e75`.
- Commit auditado pela execução: `07bf1a0e596907d743403feecef495d9791b7cb3`.

Homologação computacional restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.
