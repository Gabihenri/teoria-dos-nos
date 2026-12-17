# Etapa 583-CZ.3-AH.7.72 — obstrução no nível dos conjuntos de doze elementos

**Data:** 17/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; CI APROVADA.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x,y,z,r,s,h as quantidades de geradores distintos de tamanhos 2,3,4,5,6,7,8,9,10,11,12. Então q+t+u+v+w+x+y+z+r+s+h≤m.

## 2. Lema de subfamílias mínimas para conjuntos de doze elementos

Seja A um conjunto de doze elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, isto é, não contido em qualquer outro gerador selecionado. Os elementos privados são distintos, logo a subfamília tem no máximo onze membros: doze geradores exigiriam doze privados, deixando cada gerador sem um segundo elemento.

Se há exatamente onze geradores, há onze privados e um único elemento restante. Cada gerador precisa conter esse elemento restante e seu privado; portanto, os onze geradores são pares que formam uma estrela.

Pondo a=q+t+u+v+w+x+y+z+r+s, segue:
\[
N_{12}\le h+\sum_{j=2}^{10}\binom aj+\binom q{11}.
\]
Os casos com 2 a 10 geradores são contados por subfamílias de geradores de tamanhos 2 a 11; o caso com onze geradores é exclusivamente a estrela de onze pares. O termo h conta os geradores de tamanho 12.

## 3. Contagens dos níveis anteriores e déficit

Para cada k=3,...,12, a contagem por subfamílias mínimas é:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
No nível 12, a exceção de onze geradores é a estrela descrita acima. Somando as ausências nos níveis 1 a 12 e usando a quantidade total de geradores ≤m, a auditoria paramétrica testa a desigualdade:
\[
D_{12}\ge\binom m{12}-\binom m{10}-2\binom m9
-3\binom m8-4\binom m7-5\binom m6
-6\binom m5-7\binom m4-8\binom m3-9\binom m2.
\]
A desigualdade é um limite inferior para o déficit de subconjuntos não geráveis, não uma contagem exata de ausências.

A desigualdade decorre de uma majorante uniforme. Na soma de N_k, cada termo C(a_{k-1},j) é no máximo C(m,j), pois a_{k-1}≤m; cada C(q,k−1) é no máximo C(m,k−1); e a soma dos termos lineares q+t+...+h é no máximo m. Assim, o custo total das contagens geráveis é no máximo
\\[
m+\\sum_{r=2}^{10}(12-r)\\binom mr+\\binom m{11}.
\\]
Subtraindo essa majorante de m+Σ_{k=2}^{12} C(m,k), os termos m e C(m,11) cancelam, restando exatamente o déficit declarado. Portanto, a desigualdade é válida para todo m, e não apenas para os parâmetros auditados na CI.

## 4. Limiar de melhora sobre AH.7.71

\[
D_{12}-D_{11}=\binom m{12}-\sum_{j=2}^{11}\binom mj.
\]
Em m=32:
\[
\frac{\sum_{j=2}^{11}\binom{32}{j}}{\binom{32}{12}}
=\frac{381643}{364182}>1.
\]
Em m=33:
\[
\frac{\sum_{j=2}^{11}\binom{33}{j}}{\binom{33}{12}}
=\frac{14342203}{14784055}<1.
\]
Para cada j<12, a razão \(\binom mj/\binom m{12}\) decresce com m. Portanto, m=33 é o primeiro limiar de melhora; a diferença é −10.825.820 em m=32 e +10.604.448 em m=33.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le 2^m-\binom m{12}+\binom m{10}+2\binom m9
+3\binom m8+4\binom m7+5\binom m6
+6\binom m5+7\binom m4+8\binom m3+9\binom m2,
\quad m\ge33.
}
\]

## 5. Limite universal e valores

Com geradores unitários, permanece o limite \(3\cdot2^{m-2}\). Assim:
\[
\boxed{\mu(G)\le\max\{2^m-D_{12},3\cdot2^{m-2}\},\quad m\ge33.}
\]

| m | déficit D12 | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|---:|
| 33 | 119.084.724 | 8.470.849.868 | 6.442.450.944 | 8.470.849.868 |
| 34 | 227.564.703 | 16.952.304.481 | 12.884.901.888 | 16.952.304.481 |
| 35 | 401.664.117 | 33.958.074.251 | 25.769.803.776 | 33.958.074.251 |
| 36 | 672.556.507 | 68.046.920.229 | 51.539.607.552 | 68.046.920.229 |
| 37 | 1.083.569.901 | 136.355.383.571 | 103.079.215.104 | 136.355.383.571 |

São limites superiores, não máximos atingidos.

## 6. Auditoria e ressalvas

O script enumera os parâmetros inteiros q,t,u,v,w,x,y,z,r,s,h com soma ≤m. O workflow audita m=12 e m=13, totalizando:
\[
\binom{23}{11}+\binom{24}{11}=3.848.222
\]
vetores de parâmetros. O teste unitário audita a grade completa m=12; a CI estende a verificação até m=13.

Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores. O censo paramétrico verifica a desigualdade de contagem; a conclusão estrutural depende do lema de subfamílias mínimas e de sua contagem por tamanhos.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_72_duodecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_72_duodecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-72.yml`
- certificado: `artifacts/ah772-duodecuple-obstruction.json`

**Conclusão:** o caso excepcional de onze geradores é uma estrela de onze pares; a obstrução de nível 12 melhora o déficit anterior exatamente a partir de m=33. Homologação computacional concluída; a auditoria finita não substitui a demonstração estrutural.
