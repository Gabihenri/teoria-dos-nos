# Etapa 583-CZ.3-AH.7.64 — obstrução no nível das quadrúplas

**Data:** 16/12/2026  
**Estado:** LIMITE ESTRUTURAL DEMONSTRADO; AUDITORIA PARAMÉTRICA IMPLEMENTADA; CI PENDENTE.

## 1. Configuração

Considere m geradores não unitários sobre um universo L com m elementos. Sejam:
- q: número de geradores distintos de tamanho 2;
- t: número de geradores distintos de tamanho 3;
- u: número de geradores distintos de tamanho 4.

Então \(q+t+u\le m\). Geradores de tamanho maior que quatro não contribuem para uniões que sejam quadrúplas.

## 2. Contagem das quadrúplas geráveis

Uma quadrúpula gerada admite uma subfamília mínima de geradores cuja união é exatamente ela. Há três possibilidades:
1. um gerador de tamanho 4;
2. dois geradores, ambos de tamanho 2 ou 3;
3. três geradores de tamanho 2.

Justificativa do último caso: se nenhum gerador isolado é a quadrúpula e nenhuma dupla já cobre os quatro elementos, todos os geradores da subfamília mínima têm tamanho 2. Eles formam um grafo sem vértices isolados sobre os quatro elementos; todo grafo desse tipo possui uma cobertura de arestas com no máximo três arestas.

Portanto:
\[
\#\{\text{quadrúplas geráveis}\}
\le u+\binom q2+qt+\binom t2+\binom q3.
\]

A estimativa pode contar uma mesma quadrúpula várias vezes; isso só a torna mais segura como limite superior.

## 3. Ausências nos quatro primeiros níveis

Somando os subconjuntos ausentes de tamanhos 1, 2, 3 e 4:
\[
\begin{aligned}
D\ge{}&m+\left(\binom m2-q\right)
+\left(\binom m3-t-\binom q2\right)\\
&+\left(\binom m4-u-\binom q2-qt-\binom t2-\binom q3\right).
\end{aligned}
\]

Como \(q+t+u\le m\), temos:
\[
\begin{aligned}
D\ge{}&\binom m4-\binom m2\\
&+\left(m-q-t-u\right)
+\left(\binom m2-\binom q2\right)\\
&+\left(\binom m2-\binom{q+t}2\right)
+\left(\binom m3-\binom q3\right)\\
\ge{}&\binom m4-\binom m2.
\end{aligned}
\]
Aqui usamos \(\binom q2+qt+\binom t2=\binom{q+t}2\).

Para m≥9:
\[
\binom m4-\binom m2\ge\binom m3.
\]
Logo, o novo limite melhora a obstrução de AH.7.63:
\[
\boxed{\mu(G)\le2^m-\binom m4+\binom m2,\quad m\ge9}
\]
na classe sem geradores unitários.

## 4. Limite universal

Incluindo a classe com gerador unitário:
\[
\boxed{\mu(G)\le
\max\left\{2^m-\binom m4+\binom m2,\;3\cdot2^{m-2}\right\},
\quad m\ge9.}
\]

| m | sem geradores unitários | com gerador unitário | universal |
|---:|---:|---:|---:|
| 9 | 422 | 384 | 422 |
| 10 | 859 | 768 | 859 |
| 11 | 1.773 | 1.536 | 1.773 |
| 12 | 3.667 | 3.072 | 3.667 |
| 13 | 7.555 | 6.144 | 7.555 |
| 14 | 15.474 | 12.288 | 15.474 |

São limites superiores, não máximos demonstrados.

## 5. Auditoria

O script verifica todos os parâmetros \((q,t,u)\) não negativos com \(q+t+u\le m\), para \(4\le m\le30\), confirmando a desigualdade de ausências. A prova combinatória é independente dessa auditoria.

## 6. Limites e ressalvas

Não se afirma que a estimativa de quadrúplas seja ótima nem que o novo limite seja atingível. A classificação dos extremizadores para m≥5 continua aberta. A etapa não altera os resultados exatos já estabelecidos para m≤4.

## 7. Arquivos

- `scripts/analyze_stage583cz3ah7_64_quadruple_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_64_quadruple_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-64.yml`
- certificado: `artifacts/ah764-quadruple-obstruction.json`

**Conclusão:** a contagem no nível das quadrúplas melhora o limite da classe sem geradores unitários a partir de m=9. Não há alegação de sharpness.
