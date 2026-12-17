# Etapa 583-CZ.3-AH.7.65 — obstrução no nível das quíntuplas

**Data:** 16/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; AUDITORIA PARAMÉTRICA IMPLEMENTADA; CI PENDENTE.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Denotamos por q,t,u,v os números de geradores distintos de tamanhos 2,3,4,5, respectivamente. Então q+t+u+v≤m.

## 2. Lema sobre geradores mínimos de uma quíntupla

Seja A um conjunto de cinco elementos que é união de uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador dessa subfamília possui um elemento privado, isto é, um elemento que não pertence aos demais geradores selecionados. Esses elementos privados são distintos.

A subfamília mínima tem no máximo quatro membros: se tivesse cinco, cada gerador precisaria conter seu próprio elemento privado e nenhum dos outros quatro, sobrando nenhum elemento compartilhável que permitisse cardinalidade pelo menos dois.

Se tiver exatamente quatro membros, há quatro elementos privados e apenas um elemento restante. Cada gerador precisa conter seu privado e o quinto elemento comum; portanto, todos são pares e formam uma estrela de quatro arestas.

Assim, uma quíntupla gerável tem uma subfamília mínima geradora de tamanho 2, 3 ou 4; no caso de tamanho 4, são quatro geradores de tamanho 2. Com s=q+t+u geradores distintos de tamanhos 2,3,4:
\[
N_5\le \binom{s}{2}+\binom{s}{3}+\binom q4.
\]
O termo \(v\) contabiliza as quíntuplas que já são geradores.

## 3. Ausências nos níveis 1 a 5

As estimativas anteriores dão:
\[
N_3\le t+\binom q2,
\qquad
N_4\le u+\binom{q+t}{2}+\binom q3.
\]
E o novo lema dá:
\[
N_5\le v+\binom{q+t+u}{2}
+\binom{q+t+u}{3}+\binom q4.
\]

Somando as ausências nos níveis 1 a 5:
\[
\begin{aligned}
D\ge{}&
m+\binom m2-q
+\binom m3-t-\binom q2\\
&+\binom m4-u-\binom{q+t}{2}-\binom q3\\
&+\binom m5-v-\binom{q+t+u}{2}
-\binom{q+t+u}{3}-\binom q4.
\end{aligned}
\]
Como q+t+u+v≤m e cada função binomial é crescente no domínio inteiro não negativo, segue:
\[
\boxed{D\ge\binom m5-\binom m3-2\binom m2.}
\]

Para m≥12:
\[
\binom m5-\binom m3-2\binom m2
\ge\binom m4-\binom m2.
\]
Portanto o limite anterior de AH.7.64 é melhorado:
\[
\boxed{\mu(G)\le
2^m-\binom m5+\binom m3+2\binom m2,
\quad m\ge12}
\]
na classe sem geradores unitários.

## 4. Limite universal

Com a classe com gerador unitário:
\[
\boxed{\mu(G)\le
\max\left\{
2^m-\binom m5+\binom m3+2\binom m2,
\;3\cdot2^{m-2}
\right\},
\quad m\ge12.}
\]

| m | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|
| 12 | 3.656 | 3.072 | 3.656 |
| 13 | 7.347 | 6.144 | 7.347 |
| 14 | 14.928 | 12.288 | 14.928 |
| 15 | 30.430 | 24.576 | 30.430 |
| 16 | 61.968 | 49.152 | 61.968 |

São limites superiores, não valores extremizantes demonstrados.

## 5. Auditoria

O script enumera todos os parâmetros inteiros q,t,u,v não negativos com soma ≤m, verificando a desigualdade de ausências. O teste unitário cobre a grade até m=16; a rotina de auditoria do workflow será executada até m=30.

## 6. Ressalvas

A contagem das subfamílias mínimas é deliberadamente superior: famílias diferentes podem gerar a mesma quíntupla. Não há alegação de igualdade, optimalidade, nem de que ciclos sejam extremizadores para m≥5.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_65_quintuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_65_quintuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-65.yml`
- certificado: `artifacts/ah765-quintuple-obstruction.json`

**Conclusão:** a estrutura das subfamílias mínimas geradoras de quíntuplas fornece um novo déficit combinatório a partir de m=12.
