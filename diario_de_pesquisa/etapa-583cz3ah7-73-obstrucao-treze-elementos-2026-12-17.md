# Etapa 583-CZ.3-AH.7.73 — obstrução no nível dos conjuntos de treze elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x,y,z,r,s,h,i as quantidades de geradores distintos de tamanhos 2,3,4,5,6,7,8,9,10,11,12,13. Então q+t+u+v+w+x+y+z+r+s+h+i≤m.

## 2. Lema de subfamílias mínimas para conjuntos de treze elementos

Seja A um conjunto de treze elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, isto é, não contido em qualquer outro gerador selecionado. Os elementos privados são distintos, logo a subfamília tem no máximo doze membros: treze geradores exigiriam treze privados, deixando cada gerador sem um segundo elemento.

Se há exatamente doze geradores, há doze privados e um único elemento restante. Cada gerador precisa conter esse elemento restante e seu privado; portanto, os doze geradores são pares que formam uma estrela.

Pondo a=q+t+u+v+w+x+y+z+r+s+h, segue:
\[
N_{13}\le i+\sum_{j=2}^{11}\binom aj+\binom q{12}.
\]
Os casos com 2 a 11 geradores são contados por subfamílias de geradores de tamanhos 2 a 12; o caso com doze geradores é exclusivamente a estrela de doze pares. O termo i conta geradores de tamanho 13.

## 3. Contagens dos níveis anteriores e déficit

Para cada k=3,...,13, a contagem por subfamílias mínimas é:
\[
N_k\le g_k+\sum_{j=2}^{k-2}\binom{a_{k-1}}j+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Na soma, a família de geradores de cardinalidade k−1 inclui os geradores menores que k; a exceção com k−1 geradores mínimos é uma estrela de pares.

Somando as ausências nos níveis 1 a 13, o custo das contagens geráveis é no máximo:
\[
m+\sum_{j=2}^{11}(13-j)\binom mj+\binom m{12}.
\]
De fato, os termos lineares totalizam no máximo m; para cada j=2,...,11, o termo \(\binom mj\) aparece no máximo 12−j vezes na soma dos níveis intermediários e mais uma vez na exceção de pares; a exceção final contribui \(\binom m{12}\). Subtraindo de \(m+\sum_{j=2}^{13}\binom mj\), obtemos:
\[
\boxed{
D_{13}\ge\binom m{13}-\binom m{11}-2\binom m{10}
-3\binom m9-4\binom m8-5\binom m7
-6\binom m6-7\binom m5-8\binom m4
-9\binom m3-10\binom m2.
}
\]
Essa é uma desigualdade universal para a classe sem geradores unitários, não uma contagem exata de ausências.

## 4. Limiar de melhora sobre AH.7.72

\[
D_{13}-D_{12}=\binom m{13}-\sum_{j=2}^{12}\binom mj.
\]
Em m=35:
\[
\frac{\sum_{j=2}^{12}\binom{35}{j}}{\binom{35}{13}}
=\frac{22619591}{21710850}>1.
\]
Em m=36:
\[
\frac{\sum_{j=2}^{12}\binom{36}{j}}{\binom{36}{13}}
=\frac{2241812611}{2310789600}<1.
\]
Para cada j<13, a razão \(\binom mj/\binom m{13}\) decresce com m. Portanto, m=36 é o primeiro limiar de melhora; a diferença é −61.794.388 em m=35 e +68.976.989 em m=36.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le 2^m-\binom m{13}+\binom m{11}
+2\binom m{10}+3\binom m9+4\binom m8
+5\binom m7+6\binom m6+7\binom m5
+8\binom m4+9\binom m3+10\binom m2,
\quad m\ge36.
}
\]

## 5. Limite universal e valores

Com geradores unitários, permanece o limite \(3\cdot2^{m-2}\). Assim:
\[
\boxed{\mu(G)\le\max\{2^m-D_{13},3\cdot2^{m-2}\},\quad m\ge36.}
\]

| m | déficit D13 | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|---:|
| 36 | 741.533.496 | 67.977.943.240 | 51.539.607.552 | 67.977.943.240 |
| 37 | 1.414.089.643 | 136.024.863.829 | 103.079.215.104 | 136.024.863.829 |
| 38 | 2.497.659.174 | 272.380.247.770 | 206.158.430.208 | 272.380.247.770 |
| 39 | 4.191.779.829 | 545.564.034.059 | 412.316.860.416 | 545.564.034.059 |
| 40 | 6.776.483.028 | 1.092.735.144.748 | 824.633.720.832 | 1.092.735.144.748 |

São limites superiores, não máximos atingidos.

## 6. Auditoria e ressalvas

O script enumera os parâmetros inteiros q,t,u,v,w,x,y,z,r,s,h,i com soma ≤m. O workflow audita m=13 e m=14, totalizando:
\[
\binom{25}{12}+\binom{26}{12}=5.200.300+9.657.700=14.858.000
\]
vetores. Os testes incluem a grade completa m=13 e verificam o limiar 35/36 e a monotonicidade até m=100.

A auditoria finita verifica a desigualdade de contagem em todos os vetores examinados; a demonstração estrutural é o lema de subfamílias mínimas mais a majorante binomial. Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_73_tridecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_73_tridecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-73.yml`
- certificado: `artifacts/ah773-tridecuple-obstruction.json`

**Conclusão:** a estrela de doze pares é o caso excepcional no décimo terceiro nível; a nova obstrução melhora AH.7.72 exatamente a partir de m=36. CI `49943825419` concluída com sucesso: testes, auditoria paramétrica até m=14 e upload do certificado aprovados. Foram auditados 14.858.000 vetores (5.200.300 em m=13 e 9.657.700 em m=14). Artifact `17066576318`, SHA-256 `710c618cb073e9a3dfc72c949305635b58be5d86337969230ca79891d9477668`.
