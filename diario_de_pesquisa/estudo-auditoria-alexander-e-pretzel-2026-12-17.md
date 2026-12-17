# Diário — auditoria de Mayer–Vietoris e exemplo com Δ=1

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Auditoria bibliográfica
Foi cotejada a seção 2.7 das notas de Jacob Rasmussen, *Knots, Polynomials, and Categorification*. A fonte explicita o emparelhamento de enlace que identifica (H_1(Y)) com o dual de (H_1(F)), calcula as inclusões positiva e negativa e obtém as matrizes transpostas. A seção também demonstra simetria e normalização e menciona (P(-3,5,7)) como nó não trivial com polinômio de Alexander igual a 1.

Como apoio, foram consultados Daverman–Venema, *Embeddings in Manifolds*, capítulo 6, §§6.4–6.5, para o recobrimento cíclico infinito e a ordem do módulo; e as notas Stanford *Knot Theory* para a matriz canônica de Seifert de pretzels de três parâmetros ímpares.

## Cálculo do pretzel
A matriz canônica para (P(q,r,s)) usada nas notas Stanford é
[
V=\frac12\begin{pmatrix}q+r&r+1\\r-1&r+s\end{pmatrix}.
]
Para ((-3,5,7)),
[
V=\begin{pmatrix}1&3\\2&6\end{pmatrix}.
]
O cálculo exato dá
[
\det(V-tV^T)=t.
]
Como (t) é unidade em (mathbb Z[t,t^{-1}]), a classe de Alexander é (1). A não trivialidade do nó é sustentada pela referência Rasmussen, não inferida do determinante.

## Verificador
Criados script Python sem dependências externas, testes unitários e workflow GitHub Actions. O verificador opera com coeficientes inteiros e cobre:
- matriz do trefoil: (t^2-t+1);
- matriz de (P(-3,5,7)): (t), normalizada para (1);
- convenção do determinante vazio do unknot.

O teste do determinante vazio registra apenas a convenção algébrica; não é uma construção matricial de dimensão positiva.

## Arquivos
- `fundamentals/alexander-module-mayer-vietoris-audit.md`
- `scripts/verify_alexander_seifert_examples.py`
- `scripts/tests/test_alexander_seifert_examples.py`
- `.github/workflows/verify-alexander-seifert-examples.yml`

## Estatuto
A apresentação do módulo está respaldada por uma fonte didática de nível avançado, com convenções explicitadas. O cálculo de (P(-3,5,7)) foi reproduzido exatamente. A CI ainda precisa executar após o commit. Não se afirma prova autônoma da não trivialidade do pretzel nem novidade.

## Homologação computacional

- Workflow: `Verify Alexander Seifert examples`
- Run: `50132600570` — **success**.
- Job `exact-examples`: todas as 11 etapas concluídas com sucesso; verificador exato e testes unitários passaram.
- Testes cobrem trefoil, (P(-3,5,7)), determinante vazio e rejeição de matriz fora do formato suportado.

A CI confirma os cálculos implementados e os casos de teste, não prova a realização topológica das matrizes nem a não trivialidade do pretzel.
