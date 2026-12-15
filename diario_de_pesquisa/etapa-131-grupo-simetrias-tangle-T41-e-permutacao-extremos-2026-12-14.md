# Etapa 131 — Grupo de simetrias do tangle T₄₁ e permutação dos extremos — 14/12/2026

## 1. Objetivo

Determinar quais permutações dos quatro extremos do tangle quociente \(T_{4_1}\) podem ser realizadas por auto-homeomorfismos do tangle, usando o grupo de simetrias do complemento do nó figura-oito e o levantamento pelo recobrimento duplo ramificado.

A conclusão será formulada para a classe de equivalência do tangle sem apontamento. O apontamento \(*\) será tratado depois como estrutura adicional.

## 2. Dado publicado: grupo de simetrias do figure-eight

Michael Snape, *Homological Invariants of Strongly Invertible Knots* (tese de doutorado, University of Glasgow, 2018), §1.1.3, Example 1.1.40, calcula com SnapPea:
\[
\operatorname{Sym}(4_1)\cong D_4
\]
com apresentação
\[
D_4=\langle r,s\mid r^4=s^2=1,\;srs=r^{-1}\rangle.
\]
A tese enumera:
\[
D_4=\{1,r,r^2,r^3,s,sr,sr^2,sr^3\}.
\]
Na convenção adotada ali, \(r,r^3\) são simetrias anfiquirais positivas de ordem quatro, \(r^2\) é a simetria periódica de ordem dois, \(s,sr^2\) são as duas inversões fortes e \(sr,sr^3\) são simetrias anfiquirais negativas de ordem dois.

A mesma tese explica que, para um nó hiperbólico, o grupo de simetrias é identificado com o grupo de classes de mapeamento do exterior e com o grupo de isometrias da estrutura hiperbólica completa. Assim, o cálculo de \(D_4\) é um dado topológico do exterior, não apenas uma simetria visual de um diagrama.

Fonte primária consultada:
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, University of Glasgow, 2018, §1.1.3, pp. 12–16, em particular Example 1.1.40 e Example 1.1.46: https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf

## 3. Cálculo do centralizador de uma inversão forte

Fixemos primeiro \(h=s\). Pela relação \(srs=r^{-1}\), temos:
\[
r^k s r^{-k}=s r^{-2k}.
\]
Logo \(r^k\) comuta com \(s\) exatamente quando \(r^{2k}=1\), isto é, quando \(k\) é par.

Os elementos da forma \(sr^j\) comutam com \(s\) exatamente quando \(j\) é par. Portanto:
\[
C_{D_4}(s)=\{1,r^2,s,sr^2\}
=\langle r^2,s\rangle
\cong \mathbb Z_2\times\mathbb Z_2.
\]

Para a outra inversão forte \(h'=sr^2\), o mesmo cálculo dá:
\[
C_{D_4}(sr^2)=\{1,r^2,s,sr^2\}.
\]
Assim, o centralizador é o mesmo para as duas inversões fortes.

Em particular, o centralizador não contém \(r,r^3,sr,sr^3\). Nenhuma dessas quatro classes de simetria pode levantar uma auto-equivalência do tangle que comute com a involução fixada.

## 4. Do centralizador ao grupo de simetrias do tangle

Seja \(E= S^3\setminus\operatorname{int}\nu(4_1)\) o exterior do figure-eight, e seja \(h\) a involução forte escolhida. O quociente orbifold \(E/\langle h\rangle\) tem espaço subjacente uma bola \(B^3\), com conjunto de ramificação um tangle de dois arcos; é o tangle \(T_{4_1}\) de KWZ24, §7.6.

Uma auto-equivalência do par \((B^3,T_{4_1})\) preserva o conjunto de ramificação e, portanto, levanta ao recobrimento duplo ramificado \(E\). Como o grupo de deck é \(\langle h\rangle\cong\mathbb Z_2\), o levantamento normaliza esse grupo. Como ele tem ordem dois, normalizar \(\langle h\rangle\) equivale a centralizar \(h\).

Consequentemente, o levantamento identifica as auto-equivalências do par com as classes de mapeamento do orbifold quociente. O quociente por \(\langle h\rangle\) aparece porque os dois levantamentos diferem pela transformação de deck, que desce à identidade.

A estrutura hiperbólica completa do exterior é preservada por \(h\), pois, pelo teorema de rigidez, a classe de mapeamento de \(h\) é representada por uma isometria. Logo o quociente é um orbifold hiperbólico de volume finito. A rigidez de Mostow–Prasad para orbifolds implica que suas classes de mapeamento são representadas por isometrias. O grupo de isometrias do quociente é, portanto,
\[
N_{\operatorname{Isom}(E)}(\langle h\rangle)/\langle h\rangle
=C_{\operatorname{Isom}(E)}(h)/\langle h\rangle.
\]
A igualdade entre normalizador e centralizador vale porque \(\langle h\rangle\) tem ordem dois.

Usando \(\operatorname{Isom}(E)\cong D_4\) e o cálculo da seção anterior:
\[
C_{D_4}(h)/\langle h\rangle
=\{[1],[r^2]\}
\cong\mathbb Z_2.
\]

A classe \(r^2\) efetivamente centraliza \(h\), preserva o conjunto de ramificação e desce ao quociente. Ela fornece a classe não trivial do grupo de isometrias do orbifold. Assim, a igualdade não é apenas uma cota superior: o grupo de classes de mapeamento do tangle não apontado é exatamente:
\[
\boxed{\operatorname{MCG}(B^3,T_{4_1})\cong\mathbb Z_2.}
\]

A conclusão usa a propriedade de levantamento do recobrimento ramificado e a identificação do grupo de classes de mapeamento do exterior com \(D_4\). A extensão de uma auto-equivalência do tangle ao recobrimento preserva a estrutura periférica e a inclinação meridiana, de modo que a classe levantada pertence ao grupo de simetrias do exterior.

## 5. Ação da involução não trivial nos quatro extremos

Resta determinar o tipo de ciclo da ação induzida por \(r^2\) nos quatro extremos.

A simetria \(r^2\) é a simetria periódica de ordem dois do figure-eight. Seu conjunto fixo é uma circunferência disjunta do nó. Escolhendo a vizinhança tubular suficientemente pequena, \(r^2\) age sem pontos fixos no toro periférico \(\partial E\).

A involução forte \(h\) age no toro periférico como a involução hipelíptica; seu conjunto fixo consiste nos quatro pontos que descem aos quatro extremos do tangle. Como \(r^2\) comuta com \(h\), preserva esse conjunto de quatro pontos.

Uma involução orientável e sem pontos fixos no toro, quando realizada por uma isometria da métrica plana da cúspide, é uma translação não trivial de ordem dois. Os quatro pontos fixos de \(h\) formam um torsor para o subgrupo de 2-torção do toro: no modelo afim, a involução hipelíptica tem parte linear \(-I\), e seu conjunto de pontos fixos é uma classe lateral de \(T^2[2]\). A translação por um elemento não nulo de \(T^2[2]\) não fixa nenhum desses quatro pontos e os divide em dois pares.

Assim, a permutação induzida nos quatro extremos tem tipo:
\[
\boxed{(ab)(cd)}
\]
para algum emparelhamento dos quatro extremos.

O tipo de ciclo é determinado, mas a identificação nominal dos pares \(\{a,b\}\) e \(\{c,d\}\) depende de uma rotulagem geométrica dos extremos no diagrama de \(T_{4_1}\). As fontes e os dados kht++ auditados nas Etapas 128–129 não fornecem essa rotulagem compatível com a identificação marcada de KWZ. Não atribuiremos nomes aos pares sem essa informação.

## 6. Consequência para o tangle apontado

O grupo não apontado tem somente duas classes:
\[
\{1,\sigma\},\qquad \sigma=(ab)(cd).
\]
Como \(\sigma\) não fixa nenhum dos quatro extremos, nenhuma simetria não trivial do tangle não apontado preserva um extremo distinguido individualmente.

Portanto, para qualquer escolha de \(*\), o estabilizador do apontamento dentro do grupo de simetrias geométricas calculado é trivial:
\[
\boxed{\operatorname{Stab}_{\operatorname{MCG}(B^3,T_{4_1})}(*)=\{1\}.}
\]

Isso não identifica qual extremo KWZ efetivamente marcou como especial. Estabelece algo diferente: uma vez escolhido um extremo, a única simetria não trivial do tangle não apontado não preserva essa escolha.

## 7. Relação com as duas inversões fortes

KWZ24, §7.6, afirma que as duas inversões fortes do figure-eight dão tangles mirror um do outro. A análise acima é feita para uma inversão fixada. O cálculo do centralizador é igual para \(s\) e \(sr^2\), de modo que o resultado abstrato \(\mathbb Z_2\) e o tipo de ciclo duplo-transposição valem para ambos os quocientes.

A equivalência por mirror entre os dois tangles não deve ser confundida com um automorfismo interno do mesmo tangle que preserve a orientação da bola e a marcação de fronteira. O mapa que identifica os dois quocientes pode inverter a orientação ambiente e não pertence, por isso, ao grupo de automorfismos de um único tangle orientado.

## 8. Resultado e classificação

- **Fato publicado:** \(\operatorname{Sym}(4_1)\cong D_4\), com geradores e classificação das simetrias descritos por Snape, §1.1.3.
- **Dedução algébrica:** para qualquer uma das duas inversões fortes \(h=s,sr^2\), \(C_{D_4}(h)=\{1,r^2,h,r^2h\}\).
- **Dedução via recobrimento ramificado:** o grupo de classes de mapeamento do tangle quociente não apontado é \(\mathbb Z_2\), gerado pela descida da simetria periódica \(r^2\).
- **Dedução periférica:** a ação não trivial em quatro extremos é uma dupla transposição, sem pontos fixos.
- **Dedução:** o estabilizador de qualquer extremo individual no grupo geométrico do tangle é trivial.
- **Não determinado:** quais pares de extremos são trocados, pois falta uma rotulagem compatível com a identificação marcada de \(S^2_{4,*}\).
- **Não determinado:** qual dos quatro extremos KWZ efetivamente escolheu como \(*\).
- **Sem alegação de originalidade ou prioridade:** o grupo \(D_4\) é publicado; a passagem ao centralizador, ao quociente e à ação nos extremos é a dedução desenvolvida nesta etapa.

## 9. Próximo passo

A Etapa 132 deve construir uma rotulagem explícita dos quatro pontos no toro periférico e transportar a ação de \(r^2\) ao diagrama de \(T_{4_1}\). O alvo é identificar o emparelhamento exato da dupla transposição e, em seguida, comparar essa ação com a direção de Sakuma e com a marcação de \(S^2_{4,*}\). A reconstrução deverá ser conferida com a palavra de Morse e com as figuras de KWZ, sem usar apenas a aparência do desenho.

## 10. Referências

- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, §1.1.3, Examples 1.1.40 e 1.1.46. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), §7.6. https://doi.org/10.1112/S0010437X24007152
- J. Purcell, *Hyperbolic Knot Theory*, §6.1, Teoremas 6.1–6.2, para a forma de Mostow–Prasad usada na passagem de classes de homeomorfismos a isometrias. https://www.math.unl.edu/~mbrittenham2/classwk/990s19/public/purcell.-.hyperbolic.knot.theory.pdf
- A. Lobb e L. Watson, “A refinement of Khovanov homology”, arXiv:1908.00082, Figura 8 e discussão das duas inversões fortes do figure-eight. https://arxiv.org/abs/1908.00082
- Diário de pesquisa, Etapas 60, 119–130.
