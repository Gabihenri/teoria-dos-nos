# Lema da decomposição assinada da sensibilidade de corte

## Enunciado

Seja (G=(V,E)) um grafo simples, (T) uma árvore geradora, e (e,f\in T) arestas distintas. A remoção de (e) e (f) decompõe (T) em três componentes (U,W,B), com a convenção de que:
- o corte fundamental de (e) em (T) é ((U\cup W)|B);
- a aresta (f) liga (U) a (W).

Seja (g\notin T) uma aresta que liga (W) a (B), e (T'=T-f+g) a árvore geradora obtida pela troca. O novo corte fundamental de (e) é (U|(W\cup B)).

Para (X,Y\subseteq V) disjuntos, escreva
[
N_C(X,Y)=|\{h\in C: h\text{ tem uma ponta em }X\text{ e outra em }Y\}|,
\qquad C=E\setminus(T\cup\{g\}).
]
Então, para a sensibilidade secundária
[
m_T(e)=|\{h\in E\setminus T:h\text{ cruza o corte fundamental de }e\}|,
]
vale a identidade
[
\boxed{m_T(e)-m_{T'}(e)=N_C(W,B)-N_C(U,W).}
]

## Demonstração

No corte antigo ((U\cup W)|B), um acorde comum (h\in C) contribui uma unidade exatamente quando liga (U) a (B) ou (W) a (B). No corte novo (U|(W\cup B)), ele contribui uma unidade exatamente quando liga (U) a (W) ou (U) a (B).

Ao subtrair as duas contribuições:
- arestas entre (U) e (B) cancelam;
- arestas entre (W) e (B) contribuem (+1);
- arestas entre (U) e (W) contribuem (-1);
- arestas internas aos componentes contribuem zero.

Somando sobre (C), obtém-se a identidade. A aresta (g), que cruza o corte antigo, deixa de ser acorde após a troca; a aresta (f), que cruza o corte novo, passa a ser acorde. Suas contribuições são (+1) e (-1), respectivamente, e se cancelam na diferença completa. (square)

## Critério de sinal

A identidade fornece condições necessárias e suficientes:
[
\begin{aligned}
m_T(e)-m_{T'}(e)>0&\iff N_C(W,B)>N_C(U,W),\\
m_T(e)-m_{T'}(e)=0&\iff N_C(W,B)=N_C(U,W),\\
m_T(e)-m_{T'}(e)<0&\iff N_C(W,B)<N_C(U,W).
\end{aligned}
]

A fórmula é exata, mas não elimina a necessidade de conhecer a distribuição dos acordes comuns entre os componentes. Ela explica o sinal de cada troca, não prevê o sinal apenas a partir das identidades de (e,f,g).

## Verificação na instância computacional

A auditoria AH.7.475 percorre 8.712 árvores geradoras e 1.860.912 testemunhas ordenadas de troca no grafo auxiliar da pesquisa. O cálculo principal confirmou a identidade em todas as testemunhas e encontrou 58 pares distintos de contagens ((N_C(W,B),N_C(U,W))). A homologação depende da CI verde e dos testes unitários correspondentes.

## Escopo

O lema é uma identidade de cortes fundamentais e trocas de base em árvores geradoras. Não é um invariante de nó ou enlace, não estabelece uma lei probabilística e não contém, por si só, uma afirmação de novidade bibliográfica.
