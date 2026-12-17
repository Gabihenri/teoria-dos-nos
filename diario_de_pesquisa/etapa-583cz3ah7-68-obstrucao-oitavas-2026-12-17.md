# Etapa 583-CZ.3-AH.7.68 — obstrução no nível das oitavas

**Data:** 17/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; AUDITORIA PARAMÉTRICA ATÉ m=25 APROVADA; CI APROVADA (run 49941855970).

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x,y as quantidades de geradores distintos de tamanhos 2,3,4,5,6,7,8. Então q+t+u+v+w+x+y≤m.

## 2. Lema de subfamílias mínimas para oitavas

Seja A uma oitava gerada por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado possui um elemento privado, não contido em qualquer outro gerador selecionado; esses elementos são distintos.

A subfamília mínima tem no máximo sete membros. Se tivesse oito, os oito elementos de A seriam privados, deixando cada gerador com apenas um elemento disponível, contradição.

Se tem exatamente sete membros, há sete elementos privados e um elemento restante. Cada gerador deve conter seu privado e também o único elemento restante. Logo os sete geradores são pares que formam uma estrela.

Escrevendo s=q+t+u+v+w+x, o número de oitavas geráveis satisfaz:
\[
N_8\le y+\sum_{j=2}^{6}\binom{s}{j}+\binom q7.
\]
As subfamílias de tamanhos 2 a 6 são contadas entre os s geradores de tamanhos 2 a 7; o caso de sete geradores só pode ser a estrela de sete pares. O termo y conta geradores que já são oitavas.

## 3. Contagens dos níveis anteriores

\[
N_3\le t+\binom q2,
\]
\[
N_4\le u+\binom{q+t}{2}+\binom q3,
\]
\[
N_5\le v+\binom{q+t+u}{2}
+\binom{q+t+u}{3}+\binom q4,
\]
\[
N_6\le w+\sum_{j=2}^{4}\binom{q+t+u+v}{j}+\binom q5,
\]
\[
N_7\le x+\sum_{j=2}^{5}\binom{q+t+u+v+w}{j}+\binom q6.
\]

## 4. Déficit acumulado

Somando as ausências nos níveis 1 a 8 e usando q+t+u+v+w+x+y≤m:
\[
\boxed{
D\ge\binom m8-\binom m6
-2\binom m5-3\binom m4
-4\binom m3-5\binom m2.
}
\]
Justificativa do agrupamento: os limites de N3 a N8 geram, por ordem binomial, seis contribuições de pares, cinco de triplas, quatro de quadrúplas, três de quíntuplas, duas de sêxtuplas e uma de sétuplas. Subtraindo essas contagens dos níveis completos, restam coeficientes negativos 5,4,3,2,1,0 para os níveis 2 a 7. Os termos lineares não diminuem o déficit, pois a soma dos números de geradores dos tamanhos 2 a 8 é no máximo m.

## 5. Melhora em relação à etapa AH.7.67

O déficit anterior era:
\[
D_7=\binom m7-\binom m5-2\binom m4-3\binom m3-4\binom m2.
\]
A diferença é:
\[
D_8-D_7=\binom m8-\sum_{j=2}^{7}\binom mj.
\]
Para cada j<8, a razão \(\binom mj/\binom m8\) decresce com m, pois é uma constante dividida pelo produto \((m-j)(m-j-1)\cdots(m-7)\). Em m=21:
\[
\frac{\sum_{j=2}^{7}\binom{21}{j}}{\binom{21}{8}}
=\frac{99209}{101745}<1.
\]
Logo D8≥D7 para todo m≥21.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le
2^m-\binom m8+\binom m6
+2\binom m5+3\binom m4
+4\binom m3+5\binom m2,
\quad m\ge21.
}
\]

## 6. Limite universal e valores

Incluindo a classe com gerador unitário:
\[
\boxed{
\mu(G)\le\max\left\{
2^m-\binom m8+\binom m6+2\binom m5
+3\binom m4+4\binom m3+5\binom m2,
\;3\cdot2^{m-2}
\right\},\quad m\ge21.
\}
\]

| m | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|
| 21 | 2.012.949 | 1.572.864 | 2.012.949 |
| 22 | 4.031.075 | 3.145.728 | 4.031.075 |
| 23 | 8.101.453 | 6.291.456 | 8.101.453 |
| 24 | 16.302.703 | 12.582.912 | 16.302.703 |
| 25 | 32.804.867 | 25.165.824 | 32.804.867 |

São limites superiores, não máximos atingidos.

## 7. Auditoria e ressalvas

O script enumera todos os parâmetros inteiros q,t,u,v,w,x,y com soma ≤m, verificando a desigualdade de déficit. O workflow auditará até m=25; os testes cobrem a grade até m=11 e a comparação dos déficits até m=80.

Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores para m≥5.

## 8. Arquivos

- `scripts/analyze_stage583cz3ah7_68_octuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_68_octuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-68.yml`
- certificado: `artifacts/ah768-octuple-obstruction.json`

**CI:** run 49941855970 concluído com sucesso; testes e auditoria paramétrica até m=25 aprovados. Artifact `ah768-octuple-obstruction`, ID `17064108826`, SHA-256 `d041c3139a67648b505f48c01339c377ed22b9a43c1f12d12e13dc3627bcd226`.

**Conclusão:** a classificação das subfamílias mínimas de sete geradores produz uma obstrução no oitavo nível e melhora o déficit anterior a partir de m=21.
