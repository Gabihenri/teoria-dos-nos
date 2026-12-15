# Etapa 125 — Eixos de Sakuma e limites da identificação dos extremos do figure-eight — 14/12/2026

## 1. Pergunta

Comparar diretamente as Figuras 2.5(a) e 3.2(1) de Sakuma (1986), e verificar até onde elas permitem identificar os eixos das duas inversões fortes do figure-eight com os extremos do tangle quociente usado por KWZ e pelo atlas kht++.

## 2. Fonte primária e conferência visual

M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), pp. 176–196, Kinokuniya, 1986.

PDF do autor: https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf

Foram inspecionadas diretamente:
- Figura 2.5(a), p. 184 (página 9 do PDF): modelos I₁(α₁,…,αₙ;c₁,…,cₙ), com caixas de meias-torções e eixo central indicado;
- Figura 3.2(1), p. 188 (página 13 do PDF): ação das isometrias no caso q² ≢ 1 (mod p), com eixos α, β e γ.

A legenda da Figura 2.5(a) define uma caixa b como b *right-hand half twists*. A figura contém as caixas superiores −cₙ, −c₁, α₁, −c₁, −cₙ e a caixa inferior αₙ; a linha central vertical é desenhada com seta e traço de eixo.

## 3. Especialização ao figure-eight

Para 4₁ = K(5,2), temos 5/2 = [2,2] e 2² = 4 ≢ 1 (mod 5). Pela Proposição 3.6(1), os dois modelos são:
\[
I_1(2;1),\qquad I_1(-2;-1).
\]

Como n=1, em cada modelo as quatro caixas laterais têm rótulo −c₁ e as caixas centrais superior e inferior têm rótulo α₁. Portanto:
- I₁(2;1): quatro caixas laterais −1 e duas caixas centrais +2;
- I₁(−2;−1): quatro caixas laterais +1 e duas caixas centrais −2.

A Figura 2.5(a) representa cada modelo com o eixo central vertical. Ela fornece uma construção diagramática específica de cada par (K,h), mas não dá rótulos persistentes para os quatro pontos da fronteira do tangle quociente.

## 4. O conteúdo correto da Figura 3.2(1)

A Proposição 3.6 e sua prova estabelecem que, no caso q² ≢ 1 (mod p), o grupo de isometrias orientadas tem apresentação dihedral com f de ordem 2 e h²=1; as duas involuções que invertem a orientação do nó são h e fh, e são inequivalentes.

Na Figura 3.2(1), Sakuma representa:
\[
h=\text{rotação de }\pi\text{ em torno de }\alpha,
\qquad
fh=\text{rotação de }\pi\text{ em torno de }\beta,
\]
e
\[
f=\text{rotação de }\pi\text{ em torno de }\gamma.
\]

A legenda da figura dá como exemplo q/p=[2,4,6,2], não [2,2]. Assim:
- a estrutura algébrica do caso q² ≢ 1 aplica-se ao figure-eight;
- a figura ilustra os eixos α, β e γ para essa classe de simetria;
- não é um diagrama específico do figure-eight e não pode ser copiada como se fosse sua realização geométrica.

A fonte não fornece, junto à Proposição 3.6, uma identificação explícita dizendo que o primeiro modelo listado I₁(2;1) é h e o segundo I₁(−2;−1) é fh. A ordem dos modelos na proposição, isoladamente, não autoriza essa atribuição.

## 5. Correspondência que está estabelecida

Pela Etapa 124, KWZ21b declara que os sobrescritos 1 e 2 seguem a convenção de numeração de Sakuma. Portanto:
\[
I_1(2;1)\leftrightarrow4_1^1,
\qquad
I_1(-2;-1)\leftrightarrow4_1^2.
\]

Essa correspondência entre os modelos e os índices está estabelecida. Mas a correspondência entre os índices e os nomes de eixo α ou β não está.

Em termos lógicos, são afirmações distintas:
1. qual construção I₁ corresponde a 4₁¹ ou 4₁² — determinado;
2. qual involução geométrica h ou fh é representada por cada construção — não identificado explicitamente na fonte consultada;
3. qual é a identificação pontual dos quatro extremos do tangle quociente — não determinado.

## 6. Por que os quatro extremos ainda não foram identificados

A strong inversion é uma involução do par (S³,K), cujo conjunto fixo é um círculo que encontra o nó em dois pontos. Ao passar ao exterior do nó e tomar o quociente ramificado, obtém-se um tangle de quatro extremidades.

Os dois pontos de interseção do eixo com K não são, por si sós, uma rotulagem dos quatro punctures da esfera de fronteira do tangle. Para fazer essa identificação, seria necessário registrar:
- a vizinhança tubular equivariantemente removida do nó;
- a bola quociente e sua fronteira;
- os quatro pontos de interseção dos arcos de ramificação com a fronteira;
- a ordem cíclica desses pontos;
- a identificação com os dois arcos parametrizadores de KWZ;
- o puncture distinguido (*).

A Figura 2.5(a) não apresenta essa marcação. A Figura 3.2(1) mostra os eixos de simetria em um modelo esquemático, mas tampouco apresenta a parametrização apontada de KWZ.

A auditoria do kht++ registrada na Etapa 119 também é relevante: a classe Tangle e as palavras de Morse não armazenam o puncture distinguido. Os dados de orientação dos extremos superiores não suprem essa informação.

## 7. Confronto com KWZ24 §7.6–7.8

KWZ24, §7.6, p. 1517, afirma que o exterior do figure-eight é o recobrimento duplo ramificado de um tangle T₄₁ e que a escolha da outra strong inversion produz o tangle mirror.

KWZ24, §7.8, p. 1518, afirma que T_b é a soma de duas cópias de T₄₁, após girar uma delas por π/2.

O texto e os diagramas publicados não especificam o transporte marcado dos quatro punctures, dos arcos parametrizadores e do puncture especial na rotação. Isso confirma o limite já documentado nas Etapas 60, 87 e 98.

Não se pode deduzir a matriz efetiva da rotação em Mod(S²₄,*) a partir apenas da frase “rotating one of them by π/2”. Tampouco se pode identificar a rotação com a operação mirror que relaciona os dois tangles provenientes das duas inversões fortes.

## 8. Resultado e classificação

- **Fato publicado e conferido visualmente:** Figura 2.5(a) apresenta os modelos I₁ com caixas de torção e eixo central vertical.
- **Fato publicado:** para 4₁=K(5,2), as duas construções são I₁(2;1) e I₁(−2;−1).
- **Fato publicado:** no caso q² ≢ 1, as duas involuções são h e fh; na Figura 3.2(1), seus eixos são α e β, respectivamente.
- **Conclusão estabelecida:** os modelos I₁(2;1) e I₁(−2;−1) correspondem a 4₁¹ e 4₁², respectivamente, pela convenção de numeração declarada em KWZ21b.
- **Não determinado:** qual dos dois modelos corresponde a h e qual corresponde a fh; Sakuma não explicita essa atribuição na passagem consultada.
- **Não determinado:** identificação pontual dos quatro extremos e do puncture distinguido no tangle quociente de cada inversão.
- **Não determinado:** mapa marcado da rotação de §7.8 e sua matriz em Mod(S²₄,*).
- **Sem alegação de originalidade ou prioridade.** Pesquisa em andamento; bibliografia preliminar.

## 9. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), 176–196, Kinokuniya, 1986; Figura 2.5(a), Proposição 3.6, Figura 3.2(1).
- A. Kotelskiy, L. Watson, C. Zibrowius, “Khovanov homology and strong inversions”, *The Open Book Series* 5 (2022), 223–242, seção 4.
- A. Kotelskiy, L. Watson, C. Zibrowius, “Thin links and Conway spheres”, *Compositio Mathematica* 160 (2024), 1467–1524, §§7.6–7.8.
- KWZ19, “Immersed Curves in Khovanov Homology”, Definition 1.11, §1.4, Theorem 1.13 e Theorem 4.21.
- Diário de pesquisa, Etapas 60, 85, 87, 98, 107, 119 e 124.
