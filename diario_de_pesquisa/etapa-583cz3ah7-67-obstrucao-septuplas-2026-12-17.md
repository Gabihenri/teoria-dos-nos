# Etapa 583-CZ.3-AH.7.67 — obstrução no nível das sétuplas

**Data:** 17/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; AUDITORIA PARAMÉTRICA EXECUTADA; CI APROVADA (run 49941555592).

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x as quantidades de geradores distintos de tamanhos 2,3,4,5,6,7. Então q+t+u+v+w+x≤m.

## 2. Lema de subfamílias mínimas para sétuplas

Seja A uma sétupla gerada por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado possui um elemento privado, não contido em qualquer outro gerador selecionado; esses elementos são distintos.

A subfamília mínima tem no máximo seis membros. Se tivesse sete, os sete elementos de A seriam privados, deixando cada gerador com apenas um elemento disponível, contradição.

Se tem exatamente seis membros, há seis elementos privados e um elemento restante. Cada gerador deve conter seu privado e também o único elemento restante. Logo os seis geradores são pares que formam uma estrela.

Escrevendo s=q+t+u+v+w, o número de sétuplas geráveis satisfaz:
\[
N_7\le x+\binom{s}{2}+\binom{s}{3}
+\binom{s}{4}+\binom{s}{5}+\binom q6.
\]
As subfamílias de tamanhos 2 a 5 são contadas entre os s geradores de tamanhos 2 a 6; o caso de seis geradores só pode ser a estrela de seis pares. O termo x conta geradores que já são sétuplas.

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
N_6\le w+\binom{q+t+u+v}{2}
+\binom{q+t+u+v}{3}
+\binom{q+t+u+v}{4}+\binom q5.
\]

## 4. Déficit acumulado

Somando as ausências nos níveis 1 a 7 e usando q+t+u+v+w+x≤m:
\[
\boxed{
D\ge\binom m7-\binom m5
-2\binom m4-3\binom m3-4\binom m2.
}
\]
A contagem superior em cada nível pode sobrepor representações; isso só torna o limite mais conservador. A desigualdade segue agrupando as parcelas binomiais por ordem: há cinco contribuições de pares, quatro de triplas, três de quadrúplas, duas de quíntuplas e uma de sêxtuplas. Após compará-las com os termos positivos \(\binom m2,\ldots,\binom m6\), restam os coeficientes negativos 4,3,2,1,0, respectivamente. Os termos lineares têm soma não negativa pela restrição sobre a quantidade total de geradores.

## 5. Melhora em relação à etapa AH.7.66

O déficit anterior era:
\[
D_6=\binom m6-\binom m4-2\binom m3-3\binom m2.
\]
A diferença é:
\[
D_7-D_6=
\binom m7-\binom m6-\binom m5
-\binom m4-\binom m3-\binom m2.
\]
Essa diferença é não negativa para m≥18: dividindo por \(\binom m7\), basta observar que \(\sum_{k=2}^{6}\binom mk/\binom m7\) é decrescente em m, pois cada razão o é; em m=18 a soma vale \(47/48<1\). Portanto, na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le
2^m-\binom m7+\binom m5
+2\binom m4+3\binom m3+4\binom m2,
\quad m\ge18.
}
\]

## 6. Limite universal e valores

Incluindo a classe com gerador unitário:
\[
\boxed{
\mu(G)\le\max\left\{
2^m-\binom m7+\binom m5+2\binom m4
+3\binom m3+4\binom m2,
\;3\cdot2^{m-2}
\right\},\quad m\ge18.
}
\]

| m | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|
| 18 | 248.068 | 196.608 | 248.068 |
| 19 | 496.871 | 393.216 | 496.871 |
| 20 | 1.000.430 | 786.432 | 1.000.430 |
| 21 | 2.018.021 | 1.572.864 | 2.018.021 |
| 22 | 4.070.268 | 3.145.728 | 4.070.268 |

São limites superiores, não máximos atingidos.

## 7. Auditoria e ressalvas

O script enumera todos os parâmetros inteiros q,t,u,v,w,x com soma ≤m, verificando a desigualdade de déficit. O workflow executou a auditoria até m=25; os testes cobriram a grade até m=12 e a comparação dos déficits até m=80. A execução GitHub Actions 49941555592 terminou com conclusão success: testes, auditoria paramétrica e publicação do certificado aprovados. Artifact 17065445818; SHA-256 `fbf054c0aaf2eab132623b118903813016a122458621a4ea94ee673c55505ba6`.

Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores para m≥5.

## 8. Arquivos

- `scripts/analyze_stage583cz3ah7_67_septuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_67_septuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-67.yml`
- certificado: `artifacts/ah767-septuple-obstruction.json`

**Conclusão:** a classificação das subfamílias mínimas de seis geradores produz uma obstrução no sétimo nível e melhora o déficit anterior a partir de m=18.
