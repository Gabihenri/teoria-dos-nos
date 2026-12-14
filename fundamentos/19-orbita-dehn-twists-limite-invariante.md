# Órbita de Dehn twists e limite de detecção do invariante de multicurvas

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** proposição formal demonstrada; existência de par não isotópico com mesmo invariante nesta órbita não estabelecida.

## 1. Ação e naturalidade

Seja \(T\) um tangle de Conway apontado e \(G=\operatorname{Mod}(S^2_{4,*})\). Seja
\[
\mathcal I(T)=\widetilde{\operatorname{Kh}}(T)
\]
o invariante de multicurvas, considerado com suas decorações e graduações na convenção da teoria.

A naturalidade sob a ação de \(G\) significa
\[
\mathcal I(g\cdot T)=g\cdot\mathcal I(T).
\]
Considere um elemento \(g\in G\) e suponha que
\[
g\cdot\mathcal I(T)=\mathcal I(T).
\]
Então
\[
\mathcal I(g\cdot T)=\mathcal I(T).
\]

Portanto, \(T\) e \(g\cdot T\) têm o mesmo invariante de multicurvas.

## 2. Proposição — indistinguibilidade na órbita estabilizada

Se \(g\in\operatorname{Stab}_G(\mathcal I(T))\), então o invariante \(\mathcal I\) não distingue \(T\) de \(g\cdot T\).

**Demonstração.** É a igualdade anterior, consequência direta da naturalidade. \(\square\)

A proposição não afirma que \(T\) e \(g\cdot T\) sejam não isotópicos. Para obter um par genuinamente distinto, seria necessário provar separadamente
\[
g\cdot T\not\sim T.
\]
A igualdade de um invariante não prova a desigualdade de classes topológicas.

## 3. Aplicação ao Dehn twist

O artigo de Kotelskiy–Lidman–Moore–Watson–Zibrowius, seção 2.4, Figura 5 e texto associado, afirma que a componente racional \(\mathbf r_n(0)\) é invariante sob o Dehn twist que intercambia os dois pontos inferiores. Denote esse twist por \(\tau\).

Se um invariante completo de um tangle for composto por componentes e decorações todas preservadas por \(\tau\), então
\[
\tau\mathcal I(T)=\mathcal I(T)
\quad\Longrightarrow\quad
\mathcal I(\tau T)=\mathcal I(T).
\]

A hipótese precisa ser verificada para a multicurva inteira. A invariância de uma componente isolada \(\mathbf r_n(0)\) não implica a invariância das demais componentes, nem da multicurva completa.

## 4. Três perguntas que não podem ser confundidas

1. **Simetria de uma componente:** \(\tau(C)=C\).
2. **Simetria do invariante completo:** \(\tau\mathcal I(T)=\mathcal I(T)\).
3. **Simetria topológica do tangle:** \(\tau T\sim T\).

A primeira não implica a segunda. A segunda implica igualdade dos invariantes de \(T\) e \(\tau T\), mas não implica a terceira sem um resultado de completude que não foi estabelecido aqui.

## 5. Como provar que a órbita contém tangles distintos

Para produzir o exemplo solicitado, seria necessário escolher \(T\) e \(\tau\) e provar:
\[
\mathcal I(\tau T)=\mathcal I(T),
\qquad
\tau T\not\sim T.
\]

Candidatos a detectar a segunda desigualdade:
- grupo fundamental do complemento com estrutura periférica marcada;
- cobertura dupla ramificada, incluindo a ação periférica e a involução de deck;
- decomposição JSJ ou geometrização do complemento, quando aplicável;
- invariantes de tangle mais fortes, comparados com as marcações de fronteira.

Apenas comparar grupos fundamentais abstratos não basta: a estrutura periférica e a identificação da fronteira fazem parte do problema relativo.

## 6. Resultado e lacuna atual

Está demonstrado que a simetria da multicurva completa força indistinguibilidade por esse invariante ao longo da órbita do grupo de mapeamento.

Ainda não foi construído um tangle não racional \(T\) para o qual o Dehn twist preserve a multicurva completa e, simultaneamente, \(\tau T\not\sim T\). Também não se demonstrou que tal exemplo exista.

A lacuna é concreta e verificável: encontrar um tangle com estabilizador do invariante maior que o estabilizador topológico do tangle.

## Referência

A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), 2903–2930. DOI: https://doi.org/10.1007/s00208-023-02697-5. Seção 2.2 (naturalidade), seção 2.4 e Figura 5 (invariância de \(\mathbf r_n(0)\) sob o Dehn twist).


## 7. Restrição para uma simetria parabólica

Em \(G=\operatorname{PSL}(2,\mathbb Z)\), um elemento parabólico não trivial é conjugado a \(z\mapsto z+k\), \(k\ne0\). Ele tem exatamente um ponto fixo em \(\mathbb Q\mathbb P^1\). Todo outro ponto racional tem órbita infinita.

Como \(\widetilde{\mathrm{Kh}}(T)\) tem um número finito de componentes e cada componente tem uma inclinação racional, segue:

**Lema.** Se um elemento parabólico estabiliza a multicurva completa \(\widetilde{\mathrm{Kh}}(T)\), então todas as inclinações das componentes são iguais ao único ponto fixo racional do elemento.

**Demonstração.** A ação preserva o conjunto finito de inclinações. A órbita de cada inclinação contida nesse conjunto é finita. Um elemento parabólico não trivial de \(\operatorname{PSL}(2,\mathbb Z)\) não tem órbitas racionais finitas fora de seu ponto fixo. Logo todas as inclinações são o ponto fixo. \(\square\)

**Consequência parcial.** Se, além disso, todas as componentes forem de tipo racional, o Teorema 3.1 de Kotelskiy–Lidman–Moore–Watson–Zibrowius implica que \(T\) é split: após conjugação da inclinação fixa para 0, todas as componentes devem ser \(\mathbf r_1(0)\), com os deslocamentos de graduação permitidos pelo teorema. Isso elimina a construção de um contraexemplo nessa subclasse.

A hipótese “todas as componentes são de tipo racional” é essencial. O teorema de splitness não diz que uma multicurva contendo componentes especiais \(\mathbf s_{2n}\), mesmo todas na mesma inclinação, representa um tangle split.

## 8. Auditoria de exemplos publicados

A Tabela 1 de Kotelskiy–Watson–Zibrowius, “Thin links and Conway spheres” (Compositio Math. 160 (2024), 1467–1524), lista:
- \(P_{2,-3}\): \(\mathbf s_4(\infty)\) e \(\mathbf r_1(-2)\);
- \(P_{2,-2}\): \(\mathbf r_1(2)\) e \(\mathbf r_1(-2)\);
- \(T_{4_1}\): \(\mathbf s_4(\infty)\) e \(\mathbf r_1(4)\).

Nenhum desses exemplos tem conjunto de inclinações unitário; portanto, nenhum fornece a simetria parabólica buscada.

A Tabela 2 apresenta \(T_a\), com componentes especiais nas inclinações \(2,1,0\) e componente racional na inclinação \(1/2\); e \(T_b\), com componentes especiais em \(\infty,4\) e racional em \(15/4\). Também não são exemplos: suas inclinações não formam um conjunto fixo por um elemento parabólico.

**Lacuna refinada.** Procurar um tangle não split cujo invariante completo tenha todas as componentes na mesma inclinação fixa e inclua pelo menos uma componente especial. A existência de tal multicurva como invariante de um tangle, sua simetria completa (incluindo graduações) e a não equivalência do tangle torcido ainda precisam ser demonstradas.
