# Etapa 583-CZ.3-AH.7.63 — obstrução no nível das triplas

**Data:** 16/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; AUDITORIA ARITMÉTICA PARAMÉTRICA IMPLEMENTADA; CI PENDENTE.

## 1. Configuração

Considere m geradores não unitários \(B_1,\ldots,B_m\) sobre um universo L com \(|L|=m\). Seja q o número de geradores distintos de cardinalidade 2 e t o número de geradores distintos de cardinalidade 3. Então \(q+t\le m\).

## 2. Contagem das triplas geráveis

Uma união igual a um conjunto de três elementos só pode ocorrer de duas maneiras:
1. um dos geradores já é exatamente essa tripla;
2. a união contém pelo menos dois geradores distintos de dois elementos, ambos contidos nessa tripla.

Cada par de geradores de dois elementos pode produzir no máximo uma tripla por união. Portanto:
\[
\#\{\text{triplas geráveis}\}\le t+\binom q2.
\]
Logo, o número de triplas ausentes é pelo menos
\[
\binom m3-t-\binom q2.
\]

Também:
- os m singletons estão ausentes;
- no máximo q pares são gerados, então pelo menos \(\binom m2-q\) pares estão ausentes.

Somando:
\[
\begin{aligned}
\#\{\text{subconjuntos ausentes de tamanhos 1,2,3}\}
&\ge m+\binom m2-q+\binom m3-t-\binom q2\\
&=\binom m3+(m-q-t)+\left(\binom m2-\binom q2\right)\\
&\ge\binom m3.
\end{aligned}
\]
A última desigualdade usa \(q+t\le m\) e \(q\le m\).

Assim, para m≥6:
\[
\boxed{\mu(G)\le 2^m-\binom m3}
\]
na classe sem geradores unitários.

## 3. Limite universal atualizado

Combinando com o limite da classe que contém gerador unitário:
\[
\boxed{\mu(G)\le
\max\left\{2^m-\binom m3,\;3\cdot2^{m-2}\right\},
\quad m\ge6.}
\]

Valores:
| m | limite sem unitários | limite com unitário | limite universal |
|---:|---:|---:|---:|
| 6 | 44 | 48 | 48 |
| 7 | 93 | 96 | 96 |
| 8 | 200 | 192 | 200 |
| 9 | 428 | 384 | 428 |
| 10 | 904 | 768 | 904 |
| 11 | 1.883 | 1.536 | 1.883 |
| 12 | 3.876 | 3.072 | 3.876 |

Comparado ao limite universal de AH.7.62, há melhora estrita para todos esses casos. A demonstração geral é válida para todo m≥6; os valores tabelados são avaliações da fórmula, não máximos atingidos.

## 4. Auditoria computacional

O script testa todos os parâmetros inteiros \((m,q,t)\) com \(4\le m\le30\), \(q,t\ge0\) e \(q+t\le m\), verificando a desigualdade de ausências. Isso audita a aritmética das expressões; a prova combinatória acima é independente da enumeração.

## 5. Limites e ressalvas

O limite é superior, não uma caracterização de igualdade. A estimativa \(t+\binom q2\) pode contar repetidamente a mesma tripla e, portanto, não é necessariamente atingível. Não se conclui que ciclos sejam extremizadores para m≥5, nem que os novos limites sejam ótimos.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_63_triple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_63_triple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-63.yml`
- certificado: `artifacts/ah763-triple-obstruction.json`

**Conclusão:** a contagem por níveis 1, 2 e 3 fornece um limite melhor para a classe sem geradores unitários, e um limite universal atualizado para m≥6.
