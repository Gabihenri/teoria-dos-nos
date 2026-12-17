# Etapa 583-CZ.3-AH.7.76 — obstrução no nível dos conjuntos de dezesseis elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Configuração

Considere m geradores não unitários sobre universo L, |L|=m. Sejam g2,...,g16 as quantidades de geradores distintos de cada tamanho 2,...,16; q=g2 e a=g2+...+g15.

## 2. Lema estrutural para conjuntos de dezesseis elementos

Seja A um conjunto de dezesseis elementos gerado por uma subfamília mínima de geradores, todos com pelo menos dois elementos. Cada gerador selecionado tem um elemento privado, não contido nos demais; esses privados são distintos. Logo há no máximo quinze geradores. Se há exatamente quinze, existem quinze privados e um único elemento restante. Cada gerador deve conter esse elemento restante e seu privado; portanto, os quinze geradores são pares formando uma estrela.

Consequentemente:
\[
N_{16}\le g_{16}+\sum_{r=2}^{14}\binom ar+\binom q{15}.
\]
Os casos com 2 a 14 geradores são majorados pelo número de subfamílias; o caso de quinze geradores é exclusivamente a estrela de quinze pares.

## 3. Déficit acumulado

Para k=3,...,16:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Agregando os níveis 1 a 16, usando \(g_2+\cdots+g_{16}\le m\) e as majorantes binomiais:
\[
\boxed{
D_{16}\ge\binom m{16}-\binom m{14}-2\binom m{13}
-3\binom m{12}-4\binom m{11}-5\binom m{10}
-6\binom m9-7\binom m8-8\binom m7
-9\binom m6-10\binom m5-11\binom m4
-12\binom m3-13\binom m2.
}
\]
Este é um limite inferior para o déficit na classe sem geradores unitários, não uma contagem exata.

## 4. Limiar de melhora sobre AH.7.75

\[
D_{16}-D_{15}=\binom m{16}-\sum_{r=2}^{15}\binom mr.
\]
Em m=44:
\[
\frac{\sum_{r=2}^{15}\binom{44}{r}}{\binom{44}{16}}
=\frac{525039179}{510054842}>1.
\]
Em m=45:
\[
\frac{\sum_{r=2}^{15}\binom{45}{r}}{\binom{45}{16}}
=\frac{314001200737}{323313211485}<1.
\]
Cada razão \(\binom mr/\binom m{16}\), r<16, decresce com m. Portanto, m=45 é o primeiro limiar de melhora: diferença −12.242.203.329 em m=44 e +18.624.021.496 em m=45.

Para m≥45, sem geradores unitários:
\[
\boxed{\mu(G)\le2^m-D_{16}.}
\]
Com a classe que possui geradores unitários, permanece \(\mu\le3\cdot2^{m-2}\). Logo:
\[
\boxed{\mu(G)\le\max\{2^m-D_{16},3\cdot2^{m-2}\},\quad m\ge45.}
\]

## 5. Valores do limite universal

| m | déficit D16 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 45 | 183.633.051.255 | 35.000.739.037.577 | 26.388.279.066.624 | 35.000.739.037.577 |
| 46 | 348.642.080.429 | 70.020.102.097.235 | 52.776.558.133.248 | 70.020.102.097.235 |
| 47 | 616.927.689.115 | 140.120.560.666.213 | 105.553.116.266.496 | 140.120.560.666.213 |
| 48 | 1.041.158.762.841 | 280.433.817.947.815 | 211.106.232.532.992 | 280.433.817.947.815 |
| 49 | 1.696.924.295.549 | 561.253.029.125.763 | 422.212.465.065.984 | 561.253.029.125.763 |

São limites superiores, não máximos atingidos.

## 6. Auditoria

O script enumera vetores inteiros não negativos (g2,...,g16) com soma ≤m e verifica a desigualdade agregada. A CI está configurada para m=10 e m=11:
\[
\binom{25}{15}+\binom{26}{15}
=3.268.760+7.726.160=10.994.920
\]
vetores.

A auditoria finita não substitui o argumento estrutural geral; ela confere a implementação da contagem nos parâmetros examinados. Não há alegação de sharpness nem classificação de extremizadores.\n\n**Homologação CI:** workflow run `49945092682`, conclusão `success`; testes, auditoria e upload aprovados. Foram auditados 7.354.710 vetores (m=10: 2.042.975; m=11: 5.311.735). Artefato `17066444687`, SHA-256 `d7e183efc6c580c596daea171824141207215d8869b3c9737a28d247864cd0c7`.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_76_sextodecuple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_76_sextodecuple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-76.yml`
- certificado: `artifacts/ah776-sextodecuple-obstruction.json`

**Conclusão:** o caso excepcional de quinze geradores é uma estrela de quinze pares; a obstrução do nível 16 melhora AH.7.75 a partir de m=45. Etapa homologada.
