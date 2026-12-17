# Etapa 583-CZ.3-AH.7.287 — demonstração do limiar linear universal

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Teorema
Para todo inteiro (k\geq3), o menor inteiro (m\geq k) para o qual
\[
\Delta_k(m)=D_k(m)-D_{k-1}(m)>0
\]
é
\[
\boxed{m_k=3k-3.}
\]

Aqui
\[
\Delta_k(m)=\binom{m}{k}-\binom{m}{k-1}
-\sum_{r=2}^{k-2}\binom{m}{r}.
\]

## 1. Monotonicidade normalizada
Dividindo por (inom{m}{k-1}>0):
\[
R_k(m)=\frac{\Delta_k(m)}{\binom{m}{k-1}}
=\frac{m-2k+1}{k}
-\sum_{r=2}^{k-2}\frac{\binom{m}{r}}{\binom{m}{k-1}}.
\]
Para (r\leq k-2), a razão (Q_r(m)=\binom{m}{r}/\binom{m}{k-1}) satisfaz
\[
\frac{Q_r(m+1)}{Q_r(m)}
=\frac{m-k+2}{m+1-r}<1.
\]
O termo linear cresce estritamente e cada (Q_r) decresce estritamente. Portanto (R_k(m)) é estritamente crescente para (m\geq k).

Basta provar:
\[
\Delta_k(3k-4)\leq0<\Delta_k(3k-3).
\]

## 2. Extremo esquerdo: (Delta_k(3k-4)\leq0)
Escreva
\[
S_k^- =\sum_{r=2}^{k-2}\frac{\binom{3k-4}{r}}{\binom{3k-4}{k-1}}
=\sum_{j=1}^{k-3}T_j.
\]
Por razões consecutivas,
\[
T_j=2^{-j}\prod_{i=0}^{j-1}(1-c_i),
\qquad c_i=\frac{3i}{2k-2+i}.
\]
Como (0\leq c_i<1), a desigualdade de Bernoulli dá
\[
\prod_{i=0}^{j-1}(1-c_i)\geq1-\sum_{i=0}^{j-1}c_i.
\]
Assim
\[
S_k^-\geq1-2^{-(k-3)}
-\sum_{i=1}^{k-4}2^{-i}\frac{3i}{2k-2+i}.
\]
Estendendo a correção por termos positivos até infinito e separando (i=1), (i=2) e (i\geq3):
\[
\begin{aligned}
\sum_{i=1}^{\infty}2^{-i}\frac{3i}{2k-2+i}
&\leq\frac{3}{2(2k-1)}+\frac{3}{4k}
+\frac{3}{2k+1}\\
&=:B_k.
\end{aligned}
\]
Logo
\[
\frac3k-B_k=
\frac{3(2k-3)}{4k(2k-1)(2k+1)}.
\]
Para (k\geq12), vale
\[
2^{-(k-3)}<
\frac{3(2k-3)}{4k(2k-1)(2k+1)}.
\]
Prova desta última desigualdade: defina
\[
f(k)=\frac{4k(2k-1)(2k+1)}{3(2k-3)}.
\]
Em (k=12), (2^9=512>f(12)=9200/21). Além disso,
\[
2f(k)-f(k+1)=
\frac{4(2k+1)^2(2k^2-7k+9)}{3(2k-3)(2k-1)}>0,
\]
pois (2k^2-7k+9=2(k-7/4)^2+23/8>0). Indução fornece (2^{k-3}>f(k)) para todo (k\geq12).

Consequentemente (S_k^->1-3/k=(k-3)/k). Mas
\[
\frac{\Delta_k(3k-4)}{\binom{3k-4}{k-1}}
=\frac{k-3}{k}-S_k^-<0.
\]
Para os casos iniciais (3\leq k\leq11), cálculo binomial inteiro direto dá:
| k | (Delta_k(3k-4)) |
|---:|---:|
| 3 | 0 |
| 4 | -14 |
| 5 | -88 |
| 6 | -455 |
| 7 | -2312 |
| 8 | -11989 |
| 9 | -63756 |
| 10 | -346775 |
| 11 | -1922236 |

## 3. Extremo direito: (Delta_k(3k-3)>0)
Agora
\[
S_k^+=\sum_{j=1}^{k-3}U_j,
\qquad
U_j=2^{-j}\prod_{i=0}^{j-1}(1-d_i),
\]
onde
\[
d_i=\frac{3i+1}{2k-1+i}.
\]
A sequência (d_i) é estritamente crescente, pois
\[
d_{i+1}-d_i=
\frac{2(3k-2)}{(2k-1+i)(2k+i)}>0.
\]
Portanto, para (j\geq1),
\[
\prod_{i=0}^{j-1}(1-d_i)
\leq(1-d_0)(1-d_1)^{j-1}.
\]
Somando a série geométrica infinita:
\[
S_k^+<
\frac{1-d_0}{1+d_1}
=\frac{2k(k-1)}{(2k-1)(k+2)}.
\]
Para (k\geq8),
\[
\frac{k-2}{k}-
\frac{2k(k-1)}{(2k-1)(k+2)}
=
\frac{k^2-8k+4}{k(2k-1)(k+2)}>0.
\]
Assim (S_k^+<(k-2)/k), e
\[
\frac{\Delta_k(3k-3)}{\binom{3k-3}{k-1}}
=\frac{k-2}{k}-S_k^+>0.
\]
Os casos (3\leq k\leq7) são verificados diretamente:
| k | (Delta_k(3k-3)) |
|---:|---:|
| 3 | 5 |
| 4 | 6 |
| 5 | 11 |
| 6 | 77 |
| 7 | 663 |

## 4. Conclusão
A monotonicidade estrita de (R_k(m)), junto com os sinais dos dois inteiros consecutivos, prova que:
\[
\boxed{\min\{m\geq k:\Delta_k(m)>0\}=3k-3
\quad\text{para todo }k\geq3.}
\]
A conjectura AH.7.286 fica, portanto, promovida a teorema sobre a sequência de déficits.

## 5. Estatuto e limites
**Demonstrado nesta etapa:** lei universal do primeiro limiar positivo da diferença consecutiva dos déficits (D_k-D_{k-1}).

**Não demonstrado por este teorema:** extensão dos lemas estruturais herdados para grafos; validade irrestrita de limites condicionais para (mu(G)); sharpness, atingibilidade, optimalidade ou novidade da aplicação geométrica. Essas questões permanecem separadas e exigem provas próprias.

## 6. Arquivos e verificação
- `scripts/analyze_stage583cz3ah7_287_linear_threshold_proof.py`
- `scripts/tests/test_stage583cz3ah7_287_linear_threshold_proof.py`
- `.github/workflows/verify-stage583cz3ah7-287.yml`
- Certificado: `artifacts/ah7287-linear-threshold-proof.json`

A CI audita identidades, casos-base, polinômios de positividade, desigualdade indutiva e exemplos exatos adicionais. A CI é verificação computacional auxiliar; a demonstração é o argumento analítico acima.

## CI e homologação
- Execuções iniciais `50010810466` e `50010818759` falharam em um teste de escopo textual: a asserção procurava a frase "all integers k>=3", enquanto o certificado usava "For every integer k>=3". Os outros sete testes passaram; o teste falho não indicou erro matemático.
- A asserção foi corrigida no commit `cd5bcb358388360c55bcff18384db20dee304075`.
- [CI final `50010880992`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50010880992) — sucesso; oito testes, geração e upload do certificado.
- Artefato: `ah7287-linear-threshold-proof`, ID `17095860604`.
- SHA-256: `bb5ca442aa49479b21d6cd1f116290a11608cc2e81274e8f4a03c919893f4ac9`.
- Commit auditado: `cd5bcb358388360c55bcff18384db20dee304075`.
