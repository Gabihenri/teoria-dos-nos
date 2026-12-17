# Etapa 583-CZ.3-AH.7.288 — déficit estrutural geral e escolha ótima do nível

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Lema estrutural geral

Sejam (B_1,\ldots,B_m) subconjuntos não unitários de um universo (L), com (|L|=m). Considere o semirreticulado de uniões gerado por essa família.

Para um subconjunto (X\subseteq L), escolha uma subfamília inclusion-minimal cuja união seja (X). Se ela tem (t\geq2) geradores, cada gerador contém um elemento privado que não pertence a nenhum dos demais. Esses elementos privados são distintos. Como cada gerador tem ao menos dois elementos, cada um contém também um elemento não privado; logo (|X|\geq t+1), isto é, (t\leq |X|-1).

Se (|X|=r) e (t=r-1), existem (r-1) elementos privados e apenas um elemento restante (x). Cada gerador é necessariamente um par ({x,p_i}). Portanto, o único caso extremo é uma estrela de (r-1) pares.

Se (g_r) é o número de geradores distintos de tamanho r, (a_r) o número de geradores distintos de tamanhos 2,...,r−1 e q o número de geradores de tamanho 2, então o número de r-subconjuntos gerados é no máximo
[
g_r+\sum_{t=2}^{r-2}\binom{a_r}{t}+\binom{q}{r-1}.
]
Como (g_2+\cdots+g_m\leq m), (a_r\leq m) e (q\leq m), somando os níveis r=2,...,k obtemos pelo menos
[
D_k(m)=\binom mk-\sum_{r=2}^{k-2}(k-1-r)\binom mr
]
subconjuntos ausentes entre os níveis 1,...,k. Em particular,
[
\boxed{\mu(G)\leq 2^m-D_k(m)}
]
no caso sem geradores unitários. A contagem não usa conectividade nesse ramo.

## 2. Caso com gerador unitário

Se (B_1=\{x\}), a conectividade do grafo de incidência garante outro gerador (B_j) contendo x. Para cada subfamília T dos demais m−1 geradores que contém (B_j), as duas subfamílias T e (T\cup\{B_1\}) têm a mesma união. Existem (2^{m-2}) pares disjuntos de subfamílias assim; portanto
[
\mu(G)\leq 2^m-2^{m-2}=3\cdot2^{m-2}.
]

## 3. Escolha ótima do nível

AH.7.287 demonstrou que
[
D_k(m)-D_{k-1}(m)>0\iff m\geq3k-3,
]
com a única igualdade de fronteira (D_3(5)=D_2(5)). Portanto, para todo m≥3, um nível maximizador é
[
\boxed{k_*(m)=\left\lfloor\frac{m+3}{3}\right\rfloor.}
]
A maximização é única, exceto em m=5, quando k=2 e k=3 empatam.

Consequentemente, o limite estrutural combinado é
[
\boxed{
\mu(G)\leq
\max\left\{
2^m-D_{k_*(m)}(m),\;3\cdot2^{m-2}
\right\},\quad m\geq3.
}
]
Este resultado combina o lema geral de contagem com a otimização exata do parâmetro. Não afirma que o limite seja atingível ou ótimo.

## 4. Recuperação dos parâmetros anteriores

| m | k*(m) |
|---:|---:|
| 183 | 62 |
| 303 | 102 |
| 483 | 162 |
| 603 | 202 |
| 669 | 224 |
| 672 | 225 |

Assim, os parâmetros das etapas AH.7.122, AH.7.162, AH.7.222, AH.7.262, AH.7.284 e AH.7.285 coincidem com o maximizador da sequência de déficits.

## 5. Verificação

- `scripts/analyze_stage583cz3ah7_288_optimal_structural_deficit.py`
- `scripts/tests/test_stage583cz3ah7_288_optimal_structural_deficit.py`
- `.github/workflows/verify-stage583cz3ah7-288.yml`
- Certificado: `artifacts/ah7288-optimal-structural-deficit.json`

Sete testes cobrem a contagem estrutural parametrizada, identidade das diferenças, maximização exaustiva, regra de sinais, recuperação dos parâmetros anteriores, combinação dos ramos e escopo lógico.

A auditoria finita percorre m=3,...,500. O argumento estrutural e o teorema AH.7.287 são os componentes analíticos; a varredura serve como verificação independente da implementação.

## 6. Limites e questões abertas

**Demonstrado:** limite estrutural geral por níveis; exceção estrela; ramo unitário por colisões; maximização de D_k(m) em (k_*(m)).

**Não demonstrado:** sharpness do limite combinado, classificação de igualdade, caracterização dos grafos extremizantes para m≥5, nem novidade em relação à literatura. A CI verifica cálculos e implementação, não substitui o argumento combinatório.

## Ajuste de teste e revalidação
A primeira execução detectou uma expectativa incorreta no teste auxiliar: o caso r=3 não possui o termo de uniões curtas (a soma t=2,...,r−2 é vazia); a exceção estrela é apenas C(q,2). O teste foi corrigido para r=4, onde os termos C(a,2) e C(q,3) aparecem. A falha era no fixture de teste, não no argumento estrutural. A revalidação da CI após esta correção permanece pendente.

## Homologação CI
- Execuções iniciais `50011593455` e `50011596370` falharam por expectativa incorreta no teste auxiliar de nível r=3; a correção do fixture foi registrada acima.
- [Execução final `50011811218`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50011811218) — sucesso; sete testes, geração e upload do certificado.
- Artefato: `ah7288-optimal-structural-deficit` (ID `17095627469`); SHA-256: `0b6147695dbc9b685338cf27222d2f6d5eae765a942ec46ee86e45622e757345`.
- Commit de código auditado: `d00b2dc5662e1e0159ee760146e50f188582949a`.
- O verificador foi otimizado com recorrência exata para calcular toda a sequência D2,...,Dm em O(m) operações após montar os coeficientes binomiais; a identidade da recorrência foi conferida contra a definição direta.
