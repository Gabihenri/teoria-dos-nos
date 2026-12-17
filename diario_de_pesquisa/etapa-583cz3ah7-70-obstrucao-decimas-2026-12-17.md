# Etapa 583-CZ.3-AH.7.70 — obstrução no nível das décimas

**Data:** 17/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; AUDITORIA PARAMÉTRICA ATÉ m=14 APROVADA; CI APROVADA (run 49942591276).

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x,y,z,r as quantidades de geradores distintos de tamanhos 2,3,4,5,6,7,8,9,10. Então q+t+u+v+w+x+y+z+r≤m.

## 2. Lema de subfamílias mínimas para décimas

Seja A um subconjunto de dez elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado possui um elemento privado, não contido em qualquer outro gerador selecionado; esses elementos são distintos.

A subfamília mínima tem no máximo nove membros. Se tivesse dez, os dez elementos de A seriam privados, deixando cada gerador com apenas um elemento disponível, contradição.

Se tem exatamente nove membros, há nove elementos privados e um elemento restante. Cada gerador deve conter seu privado e também o único elemento restante. Logo os nove geradores são pares que formam uma estrela.

Escrevendo s=q+t+u+v+w+x+y+z, o número de décimas geráveis satisfaz:
\[
N_{10}\le r+\sum_{j=2}^{8}\binom{s}{j}+\binom q9.
\]
As subfamílias de tamanhos 2 a 8 são contadas entre os s geradores de tamanhos 2 a 9; o caso de nove geradores só pode ser a estrela de nove pares. O termo r conta geradores que já são décimas.

## 3. Contagens dos níveis anteriores

Para k=3,...,9, a regra uniforme é:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{q+g_3+\cdots+g_{k-1}}{j}+\binom q{k-1},
\]
onde g_k denota a quantidade de geradores de cardinalidade k. Em particular:
\[
N_3\le t+\binom q2,\quad
N_4\le u+\binom{q+t}{2}+\binom q3,
\]
e os níveis seguintes seguem a mesma regra, terminando em
\[
N_9\le y+\sum_{j=2}^{7}\binom{q+t+u+v+w+x}{j}+\binom q8.
\]

## 4. Déficit acumulado

Somando as ausências nos níveis 1 a 10 e usando q+t+u+v+w+x+y+z+r≤m:
\[
\boxed{
D_{10}\ge\binom m{10}-\binom m8-2\binom m7
-3\binom m6-4\binom m5-5\binom m4
-6\binom m3-7\binom m2.
}
\]
A contagem agrega oito contribuições de pares, sete de triplas, seis de quadrúplas, cinco de subconjuntos de cinco elementos, quatro de subconjuntos de seis elementos, três de sétuplas, duas de oitavas e uma de nonas. Após comparação com os níveis completos, restam os coeficientes 7,6,5,4,3,2,1,0 nos níveis 2 a 9. A parte linear é não negativa porque o total de geradores de tamanhos 2 a 10 é no máximo m.

## 5. Limiar exato em relação a AH.7.69

\[
D_9=\binom m9-\binom m7-2\binom m6-3\binom m5
-4\binom m4-5\binom m3-6\binom m2.
\]
Logo:
\[
D_{10}-D_9=\binom m{10}-\sum_{j=2}^{9}\binom mj.
\]
Em m=26:
\[
\frac{\sum_{j=2}^{9}\binom{26}{j}}{\binom{26}{10}}
=\frac{7914}{7429}>1.
\]
Em m=27:
\[
\frac{\sum_{j=2}^{9}\binom{27}{j}}{\binom{27}{10}}
=\frac{11056}{11385}<1.
\]
Para cada j<10, a razão \(\binom mj/\binom m{10}\) decresce com m, pois o denominador relativo contém fatores crescentes. Portanto, m=27 é o primeiro limiar de melhora.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le 2^m-\binom m{10}+\binom m8+2\binom m7
+3\binom m6+4\binom m5+5\binom m4
+6\binom m3+7\binom m2,\quad m\ge27.
}
\]

## 6. Limite universal e valores

Com geradores unitários, permanece o limite \(3\cdot2^{m-2}\). Assim:
\[
\boxed{\mu(G)\le\max\{2^m-D_{10},3\cdot2^{m-2}\},\quad m\ge27.}
\]

| m | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|
| 27 | 131.096.285 | 100.663.296 | 131.096.285 |
| 28 | 262.436.548 | 201.326.592 | 262.436.548 |
| 29 | 526.298.208 | 402.653.184 | 526.298.208 |
| 30 | 1.056.137.113 | 805.306.368 | 1.056.137.113 |
| 31 | 2.119.355.395 | 1.610.612.736 | 2.119.355.395 |

São limites superiores, não máximos atingidos.

## 7. Auditoria e ressalvas

O script enumera os parâmetros inteiros q,t,u,v,w,x,y,z,r com soma ≤m. O workflow audita até m=14 (817.190 vetores no último valor); os testes cobrem grades até m=11 e o limiar 26/27, além da monotonicidade até m=80.

Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores.

## 8. Arquivos

- `scripts/analyze_stage583cz3ah7_70_decuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_70_decuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-70.yml`
- certificado: `artifacts/ah770-decuple-obstruction.json`

**CI:** run 49942591276 concluído com sucesso; testes unitários e auditoria exaustiva dos parâmetros inteiros até m=14 aprovados. Foram auditados 1.868.878 vetores de parâmetros no total (incluindo m=10,...,14). Artifact `ah770-decuple-obstruction`, ID `17065576305`, SHA-256 `7016626b9f4ad92cf5a115eb43617f5a46d1e35b6a90b830248e8ebb49402618`.

**Conclusão:** a estrutura da estrela de nove pares produz uma obstrução no décimo nível e melhora AH.7.69 exatamente a partir de m=27.
