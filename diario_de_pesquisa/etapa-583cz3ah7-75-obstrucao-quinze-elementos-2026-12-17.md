# Etapa 583-CZ.3-AH.7.75 — obstrução no nível dos conjuntos de quinze elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam q,t,u,v,w,x,y,z,r,s,h,i,j as quantidades de geradores distintos de tamanhos 2,3,...,14,15, respectivamente. A soma dessas quantidades é no máximo m.

## 2. Lema estrutural para conjuntos de quinze elementos

Seja A um conjunto de quinze elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, não contido nos demais. Os privados são distintos; logo a subfamília tem no máximo quatorze membros. Se houvesse quinze geradores, os quinze privados consumiriam todo A e cada gerador não teria um segundo elemento.

Se há exatamente quatorze geradores, há quatorze privados e um único elemento restante. Cada gerador precisa conter esse elemento restante e seu privado; portanto, os quatorze geradores são pares formando uma estrela.

Pondo a=q+t+u+v+w+x+y+z+r+s+h+i, segue:
\[
N_{15}\le j+\sum_{r=2}^{13}\binom ar+\binom q{14}.
\]
Os casos com 2 a 13 geradores são majorados pelo número de subfamílias; o caso com quatorze geradores é exclusivamente a estrela de quatorze pares. O termo j conta geradores de tamanho 15.

## 3. Contagens dos níveis anteriores e déficit

Para cada k=3,...,15:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Agregando as contagens dos níveis 1 a 15, usando a soma dos números de geradores no máximo m e majorantes binomiais:
\[
\boxed{
D_{15}\ge\binom m{15}-\binom m{13}-2\binom m{12}
-3\binom m{11}-4\binom m{10}-5\binom m9
-6\binom m8-7\binom m7-8\binom m6
-9\binom m5-10\binom m4-11\binom m3-12\binom m2.
}
\]
Este é um limite inferior para o déficit de subconjuntos não geráveis na classe sem geradores unitários, não uma contagem exata.

## 4. Limiar de melhora sobre AH.7.74

\[
D_{15}-D_{14}=\binom m{15}-\sum_{r=2}^{14}\binom mr.
\]
Em m=41:
\[
\frac{\sum_{r=2}^{14}\binom{41}{r}}{\binom{41}{15}}
=\frac{65513177662}{63432274896}>1.
\]
Em m=42:
\[
\frac{\sum_{r=2}^{14}\binom{42}{r}}{\binom{42}{15}}
=\frac{95786202645}{98672427616}<1.
\]
Cada razão \(\binom mr/\binom m{15}\), r<15, decresce com m. Logo m=42 é o primeiro limiar de melhora: diferença −2.080.902.766 em m=41 e +2.886.224.971 em m=42.

Na classe sem geradores unitários:
\[
\boxed{
\mu(G)\le2^m-\binom m{15}+\binom m{13}+2\binom m{12}
+3\binom m{11}+4\binom m{10}+5\binom m9
+6\binom m8+7\binom m7+8\binom m6
+9\binom m5+10\binom m4+11\binom m3+12\binom m2,
\quad m\ge42.
\}
\]

## 5. Limite universal e valores

Com geradores unitários, permanece o limite 3·2^(m−2). Assim:
\[
\boxed{\mu(G)\le\max\{2^m-D_{15},3\cdot2^{m-2}\},\quad m\ge42.}
\]

| m | déficit D15 | limite sem unitários | limite com unitário | universal |
|---:|---:|---:|---:|---:|
| 42 | 29.132.639.872 | 4.368.913.871.232 | 3.298.534.883.328 | 4.368.913.871.232 |
| 43 | 55.379.054.269 | 8.740.713.967.939 | 6.597.069.766.656 | 8.740.713.967.939 |
| 44 | 97.937.627.578 | 17.494.248.416.838 | 13.194.139.533.312 | 17.494.248.416.838 |
| 45 | 165.009.029.759 | 35.019.363.059.073 | 26.388.279.066.624 | 35.019.363.059.073 |
| 46 | 268.285.609.284 | 70.100.458.568.380 | 52.776.558.133.248 | 70.100.458.568.380 |

São limites superiores, não máximos atingidos.

## 6. Auditoria e ressalvas

O verificador enumera os vetores inteiros q,t,u,v,w,x,y,z,r,s,h,i,j com soma ≤m. A CI audita m=11 e m=12:
\[
\binom{25}{14}+\binom{26}{14}
=4.457.400+9.657.700=14.115.100
\]
vetores. A auditoria verifica a desigualdade de contagem nos parâmetros examinados; a validade geral decorre do lema estrutural e da majorante binomial.

Não há alegação de sharpness, classificação dos extremizadores ou prova de que ciclos sejam maximizadores.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_75_quindecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_75_quindecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-75.yml`
- certificado: `artifacts/ah775-quindecuple-obstruction.json`

**Homologação CI:** workflow run `49944655429`, conclusão `success`; testes, auditoria paramétrica e upload aprovados. Foram auditados 14.115.100 vetores (m=11: 4.457.400; m=12: 9.657.700). Artefato `17067445731`, SHA-256 `2ff1ffb2dfb566082debb26b3af767591a6206a935fee03041934a2b60feece1`.\n\n**Conclusão:** o caso excepcional de quatorze geradores é uma estrela de quatorze pares; a obstrução de nível quinze melhora AH.7.74 a partir de m=42. Etapa homologada.
