# Etapa 132 — Auditoria geométrica da simetria periódica e dos extremos de T₄₁ — 14/12/2026

## 1. Pergunta

A Etapa 131 determinou que a simetria não trivial do tangle quociente atua nos quatro extremos como uma dupla transposição. Esta etapa procura identificar os pares concretos a partir dos diagramas tridimensionais do figure-eight e verificar como a simetria periódica se relaciona com as duas inversões fortes.

## 2. Leitura primária da Figura 1.6 de Snape

A tese de Michael Snape, §1.1.2, descreve a Figura 1.6 como um diagrama tridimensional do figure-eight que passa pelo plano vermelho em quatro pontos. O texto identifica:
- a simetria periódica de ordem dois como rotação de \(\pi\) em torno de um eixo que atravessa o centro do plano vermelho;
- a simetria anfiquiral positiva de ordem quatro como rotação de \(\pi/2\) em torno do mesmo eixo, seguida de reflexão no plano vermelho;
- duas inversões fortes como rotações de \(\pi\) em torno dos eixos numerados 2 e 4;
- duas simetrias anfiquirais negativas como rotações de \(\pi\) em torno dos eixos 1 e 3, seguidas de reflexão no plano vermelho.

A Figura 1.6, portanto, é uma representação simultânea de várias simetrias do nó. Ela não é, por si só, um diagrama do tangle quociente: os quatro pontos em que o nó atravessa o plano vermelho não são automaticamente os quatro extremos do tangle obtido ao quocientar por uma inversão forte.

Referência e localização:
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, University of Glasgow, 2018, §1.1.2, Figura 1.6, pp. 11–12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf

## 3. Duas noções de equivalência das inversões

Snape define equivalência de pares fortemente invertíveis por um homeomorfismo **que preserva a orientação de \(S^3\)** e conjuga as involuções. Assim, equivalência de inversões não é simplesmente conjugação no grupo completo de simetrias, sem controle da orientação ambiente.

O texto distingue:
- duas inversões que aparecem na Figura 1.6 e que são relacionadas pela simetria ali descrita;
- duas inversões não equivalentes, apresentadas na Figura 1.8 e novamente na Figura 1.9;
- para o figure-eight, exatamente duas classes de inversão forte, conforme a Proposição 1.2.8 de Sakuma, pois o nó é hiperbólico e tem período cíclico de ordem dois.

Na especialização 2-bridge, a Proposição 1.2.11 e o Exemplo 1.2.12 de Snape recuperam os dois diagramas:
\[
I_1(2;1),\qquad I_1(-2;-1),
\]
que correspondem à expansão contínua \([2,2]\) de \(4_1=S(5,2)\).

**Cuidado de convenção:** a frase de Snape sobre a conjugação das duas inversões exibidas na Figura 1.6 não deve ser usada para identificar aquelas duas figuras com as duas classes inequivalentes da Figura 1.8. São contextos diagramáticos diferentes. A distinção é essencial para não concluir incorretamente que o figure-eight tem uma única classe de inversão forte.

Fontes:
- Snape, §1.2.1, especialmente Definição 1.2.1, pp. 16–17; Figuras 1.8–1.9, pp. 18–19; Proposição 1.2.8; Proposição 1.2.11 e Exemplo 1.2.12, pp. 19–22.
- Sakuma, “On Strongly Invertible Knots”, Proposição 3.1 e Proposição 3.6.

## 4. O que a Figura 1.6 permite — e o que não permite — transportar

A Figura 1.6 permite identificar geometricamente a simetria periódica \(r^2\) como uma rotação de meia-volta no modelo tridimensional e localizar os eixos de inversão desenhados. Com isso, ela dá uma realização concreta aos elementos do grupo \(D_4\) já usados na Etapa 131.

Mas a figura não fornece:
1. uma identificação dos quatro extremos do tangle \(T_{4_1}\) com quatro pontos nomeados do toro periférico;
2. um homeomorfismo marcado entre o toro periférico do recobrimento e a fronteira da bola quociente;
3. uma correspondência entre os quatro pontos do plano vermelho e os quatro punctures da esfera de fronteira do tangle;
4. a direção de Sakuma, isto é, o half-axis escolhido e sua orientação;
5. o puncture especial \(*\) da parametrização \(S^2_{4,*}\) de KWZ.

A contagem “quatro pontos” aparece em dois lugares geométricos distintos: interseção do nó com o plano vermelho e extremos do tangle quociente. Sem um mapa explícito entre essas estruturas, não se pode identificar os conjuntos ponto a ponto.

## 5. Auditoria da ação nos extremos

A Etapa 131 mostrou, no modelo do toro periférico, que a simetria periódica \(r^2\), por ser livre na fronteira do exterior e de ordem dois, atua nos quatro pontos fixos da involução forte como uma dupla transposição. O resultado é independente da rotulagem:
\[
\sigma=(ab)(cd).
\]

A leitura da Figura 1.6 não determina, com os dados atualmente recuperados, se os pares \(\{a,b\}\), \(\{c,d\}\) correspondem:
- aos dois extremos de cada arco fixo do exterior; ou
- a extremos pertencentes a arcos fixos diferentes.

Essa distinção é justamente a informação que permitiria decidir se \(r^2\) preserva individualmente os dois arcos fixos ou os permuta. A figura mostra os eixos no modelo do nó, mas não desenha o recorte tubular do nó nem a fronteira do quociente com os quatro extremos rotulados.

Portanto, o resultado da Etapa 131 permanece válido como tipo de ciclo, mas a identificação concreta dos pares continua **não determinada**.

## 6. Relação com a direção de Sakuma e o puncture especial

Para uma inversão fixa, a direção de Sakuma escolhe um dos dois half-axes e o orienta. Após remover uma vizinhança tubular do nó, o half-axis torna-se um dos arcos fixos no exterior. Seu extremo inicial no quociente é o candidato natural ao puncture distinguido.

A Etapa 132 não encontra na Figura 1.6 ou nas Figuras 1.8–1.9 a escolha concreta desse half-axis para a entrada \(T_{4_1}\) do atlas kht++. A palavra de Morse e os vetores de orientação do atlas, auditados na Etapa 129, não contêm essa informação.

A cadeia de identificação ainda necessária é:
\[
\text{eixo orientado de Sakuma}
\longrightarrow
\text{arco fixo no exterior}
\longrightarrow
\text{extremo do tangle}
\longrightarrow
* \in S^2_{4,*}.
\]
Cada seta exige um mapa geométrico ou uma convenção explícita. Não se deve substituir essa cadeia por uma leitura visual isolada de uma figura.

## 7. Resultado e classificação

- **Fato publicado:** a Figura 1.6 de Snape descreve a simetria periódica como meia-volta em torno do eixo que atravessa o centro do plano vermelho e localiza duas inversões fortes nos eixos 2 e 4.
- **Fato publicado:** o figure-eight tem duas classes inequivalentes de inversões fortes; os modelos 2-bridge são \(I_1(2;1)\) e \(I_1(-2;-1)\).
- **Correção de escopo:** as inversões mostradas na Figura 1.6 não devem ser confundidas com as duas classes inequivalentes mostradas nas Figuras 1.8–1.9.
- **Resultado anterior preservado:** a simetria periódica induz uma dupla transposição nos quatro extremos do tangle quociente.
- **Não determinado:** a dupla transposição rotulada nos quatro extremos do diagrama kht++.
- **Não determinado:** se a simetria periódica preserva cada arco fixo ou permuta os dois arcos fixos no exterior.
- **Não determinado:** a direção de Sakuma e o puncture especial escolhido por KWZ para \(T_{4_1}\).
- **Sem alegação de originalidade ou prioridade.**

## 8. Próximo passo

A Etapa 133 deve construir um modelo de recobrimento com coordenadas no toro periférico e representar explicitamente as duas involuções. O objetivo é calcular a ação afim de \(h\) e \(r^2\) nos quatro pontos de \(T^2[2]\), fixar uma base meridiano-longitude e, então, comparar essa ação com a identificação dos endpoints da apresentação Morse. Se a base periférica ou o levantamento das simetrias não puderem ser recuperados das fontes, a lacuna será declarada e não serão atribuídos rótulos artificiais.

## 9. Referências

- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §1.1.2, Figura 1.6, §1.2.1, Figuras 1.8–1.9, Proposições 1.2.8 e 1.2.11, Exemplo 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), 176–196, Kinokuniya, 1986; Proposições 3.1 e 3.6. https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), §7.6. https://doi.org/10.1112/S0010437X24007152
- Diário de pesquisa, Etapas 123–131.
