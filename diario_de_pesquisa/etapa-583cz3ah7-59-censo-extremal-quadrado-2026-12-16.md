# Etapa 583-CZ.3-AH.7.59 — censo extremal quadrado até 4×4

**Data:** 16/12/2026  
**Estado:** CENSO EXATO REPRODUZÍVEL; CLASSIFICAÇÃO FINITA DOS MAXIMIZADORES 4×4; CI PENDENTE.

## 1. Questão

Determinar os máximos observados de
\[
M(m,n)=\max\{\mu(G):G\text{ bipartido simples, conectado, sem isolados, }|L|=m,|R|=n\},
\]
com \(\mu(G)\) o número de covers mínimos por inclusão.

## 2. Método exato

Cada cover mínimo é codificado por um subconjunto \(A\subseteq L\), com
\[
X_A=A\cup N(L\setminus A).
\]
O conjunto \(X_A\) é mínimo se e somente se cada \(a\in A\) tem vizinho privado que não pertence a \(N(L\setminus A)\). Assim, para cada grafo, a contagem exige somente \(2^m\) verificações, depois da filtragem de conectividade.

O censo percorre todas as matrizes binárias não nulas \(m\times n\), isto é, todos os grafos bipartidos simples rotulados com bipartição ordenada fixa, e filtra conectividade e ausência de isolados. Não se trata de amostragem.

## 3. Resultados

| Dimensão | Grafos conectados | Máximo \(\mu\) | Maximizadores rotulados |
|---|---:|---:|---:|
| 1×1 | 1 | 2 | 1 |
| 1×2 | 1 | 2 | 1 |
| 1×3 | 1 | 2 | 1 |
| 1×4 | 1 | 2 | 1 |
| 2×2 | 5 | 3 | 4 |
| 2×3 | 19 | 4 | 6 |
| 2×4 | 65 | 4 | 36 |
| 3×3 | 205 | 5 | 78 |
| 3×4 | 1.795 | 8 | 24 |
| 4×4 | 36.317 | 10 | 72 |

Para o caso 4×4, a enumeração integral das 65.535 matrizes não nulas identificou 36.317 grafos admissíveis. O máximo é 10, atingido por 72 grafos rotulados.

## 4. Estrutura dos maximizadores 4×4

Todos os 72 maximizadores têm grau 2 em cada um dos oito vértices. Como são conectados, são necessariamente ciclos de comprimento oito, isto é, \(C_8\).

O número 72 também coincide com o número de rotulações de um ciclo bipartido de comprimento oito com os quatro rótulos fixos em cada lado:
\[
\frac{4!\,4!}{8}=72.
\]
Portanto, dentro do universo enumerado, os maximizadores 4×4 são exatamente as cópias rotuladas de \(C_8\). Esta classificação é uma conclusão computacional finita, não uma caracterização para todo m.

## 5. Observações e limites

- \(M(2,2)=3\), atingido pelos caminhos \(P_4\) rotulados.
- \(M(3,3)=5\), com 78 maximizações rotuladas; ainda não foi feita classificação completa por isomorfismo nesta etapa.
- \(M(4,4)=10\), e todos os maximizadores são \(C_8\).
- Os valores sugerem investigar ciclos e outras famílias esparsas, mas não sustentam uma fórmula geral para \(M(m,m)\).
- O limite \(2^m-1\) de AH.7.58 é estrito, mas não é afiado em 4×4: o valor exato observado é 10, contra o limite 15.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_59_square_extrema.py`
- `scripts/tests/test_stage583cz3ah7_59_square_extrema.py`
- `.github/workflows/verify-stage583cz3ah7-59.yml`
- certificado: `artifacts/ah759-square-extrema.json`

**Conclusão:** censo finito completo até 4×4, com classificação de todos os maximizadores 4×4 como ciclos C8. A fórmula para m geral permanece em aberto. CI ainda não consultada/aprovada.
