# Auditoria da apresentação do módulo de Alexander e exemplo com polinômio trivial

## 1. Referência principal cotejada

Jacob Rasmussen, *Knots, Polynomials, and Categorification*, seção 2.7, “The Seifert Matrix”, pp. 24–26 das notas consultadas, desenvolve a apresentação do módulo por meio das inclusões positiva e negativa da superfície de Seifert.

A exposição:
- identifica (H_1(Y)) com o dual de (H_1(F)) por um emparelhamento de enlace;
- calcula os mapas (i_+) e (i_-) usando os enlaces positivos e negativos;
- mostra que as matrizes desses mapas são transpostas;
- obtém a matriz (V-tV^T) (ou uma forma equivalente, conforme a convenção);
- demonstra simetria e normalização do polinômio.

Referência: J. Rasmussen, *Knots, Polynomials, and Categorification*, IAS/Park City Mathematics Series lecture notes, PDF institucional hospedado na University of Illinois: https://www.rasmusj.web.illinois.edu/PCMINotes.pdf, seção 2.7.

Como segunda referência de apoio para a homologia de recobrimentos cíclicos e a ordem de módulos, foi consultado R. J. Daverman e G. A. Venema, *Embeddings in Manifolds*, Graduate Studies in Mathematics 106, American Mathematical Society, 2009, capítulo 6, especialmente §§6.4–6.5. O texto desenvolve o módulo de Alexander e a independência da ordem do módulo em relação à matriz de apresentação.

## 2. Ajuste da sequência e convenções

A sequência de Mayer–Vietoris do recobrimento empilhado pode ser escrita, conforme a escolha do gerador de deck e a orientação das faces, com a seta
[
t i_+-i_-
quad	ext{ou}quad
i_+-t i_-.
]
Essas duas formas diferem por multiplicação por uma unidade e por reindexação da transformação de deck. A apresentação de Rasmussen usa a forma que conduz a (det(V-tV^T)).

O ponto essencial não é fixar uma escrita universal independente de convenções, mas declarar simultaneamente:
1. qual face é positiva;
2. qual cópia é deslocada por (t);
3. a definição dos índices (V_{ij});
4. se os vetores são tratados como linhas ou colunas.

Com a convenção deste repositório,
[
V_{ij}=operatorname{lk}(a_j^+,a_i),
]
a matriz relevante pode ser tomada como (V-tV^T). A alternativa (V^T-tV) é associada a ela por transposição e substituição/inversão de variável, sem alterar a classe de Alexander após normalização apropriada.

## 3. Emparelhamento que determina (H_1(Y))

Seja (Y) o espaço cortado. O emparelhamento de enlace entre ciclos em (Y) e ciclos em (F) identifica (H_1(Y;mathbb Z)) com o grupo dual de (H_1(F;mathbb Z)). Em particular, se (F) tem gênero (g), ambos são livres de posto (2g).

Escolha bases dualizadas (a_i) e (b_i), com
[
operatorname{lk}(b_i,a_j)=delta_{ij}.
]
Os coeficientes de (i_+(a_j)) são os enlaces que definem (V). Para a face negativa, deslocar um ciclo para o outro lado e usar a simetria do enlace troca os índices; daí surge (V^T).

Esse é o argumento geométrico que faltava na versão inicial, que apenas invocava dualidade de Alexander de forma resumida.

## 4. Exemplo: o pretzel (P(-3,5,7))

As notas de Rasmussen registram (P(-3,5,7)) como exemplo de nó não trivial com polinômio de Alexander igual a (1). Para obter uma verificação matricial explícita, usamos a matriz da superfície canônica de gênero um para pretzels de três parâmetros ímpares, apresentada nas notas de Stanford *Knot Theory*:

[
V=rac12
egin{pmatrix}
q+r&r+1\
r-1&r+s
end{pmatrix}.
]

Substituindo ((q,r,s)=(-3,5,7)):
[
V=rac12
egin{pmatrix}
2&6\
4&12
end{pmatrix}
=
egin{pmatrix}
1&3\
2&6
end{pmatrix}.
]

Então
[
V-tV^T=
egin{pmatrix}
1-t&3-2t\
2-3t&6-6t
end{pmatrix}
]
e
[
det(V-tV^T)
=(1-t)(6-6t)-(3-2t)(2-3t)=t.
]

Como (t) é unidade em (mathbb Z[t,t^{-1}]), a classe normalizada é
[
oxed{Delta_{P(-3,5,7)}(t)=1.}
]

A matriz também satisfaz
[
V-V^T=
egin{pmatrix}0&1\-1&0end{pmatrix},
qquad det(V-V^T)=1,
]
como esperado para uma superfície de Seifert de um nó.

**Interpretação:** o polinômio de Alexander não distingue esse nó do nó trivial. Isso não implica que sejam isotópicos. A não trivialidade de (P(-3,5,7)) é um fato topológico independente, não demonstrado pelo cálculo do determinante acima.

## 5. Auditoria cruzada

- Rasmussen, seção 2.7, pp. 24–26: apresentação via matriz de Seifert, simetria, normalização e menção explícita a nós não triviais com (Delta=1), incluindo (P(-3,5,7)).
- Daverman–Venema, *Embeddings in Manifolds*, capítulo 6, §§6.4–6.5: recobrimento cíclico infinito, módulo de Alexander, ordem do módulo e propriedades do polinômio.
- Stanford, *Knot Theory*, seção sobre matrizes de Seifert para pretzels de três parâmetros ímpares: matriz canônica e fórmula usada no cálculo de (P(-3,5,7)).

As fontes concordam quanto ao resultado. As convenções de transposição e variável diferem entre textos; o resultado final (1) é insensível a essas diferenças.

## 6. Estatuto lógico

**Demonstrado por cálculo exato:** para a matriz indicada, (det(V-tV^T)=t), logo a classe de Alexander é (1).

**Sustentado por referência:** a matriz é a matriz de Seifert da superfície canônica do pretzel, e o exemplo é um nó não trivial.

**Não demonstrado aqui:** uma prova autônoma de que o pretzel é não trivial; isso requer outro invariante ou argumento topológico.

**Conclusão:** o exemplo mostra concretamente que (Delta_K=1) não caracteriza o nó trivial. Não há alegação de novidade.
