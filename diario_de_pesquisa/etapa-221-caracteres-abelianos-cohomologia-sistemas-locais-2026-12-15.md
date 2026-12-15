# Etapa 221 — Caracteres abelianos e cohomologia com sistemas locais — 15/12/2026

## 1. Objetivo

Aplicamos o complexo de Fox da Etapa 220 a todos os caracteres unidimensionais complexos do grupo dos Borromeanos

    G = <a,b,c | r,s>,
    r = [a,[c,b^-1]],  s = [b,[a,c^-1]].

Como os relatores são comutadores iterados, sua imagem na abelianização é trivial. Portanto

    G_ab ≅ Z^3,

e todo triplo (α,β,γ) ∈ (C*)^3 define um caráter χ com χ(a)=α, χ(b)=β, χ(c)=γ.

Calculamos H^i(G; C_χ) integralmente em função dos três parâmetros.

## 2. Avaliação das derivadas de Fox

Para um caráter unidimensional, o anel de grupo atua por escalares comutativos. Avaliando as seis derivadas exatas da Etapa 220, obtemos:

    D_a(r)|χ = 0
    D_b(r)|χ = −(α−1)(γ−1)/(αγ)
    D_c(r)|χ =  (α−1)(β−1)/(αγ)

    D_a(s)|χ =  (β−1)(γ−1)/(αβ)
    D_b(s)|χ = 0
    D_c(s)|χ = −(α−1)(β−1)/(αβ).

O complexo de cochains é

    0 → C --δ0--> C^3 --δ1--> C^2 → 0,

com

    δ0 = [ α−1, β−1, γ−1 ]^T

e

    δ1 = [ 0, −(α−1)(γ−1)/(αγ),  (α−1)(β−1)/(αγ) ]
         [ (β−1)(γ−1)/(αβ), 0, −(α−1)(β−1)/(αβ) ].

A multiplicação matricial dá δ1δ0=0 identicamente, como deve ocorrer.

## 3. Posto exato de δ1

Os três menores 2×2 (colunas 1–2, 1–3 e 2–3) são, respectivamente,

    (α−1)(β−1)(γ−1)^2/(α²βγ),
    −(α−1)(β−1)^2(γ−1)/(α²βγ),
    (α−1)^2(β−1)(γ−1)/(α²βγ).

Como α,β,γ são não nulos, todos os menores se anulam se e somente se pelo menos um dos três parâmetros é 1. Se nenhum é 1, ao menos um menor é não nulo e o posto é 2.

Quando exatamente dois parâmetros são diferentes de 1, a matriz não é nula, mas todos os menores se anulam: seu posto é 1. Quando no máximo um parâmetro difere de 1, todas as entradas se anulam e o posto é 0.

Assim, escrevendo q = #{t ∈ {α,β,γ}: t ≠ 1},

    rank(δ1) = 2, se q=3;
    rank(δ1) = 1, se q=2;
    rank(δ1) = 0, se q≤1.

A aplicação δ0 tem posto 0 para o caráter trivial e posto 1 para todo caráter não trivial.

## 4. Cohomologia: classificação completa

Como H⁰=ker δ0, H¹=ker δ1/im δ0 e H²=coker δ1, resulta:

| Parâmetros | rank δ0 | rank δ1 | dim H⁰ | dim H¹ | dim H² |
|---|---:|---:|---:|---:|---:|
| α=β=γ=1 | 0 | 0 | 1 | 3 | 2 |
| q=1 | 1 | 0 | 0 | 2 | 2 |
| q=2 | 1 | 1 | 0 | 1 | 1 |
| q=3 | 1 | 2 | 0 | 0 | 0 |

Portanto, para qualquer caráter não trivial:

    dim H¹(G; Cχ) = dim H²(G; Cχ) = 3 − q,

onde q é o número de coordenadas não triviais. Para o caráter trivial, os postos são (1,3,2) nas dimensões 0,1,2.

Em particular, o suporte de H¹ e H² no toro de caracteres é a união dos três sub-toros coordenados

    {α=1} ∪ {β=1} ∪ {γ=1},

com multiplicidades cohomológicas que dependem do número de coordenadas iguais a 1. O caráter trivial é um ponto especial, com H¹ de dimensão 3 em vez de 2.

## 5. Interpretação geométrica e limite

O resultado identifica os loci de salto de dimensão para sistemas locais de posto um. A estratificação é combinatorial nas três coordenadas da abelianização; não há dependência adicional de produtos como αβγ.

O cálculo é válido para todos os caracteres complexos não nulos, sem hipótese de genericidade. O script anexo verifica as fórmulas simbólicas dos menores, a identidade δ1δ0=0 e representantes de cada estrato.

Não inferimos daqui uma descrição de cohomologia para representações não abelianas de dimensão maior. Nesses casos, as matrizes substituídas nas palavras de Fox não comutam, e a classificação por três escalares deixa de se aplicar.

## 6. Classificação das afirmações

**Demonstrado por cálculo algébrico exato:**
1. Avaliação das seis derivadas de Fox em qualquer caráter unidimensional.
2. Matriz de cochains e identidade δ1δ0=0.
3. Fatoração dos três menores e classificação de todos os postos.
4. Dimensões de H⁰, H¹ e H² em todos os estratos do toro de caracteres.

**Verificado computacionalmente:**
- simplificação simbólica das entradas e menores;
- identidade de cadeia;
- postos em representantes dos quatro estratos.

O argumento dos postos também é analítico: decorre das fatorações explícitas, não de amostragem numérica.

## 7. Referências e continuidade

- R. H. Fox, “Free differential calculus. I. Derivation in the free group ring”, Annals of Mathematics 57 (1953), 547–560.
- A. I. Suciu e H. Wang, “Cup products, lower central series, and holonomy Lie algebras”, Journal of Pure and Applied Algebra 223 (2019), arXiv:1701.07768.
- Etapas 219–220 deste diário: assfericidade da apresentação e resolução de Fox sobre ZG.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 222 — passar de caracteres abelianos para representações não abelianas finitas. Começar pelo quociente não abeliano mais simples disponível na apresentação, construir a representação regular e calcular o complexo de cochains com matrizes exatas. O objetivo será comparar os saltos de cohomologia de posto um com a cohomologia de sistemas locais de dimensão maior.
