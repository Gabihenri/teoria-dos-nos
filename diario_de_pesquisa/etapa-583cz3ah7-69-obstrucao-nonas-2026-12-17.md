# Etapa 583-CZ.3-AH.7.69 — obstrução no nível das nonas

**Data:** 17/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; AUDITORIA PARAMÉTRICA ATÉ m=16 APROVADA; CI APROVADA (run 49942112211).

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x,y,z as quantidades de geradores distintos de tamanhos 2,3,4,5,6,7,8,9. Então q+t+u+v+w+x+y+z≤m.

## 2. Lema de subfamílias mínimas para nonas

Seja A uma nona gerada por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado possui um elemento privado, não contido em qualquer outro gerador selecionado; esses elementos são distintos.

A subfamília mínima tem no máximo oito membros. Se tivesse nove, os nove elementos de A seriam privados, deixando cada gerador com apenas um elemento disponível, contradição.

Se tem exatamente oito membros, há oito elementos privados e um elemento restante. Cada gerador deve conter seu privado e também o único elemento restante. Logo os oito geradores são pares que formam uma estrela.

Escrevendo s=q+t+u+v+w+x+y, o número de nonas geráveis satisfaz:
\[
N_9\le z+\sum_{j=2}^{7}\binom{s}{j}+\binom q8.
\]
As subfamílias de tamanhos 2 a 7 são contadas entre os s geradores de tamanhos 2 a 8; o caso de oito geradores só pode ser a estrela de oito pares. O termo z conta geradores que já são nonas.

## 3. Contagens dos níveis anteriores

\[
N_3\le t+\binom q2,
\quad
N_4\le u+\binom{q+t}{2}+\binom q3,
\]
\[
N_5\le v+\sum_{j=2}^{3}\binom{q+t+u}{j}+\binom q4,
\]
\[
N_6\le w+\sum_{j=2}^{4}\binom{q+t+u+v}{j}+\binom q5,
\]
\[
N_7\le x+\sum_{j=2}^{5}\binom{q+t+u+v+w}{j}+\binom q6,
\]
\[
N_8\le y+\sum_{j=2}^{6}\binom{q+t+u+v+w+x}{j}+\binom q7.
\]

## 4. Déficit acumulado

Somando as ausências nos níveis 1 a 9 e usando q+t+u+v+w+x+y+z≤m:
\[
\boxed{
D_9\ge\binom m9-\binom m7-2\binom m6
-3\binom m5-4\binom m4
-5\binom m3-6\binom m2.
}
\]
A verificação algébrica agrupa sete contribuições de pares, seis de triplas, cinco de quadrúplas, quatro de quíntuplas, três de sêxtuplas, duas de sétuplas e uma de oitavas. Após comparação com os níveis completos, restam os coeficientes 6,5,4,3,2,1,0 nos níveis 2 a 8. Os termos lineares são não negativos por causa da soma dos números de geradores, limitada por m.

## 5. Limiar exato em relação a AH.7.68

\[
D_8=\binom m8-\binom m6-2\binom m5-3\binom m4
-4\binom m3-5\binom m2.
\]
Logo:
\[
D_9-D_8=\binom m9-\sum_{j=2}^{8}\binom mj.
\]
Em m=23, a diferença é -63.756. Em m=24:
\[
\frac{\sum_{j=2}^{8}\binom{24}{j}}{\binom{24}{9}}
=\frac{55287}{56848}<1.
\]
Para j<9, a razão \(\binom mj/\binom m9\) decresce com m, pois o denominador relativo contém fatores crescentes \((m-j+1)\cdots(m-8)\). Portanto, m=24 é o primeiro limiar de melhora.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le 2^m-\binom m9+\binom m7+2\binom m6
+3\binom m5+4\binom m4+5\binom m3+6\binom m2,
\quad m\ge24.
}
\]

## 6. Limite universal e valores

Com geradores unitários, permanece o limite \(3\cdot2^{m-2}\). Assim:
\[
\boxed{\mu(G)\le\max\{2^m-D_9,3\cdot2^{m-2}\},\quad m\ge24.}
\]

| m | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|
| 24 | 16.266.800 | 12.582.912 | 16.266.800 |
| 25 | 32.569.647 | 25.165.824 | 32.569.647 |
| 26 | 65.374.664 | 50.331.648 | 65.374.664 |
| 27 | 131.340.074 | 100.663.296 | 131.340.074 |
| 28 | 263.861.464 | 201.326.592 | 263.861.464 |

São limites superiores, não máximos atingidos.

## 7. Auditoria e ressalvas

O script enumera todos os parâmetros inteiros q,t,u,v,w,x,y,z com soma ≤m, verificando a desigualdade de déficit até m=16. Os testes cobrem a grade até m=11, o limiar exato 23/24 e a monotonicidade da comparação até m=80.

Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores.

## 8. Arquivos

- `scripts/analyze_stage583cz3ah7_69_nonuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_69_nonuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-69.yml`
- certificado: `artifacts/ah769-nonuple-obstruction.json`

**CI:** run 49942112211 concluído com sucesso; testes unitários e auditoria exaustiva dos parâmetros inteiros até m=16 aprovados. Artifact `ah769-nonuple-obstruction`, ID `17066226050`, SHA-256 `593d52ea2aca7aed53b0628d92c7e6aaaff8e25dfced63135bfa74d9efa0c338`.

**Conclusão:** a estrutura da estrela de oito pares produz uma obstrução no nono nível e melhora AH.7.68 exatamente a partir de m=24.
