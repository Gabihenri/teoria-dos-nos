# Etapa 583-CZ.3-AH.7.74 — obstrução no nível dos conjuntos de quatorze elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x,y,z,r,s,h,i,j as quantidades de geradores distintos de tamanhos 2,3,4,5,6,7,8,9,10,11,12,13,14. A soma dessas quantidades é no máximo m.

## 2. Lema de subfamílias mínimas para conjuntos de quatorze elementos

Seja A um conjunto de quatorze elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, não contido nos demais geradores selecionados. Os privados são distintos; logo a subfamília tem no máximo treze membros. Se houvesse quatorze geradores, os quatorze privados consumiriam todo A e cada gerador não teria um segundo elemento.

Se há exatamente treze geradores, há treze privados e um único elemento restante. Cada gerador precisa conter esse elemento restante e seu privado; portanto, os treze geradores são pares formando uma estrela.

Pondo a=q+t+u+v+w+x+y+z+r+s+h+i, segue:
\[
N_{14}\le j+\sum_{r=2}^{12}\binom ar+\binom q{13}.
\]
Os casos com 2 a 12 geradores são contados por subfamílias; o caso com treze geradores é exclusivamente a estrela de treze pares. O termo j conta geradores de tamanho 14.

## 3. Contagens dos níveis anteriores e déficit

Para cada k=3,...,14:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Na soma dos níveis, cada termo binomial é majorado substituindo a quantidade de geradores acumulada por m. O custo das contagens geráveis é limitado por:
\[
m+\sum_{r=2}^{12}(14-r)\binom mr+\binom m{13}.
\]
Subtraindo de m+Σ_{r=2}^{14} C(m,r), obtemos:
\[
\boxed{
D_{14}\ge\binom m{14}-\binom m{12}-2\binom m{11}
-3\binom m{10}-4\binom m9-5\binom m8
-6\binom m7-7\binom m6-8\binom m5
-9\binom m4-10\binom m3-11\binom m2.
}
\]
É um limite inferior universal para o déficit de subconjuntos não geráveis na classe sem geradores unitários, não uma contagem exata.

## 4. Limiar de melhora sobre AH.7.73

\[
D_{14}-D_{13}=\binom m{14}-\sum_{r=2}^{13}\binom mr.
\]
Em m=38:
\[
\frac{\sum_{r=2}^{13}\binom{38}{r}}{\binom{38}{14}}
=\frac{14262251}{13754700}>1.
\]
Em m=39:
\[
\frac{\sum_{r=2}^{13}\binom{39}{r}}{\binom{39}{14}}
=\frac{64200766}{66160107}<1.
\]
Cada razão \(\binom mr/\binom m{14}\), r<14, decresce com m. Logo m=39 é o primeiro limiar de melhora: diferença −356.808.353 em m=38 e +446.729.748 em m=39.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le2^m-\binom m{14}+\binom m{12}+2\binom m{11}
+3\binom m{10}+4\binom m9+5\binom m8
+6\binom m7+7\binom m6+8\binom m5
+9\binom m4+10\binom m3+11\binom m2,
\quad m\ge39.
}
\]

## 5. Limite universal e valores

Com geradores unitários, permanece o limite 3·2^(m−2). Portanto:
\[
\boxed{\mu(G)\le\max\{2^m-D_{14},3\cdot2^{m-2}\},\quad m\ge39.}
\]

| m | déficit D14 | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|---:|
| 39 | 4.638.509.577 | 545.117.304.311 | 412.316.860.416 | 545.117.304.311 |
| 40 | 8.830.288.977 | 1.090.688.133.799 | 824.633.720.832 | 1.090.688.133.799 |
| 41 | 15.606.771.565 | 2.183.416.483.987 | 1.649.267.441.664 | 2.183.416.483.987 |
| 42 | 26.246.414.901 | 4.371.800.096.203 | 3.298.534.883.328 | 4.371.800.096.203 |
| 43 | 42.558.573.825 | 8.753.534.448.383 | 6.597.069.766.656 | 8.753.534.448.383 |

São limites superiores, não máximos atingidos.

## 6. Auditoria e ressalvas

O verificador enumera os parâmetros inteiros q,t,u,v,w,x,y,z,r,s,h,i,j com soma ≤m. A CI audita m=12 e m=13, totalizando:
\[
\binom{25}{13}+\binom{26}{13}=5.200.300+10.400.600=15.600.900
\]
vetores. A auditoria verifica a desigualdade de contagem nos parâmetros examinados; a validade geral decorre do lema estrutural e da majorante binomial.

Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_74_tetradecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_74_tetradecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-74.yml`
- certificado: `artifacts/ah774-tetradecuple-obstruction.json`

**Homologação CI:** workflow run `49944232884`, conclusão `success`; testes, auditoria e upload do certificado aprovados. Foram auditados 15.600.900 vetores. Artefato `17065323983`, SHA-256 `fcd2dd67d0141d1dd425cb5a9802613a142221a638cf4f683084f18cd082ceff`. Uma execução posterior de otimização do auditor (`49944774698`) continuava em andamento na última consulta; ela é redundante para a homologação, já estabelecida pela execução completa acima.\n\n**Conclusão:** o caso excepcional de treze geradores é uma estrela de treze pares; a nova obstrução melhora AH.7.73 exatamente a partir de m=39. Etapa homologada.
