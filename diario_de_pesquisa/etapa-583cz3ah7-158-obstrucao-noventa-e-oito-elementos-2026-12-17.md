# Etapa 583-CZ.3-AH.7.158 — obstrução no nível dos conjuntos de 98 elementos

**Data:** 17/12/2026  
**Estado:** CI 5 e CI 6 aprovadas após correção de serialização; verificação computacional homologada, sem alegação de optimalidade.

## Contagem geradora

Uma subfamília geradora mínima de um conjunto de 98 elementos possui no máximo 97 membros. No caso extremo de 97 geradores, a estrutura é a estrela de 97 pares, com um ponto comum e 97 folhas privadas.

Com (q=g_2) e (a=\sum_{s=2}^{97}g_s):
\[
N_{98}\le g_{98}+\sum_{r=2}^{96}\binom ar+\binom q{97}.
\]
A exceção da estrela é escolher 97 folhas entre os (q) pares.

## Déficit e limiar

\[
D_{98}\ge\binom m{98}-\sum_{r=2}^{96}(97-r)\binom mr.
\]
Comparação com AH.7.157:
\[
D_{98}-D_{97}=\binom m{98}-\binom m{97}-\sum_{r=2}^{96}\binom mr.
\]

A razão por \(\binom m{98}\) é negativa para (m=288,289,290) e positiva em (m=291). Para cada (r<98), \(\binom mr/\binom m{98}\) decresce com (m); logo a razão da diferença cresce estritamente. O primeiro limiar positivo é (m=291).

## Limite universal

\[
\mu(G)\le\max\{2^m-D_{98},3\cdot2^{m-2}\},\qquad m\ge291.
\]

Em (m=291), o limite calculado é:
\[
3978585889333649747054778572185101447231162467978892910060656271687706967711944161802663.
\]

## Auditoria computacional

- Script: `scripts/analyze_stage583cz3ah7_158_98set_obstruction.py`.
- Testes: `scripts/tests/test_stage583cz3ah7_158_98set_obstruction.py`.
- Workflow: `.github/workflows/verify-stage583cz3ah7-158.yml`.
- Auditoria finita: todos os parâmetros inteiros viáveis para (m=6,7), com 2.178 vetores.
- Mínimos esperados: -5.286 e -11.079; déficits-alvo: -5.343 e -11.199.

## Escopo lógico

A etapa estende a contagem estrutural e o limite superior para 98 elementos. A auditoria finita cobre somente (m=6,7); não demonstra atingibilidade, optimalidade ou novidade matemática. Estado final e certificado serão registrados após CI aprovada.

- Primeira CI: [run 49981775059](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49981775059), `completed/success`; sete testes aprovados, auditoria paramétrica aprovada e artefato `ah7158-98set-obstruction` (ID `17082807414`, digest SHA-256 `787758ce41fb80200babca52f14a0924a44145f1776223e3dd10a7c5a9ee5f34`).
- Correção posterior: serialização do certificado ajustada para terminar com newline real; esta revisão requer nova execução de CI antes da homologação definitiva.

- Revalidação final: [run 49982052425](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49982052425), `completed/success`; sete testes, auditoria paramétrica e upload do certificado aprovados. Artefato ID `17083571605`, SHA-256 `0e131207e69a9c0ffcca1d853e09d71f09fd94d04e861c631595ddbf5cd7f343`.
