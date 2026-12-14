# Estabilizador trivial do tangle pretzel \(P(2,-3)\) via multicurvas de Khovanov

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** demonstração condicionada às convenções de tangle apontado e equivalência relativa explicitadas abaixo.

## 1. Objeto e grupo de ação

Considere o tangle pretzel de Conway \(P_{2,-3}\), com quatro extremidades e uma extremidade distinguida \(*\), no sentido usado por Kotelskiy–Lidman–Moore–Watson–Zibrowius. Escreva
\[
S^2_{4,*}=S^2\setminus\{\text{quatro extremidades}\}.
\]
O grupo de mapeamento que fixa a extremidade distinguida é
\[
\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z).
\]
A ação é a ação modular nas inclinações \(\mathbb QP^1\). O grupo puro que fixa individualmente as quatro extremidades é um subgrupo desse grupo; portanto, uma trivialidade provada no grupo maior implica trivialidade no grupo puro.

A equivalência considerada é a isotopia de tangles que fixa ponto a ponto a fronteira marcada. A escolha de orientação e de extremidade distinguida deve ser mantida durante a ação.

## 2. Dado publicado sobre o invariante

O artigo de Kotelskiy et al., *Cosmetic operations and Khovanov multicurves*, identifica explicitamente, na seção 2.4, o invariante:
\[
\widetilde{\operatorname{Kh}}(P_{2,-3})
=
\mathbf{s}_4(0)\ \cup\ \mathbf{r}_1(1/2),
\]
a menos dos deslocamentos de bigraduação especificados na teoria.

Aqui:
- \(\mathbf{s}_4(0)\) é uma componente de tipo especial, comprimento 4 e inclinação 0;
- \(\mathbf{r}_1(1/2)\) é uma componente de tipo racional, comprimento 1 e inclinação \(1/2\).

O teorema 2.5 do artigo classifica as componentes por tipo, inclinação, comprimento e bigraduação. O teorema 2.6 afirma que um tangle apontado é racional se, e somente se, seu invariante consiste em uma única componente \(\mathbf r_1(p/q)\). Como o invariante acima tem duas componentes, de tipos distintos, \(P_{2,-3}\) não é racional.

## 3. Lema — estabilizador de duas inclinações distintas

Em \(PSL(2,\mathbb Z)\), o estabilizador de uma inclinação racional é um subgrupo parabólico cíclico infinito. Se \(x\ne y\) são duas inclinações racionais, então
\[
\operatorname{Stab}(x)\cap\operatorname{Stab}(y)=\{1\}.
\]

**Demonstração.** Conjugando, podemos supor \(x=\infty\). Seu estabilizador é conjugado ao grupo de translações
\[
\left\{\begin{bmatrix}1&n\\0&1\end{bmatrix}:n\in\mathbb Z\right\}
\]
em \(PSL(2,\mathbb Z)\). Um elemento não identidade desse grupo tem \(\infty\) como único ponto fixo em \(\mathbb{RP}^1\). Portanto não pode fixar também \(y\ne\infty\). \(\square\)

## 4. Teorema — estabilizador efetivo trivial

Seja \([f]\in\operatorname{Mod}(S^2_{4,*})\) uma classe que estabiliza o tangle apontado \(P_{2,-3}\). Pela naturalidade do invariante de multicurvas sob a ação do grupo de mapeamento,
\[
f\big(\widetilde{\operatorname{Kh}}(P_{2,-3})\big)
=
\widetilde{\operatorname{Kh}}(P_{2,-3}),
\]
com as identificações de bigraduação próprias da teoria.

A ação preserva tipo e comprimento das componentes. Como há exatamente uma componente especial \(\mathbf{s}_4(0)\) e uma componente racional \(\mathbf{r}_1(1/2)\), elas não podem ser permutadas entre si. A igualdade dos invariantes força, em particular,
\[
f(0)=0,\qquad f(1/2)=1/2.
\]
Pelo lema, \(f=1\) em \(PSL(2,\mathbb Z)\). Logo,
\[
\boxed{\operatorname{Stab}_{\operatorname{Mod}(S^2_{4,*})}(P_{2,-3})=\{1\}.}
\]
Em particular, o estabilizador é trivial no subgrupo puro que fixa individualmente as quatro extremidades.

**Observação de rigor.** O argumento usa a naturalidade e a classificação de componentes do invariante apontado, não apenas a inclinação homológica da cobertura dupla. A igualdade dos invariantes deve ser entendida na categoria graduada apropriada; os deslocamentos globais de bigraduação não afetam tipo, comprimento ou inclinação usados na obstrução.

## 5. Relação com a obstrução homológica anterior

O resultado anterior mostrava que o estabilizador efetivo de um tangle de Conway está contido no estabilizador de uma inclinação homológica, portanto é trivial ou cíclico. Para \(P_{2,-3}\), o invariante de multicurvas fornece uma segunda inclinação, distinguida por tipo de componente. As duas obstruções são independentes em conteúdo: a inclinação homológica vem da cobertura dupla ramificada; as duas componentes de Khovanov vêm de um invariante homológico categorizado do tangle.

O novo argumento fecha a alternativa para este exemplo: o estabilizador é trivial.

## 6. Limites

- Resultado específico ao tangle apontado \(P_{2,-3}\), nas convenções do artigo citado.
- A conclusão para o grupo puro segue por inclusão no grupo que fixa a extremidade distinguida.
- Não se conclui que todo tangle não racional tenha estabilizador trivial.
- Não se conclui que o invariante de Khovanov detecte todos os estabilizadores de tangles.
- O artigo usa tangles apontados e bigraduação; qualquer mudança de orientação, marcação ou equivalência deve ser transportada com cuidado.
- Não há alegação de novidade sobre o cálculo do invariante de \(P_{2,-3}\): esse dado é publicado. A dedução do estabilizador é a aplicação aqui organizada.

## Referência principal

A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, “Cosmetic operations and Khovanov multicurves”, *Mathematische Annalen* 389 (2024), 2903–2930. DOI: https://doi.org/10.1007/s00208-023-02697-5. Ver especialmente seção 2.4, teoremas 2.5 e 2.6, e a descrição de naturalidade sob a ação do grupo de mapeamento.
