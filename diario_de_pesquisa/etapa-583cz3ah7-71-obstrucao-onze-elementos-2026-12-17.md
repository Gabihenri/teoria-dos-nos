# Etapa 583-CZ.3-AH.7.71 — obstrução no nível das onze-elementos

**Data:** 17/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; CI APROVADA.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x,y,z,r,s as quantidades de geradores distintos de tamanhos 2,3,4,5,6,7,8,9,10,11. Então q+t+u+v+w+x+y+z+r+s≤m.

## 2. Lema de subfamílias mínimas para conjuntos de onze elementos

Seja A um subconjunto de onze elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado possui um elemento privado, não contido em qualquer outro gerador selecionado; esses elementos são distintos.

A subfamília mínima tem no máximo dez membros. Se tivesse onze, os onze elementos de A seriam privados, deixando cada gerador com apenas um elemento disponível, contradição.

Se tem exatamente dez membros, há dez elementos privados e um elemento restante. Cada gerador deve conter seu privado e também o único elemento restante. Logo os dez geradores são pares que formam uma estrela.

Escrevendo a=q+t+u+v+w+x+y+z+r, o número de subconjuntos de onze elementos geráveis satisfaz:
\[
N_{11}\le s+\sum_{j=2}^{9}\binom{a}{j}+\binom q{10}.
\]
As subfamílias de tamanhos 2 a 9 são contadas entre os a geradores de tamanhos 2 a 10; o caso de dez geradores só pode ser a estrela de dez pares. O termo s conta geradores que já têm onze elementos.

## 3. Contagens dos níveis anteriores

Para k=3,...,10, a regra uniforme é:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{q+g_3+\cdots+g_{k-1}}{j}+\binom q{k-1},
\]
onde g_k denota a quantidade de geradores de cardinalidade k. Em particular, os níveis 3 a 10 seguem a mesma regra, e o nível 10 é:
\[
N_{10}\le r+\sum_{j=2}^{8}\binom{q+t+u+v+w+x+y+z}{j}+\binom q9.
\]

## 4. Déficit acumulado

Somando as ausências nos níveis 1 a 11 e usando q+t+u+v+w+x+y+z+r+s≤m:
\[
\boxed{
D_{11}\ge\binom m{11}-\binom m9-2\binom m8
-3\binom m7-4\binom m6-5\binom m5
-6\binom m4-7\binom m3-8\binom m2.
}
\]
A agregação contém nove contribuições de pares, oito de triplas, sete de subconjuntos de quatro elementos, seis de cinco, cinco de seis, quatro de sete, três de oito, duas de nove e uma de dez. Após comparar com os níveis completos, restam coeficientes 8,7,6,5,4,3,2,1,0 nos níveis 2 a 10. Os termos lineares são não negativos pela restrição sobre a quantidade total de geradores.

## 5. Limiar exato em relação a AH.7.70

\[
D_{10}=\binom m{10}-\binom m8-2\binom m7-3\binom m6
-4\binom m5-5\binom m4-6\binom m3-7\binom m2.
\]
Logo:
\[
D_{11}-D_{10}=\binom m{11}-\sum_{j=2}^{10}\binom mj.
\]
Em m=29:
\[
\frac{\sum_{j=2}^{10}\binom{29}{j}}{\binom{29}{11}}
=\frac{629647}{596505}>1.
\]
Em m=30:
\[
\frac{\sum_{j=2}^{10}\binom{30}{j}}{\binom{30}{11}}
=\frac{1827899}{1883700}<1.
\]
Para cada j<11, a razão \(\binom mj/\binom m{11}\) decresce com m. Portanto, m=30 é o primeiro limiar de melhora.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le 2^m-\binom m{11}+\binom m9+2\binom m8
+3\binom m7+4\binom m6+5\binom m5
+6\binom m4+7\binom m3+8\binom m2,\quad m\ge30.
}
\]

## 6. Limite universal e valores

Com geradores unitários, permanece o limite \(3\cdot2^{m-2}\). Assim:
\[
\boxed{\mu(G)\le\max\{2^m-D_{11},3\cdot2^{m-2}\},\quad m\ge30.}
\]

| m | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|
| 30 | 1.054.518.884 | 805.306.368 | 1.054.518.884 |
| 31 | 2.110.656.237 | 1.610.612.736 | 2.110.656.237 |
| 32 | 4.230.011.880 | 3.221.225.472 | 4.230.011.880 |
| 33 | 8.481.454.316 | 6.442.450.944 | 8.481.454.316 |
| 34 | 17.005.769.464 | 12.884.901.888 | 17.005.769.464 |

São limites superiores, não máximos atingidos.

## 7. Auditoria e ressalvas

O script enumera os parâmetros inteiros q,t,u,v,w,x,y,z,r,s com soma ≤m. A CI aprovou a auditoria até m=14: 4.104.684 vetores no total (m=11: 352.716; m=12: 646.646; m=13: 1.144.066; m=14: 1.961.256). Run `49942920403`, conclusão `success`; artifact `17066430633`, SHA-256 `1fd62cdea61030951be16c3f2d0a3db054a744f880fdae0610930a0c524ab0f9`. Os testes incluem as grades até m=12 e o limiar 29/30, além da monotonicidade até m=80.

Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores.

## 8. Arquivos

- `scripts/analyze_stage583cz3ah7_71_undecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_71_undecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-71.yml`
- certificado: `artifacts/ah771-undecuple-obstruction.json`

**Conclusão:** a estrutura da estrela de dez pares produz uma obstrução no décimo primeiro nível e melhora AH.7.70 exatamente a partir de m=30. Homologação computacional concluída; a auditoria finita não substitui a demonstração estrutural.
