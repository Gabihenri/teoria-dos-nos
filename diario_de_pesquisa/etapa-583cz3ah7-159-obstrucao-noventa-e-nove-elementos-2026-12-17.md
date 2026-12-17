# Etapa 583-CZ.3-AH.7.159 — obstrução no nível dos conjuntos de 99 elementos

**Data:** 17/12/2026  
**Estado:** EM VERIFICAÇÃO — derivação e testes submetidos à CI; homologação depende de execução aprovada.

## Contagem geradora

Uma subfamília geradora mínima de um conjunto de 99 elementos possui no máximo 98 membros. No caso extremo de 98 geradores, a estrutura é a estrela de 98 pares, com um ponto comum e 98 folhas privadas.

Com (q=g_2) e (a=\sum_{s=2}^{98}g_s):
\[
N_{99}\le g_{99}+\sum_{r=2}^{97}\binom ar+\binom q{98}.
\]
A exceção da estrela é escolher 98 folhas entre os (q) pares.

## Déficit e limiar

\[
D_{99}\ge\binom m{99}-\sum_{r=2}^{97}(98-r)\binom mr.
\]
Comparação com AH.7.158:
\[
D_{99}-D_{98}=\binom m{99}-\binom m{98}-\sum_{r=2}^{97}\binom mr.
\]

A diferença é negativa para (m=291,292,293) e positiva em (m=294). Dividindo por \(\binom m{99}\), cada termo \(\binom mr/\binom m{99}\), para (r<99), decresce estritamente com (m). Assim, a razão da diferença cresce estritamente e (m=294) é o primeiro limiar positivo.

## Limite universal

\[
\mu(G)\le\max\{2^m-D_{99},3\cdot2^{m-2}\},\qquad m\ge294.
\]
Em (m=294), o limite é:
\[
31828687117282105145629159406170249417995431507306648223974111909650179064299992781846024.
\]

## Auditoria computacional

- Script: `scripts/analyze_stage583cz3ah7_159_99set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_159_99set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-159.yml`.
- Auditoria finita: todos os parâmetros inteiros viáveis para (m=6,7), totalizando 2.178 vetores.
- Mínimos esperados: -5.343 e -11.199; déficits-alvo: -5.400 e -11.319.

## Escopo lógico

A etapa estende a contagem estrutural e o limite superior para 99 elementos. A auditoria finita cobre somente (m=6,7); não demonstra atingibilidade, optimalidade ou novidade matemática. A conclusão depende também da validade do lema estrutural de famílias geradoras e da separação do caso singleton, herdados da cadeia anterior; esta CI verifica a implementação e os casos finitos, não substitui a prova desses lemas.
