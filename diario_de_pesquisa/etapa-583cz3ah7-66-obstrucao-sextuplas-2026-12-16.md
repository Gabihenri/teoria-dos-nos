# Etapa 583-CZ.3-AH.7.66 — obstrução no nível das sêxtuplas

**Data:** 16/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; AUDITORIA PARAMÉTRICA EXECUTADA; CI APROVADA (run 49941313446).

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w as quantidades de geradores distintos de tamanhos 2,3,4,5,6. Então q+t+u+v+w≤m.

## 2. Lema de subfamílias mínimas para sêxtuplas

Seja A uma sêxtupla gerada pela união de uma subfamília mínima de geradores, todos com cardinalidade pelo menos dois. Cada gerador selecionado contém um elemento privado que não pertence aos demais geradores selecionados; esses elementos privados são distintos.

A subfamília mínima tem no máximo cinco membros. Se tivesse seis, os seis elementos de A seriam privados, e cada gerador selecionado teria apenas seu próprio elemento disponível, contradizendo a cardinalidade mínima dois.

Se há exatamente cinco geradores, há cinco elementos privados e um elemento restante. Cada gerador precisa conter seu privado e também o único elemento restante. Portanto, todos os cinco geradores são pares e formam uma estrela de cinco arestas.

Se há no máximo quatro geradores, a sêxtupla é contabilizada por uma subfamília de tamanho 2, 3 ou 4 dentre os geradores de tamanhos 2 a 5. Se há cinco, a subfamília é formada por cinco geradores de tamanho 2. Denotando s=q+t+u+v:
\[
N_6\le w+\binom{s}{2}+\binom{s}{3}+\binom{s}{4}+\binom q5.
\]
A estimativa é superior, pois subfamílias distintas podem gerar a mesma sêxtupla.

## 3. Contagens dos níveis anteriores

Mantemos as estimativas:
\[
N_3\le t+\binom q2,
\]
\[
N_4\le u+\binom{q+t}{2}+\binom q3,
\]
\[
N_5\le v+\binom{q+t+u}{2}
+\binom{q+t+u}{3}+\binom q4.
\]

Com s=q+t+u+v, as expressões são válidas também quando alguns dos parâmetros são zero.

## 4. Déficit acumulado

Somando as ausências nos níveis 1 a 6:
\[
\begin{aligned}
D\ge{}&
m+\binom m2-q
+\binom m3-t-\binom q2\\
&+\binom m4-u-\binom{q+t}{2}-\binom q3\\
&+\binom m5-v-\binom{q+t+u}{2}
-\binom{q+t+u}{3}-\binom q4\\
&+\binom m6-w-\binom{s}{2}
-\binom{s}{3}-\binom{s}{4}-\binom q5.
\end{aligned}
\]

Como q+t+u+v+w≤m, a soma dos termos lineares não é negativa. Cada soma de parâmetros nos coeficientes binomiais é no máximo m. Agrupando os termos:
- quatro parcelas de pares, contra uma contribuição positiva \(\binom m2\);
- três parcelas de triplas, contra \(\binom m3\);
- duas parcelas de quadrúplas, contra \(\binom m4\);
- uma parcela de quíntuplas, que cancela \(\binom m5\).

Obtemos:
\[
\boxed{
D\ge\binom m6-\binom m4
-2\binom m3-3\binom m2.
}
\]

## 5. Melhora em relação à etapa AH.7.65

O déficit anterior era:
\[
D_5=\binom m5-\binom m3-2\binom m2.
\]
A diferença entre os novos déficits é:
\[
D_6-D_5=
\binom m6-\binom m5-\binom m4-\binom m3-\binom m2.
\]
Dividindo por \(\binom m4\), a desigualdade \(D_6\ge D_5\) equivale a:
\[
\frac{(m-4)(m-11)}{30}
\ge 1+\frac4{m-3}
+\frac{12}{(m-2)(m-3)}.
\]
Para m≥15, o lado esquerdo é crescente e o direito é decrescente; em m=15 a desigualdade já vale. Portanto o novo limite melhora AH.7.65 para todo m≥15.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le
2^m-\binom m6+\binom m4
+2\binom m3+3\binom m2,
\quad m\ge15.
}
\]

## 6. Limite universal e valores

Incluindo a classe com gerador unitário:
\[
\boxed{
\mu(G)\le\max\left\{
2^m-\binom m6+\binom m4+2\binom m3+3\binom m2,
\;3\cdot2^{m-2}
\right\},\quad m\ge15.
}
\]

| m | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|
| 15 | 30.353 | 24.576 | 30.353 |
| 16 | 60.828 | 49.152 | 60.828 |
| 17 | 122.844 | 98.304 | 122.844 |
| 18 | 248.731 | 196.608 | 248.731 |
| 19 | 503.483 | 393.216 | 503.483 |
| 20 | 1.017.511 | 786.432 | 1.017.511 |

São limites superiores, não máximos atingidos.

## 7. Auditoria e ressalvas

O script enumera todas as combinações inteiras não negativas q,t,u,v,w com soma ≤m, verificando a desigualdade de déficit. A rotina de auditoria do workflow foi executada até m=30; os testes unitários verificaram a grade até m=14 e a comparação dos déficits até m=60. A execução GitHub Actions 49941313446 terminou com conclusão success: os testes passaram, a auditoria paramétrica passou e o certificado `ah766-sextuple-obstruction` foi publicado (artifact 17063838733; SHA-256 `4fe33bef2644b5be834ba0165d703bb76a299ac443b81963c318e3578532679e`).

Não há alegação de sharpness, classificação dos extremizadores ou prova de que os ciclos sejam maximizadores para m≥5.

## 8. Arquivos

- `scripts/analyze_stage583cz3ah7_66_sextuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_66_sextuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-66.yml`
- certificado: `artifacts/ah766-sextuple-obstruction.json`

**Conclusão:** a análise das subfamílias mínimas de cinco geradores fornece uma obstrução no sexto nível e melhora o déficit anterior a partir de m=15.
