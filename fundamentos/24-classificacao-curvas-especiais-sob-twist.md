# Classificação das curvas especiais e ação do Dehn twist

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** consequência geométrica estabelecida; ação na graduação ainda pendente.

## 1. Resultado classificatório disponível

Kotelskiy–Lidman–Moore–Watson–Zibrowius, Teorema 2.5 de *Cosmetic operations and Khovanov multicurves*, afirma que cada componente de \(\widetilde{\mathrm{Kh}}(T)\) é, a menos de deslocamento de bigraduação, uma curva \(\mathbf r_n(p/q)\) ou \(\mathbf s_{2n}(p/q)\). O texto explicita que tipo, inclinação, comprimento e bigraduação classificam completamente essas componentes.

A Definição 2.4 constrói \(\mathbf s_{2n}(p/q)\) a partir de \(\mathbf s_{2n}(0)\) pela ação da classe de mapeamento representada por uma matriz em \(PSL(2,\mathbb Z)\).

## 2. Aplicação ao twist que fixa a inclinação zero

Considere
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix}.
\]
Na convenção da fonte, \(D\) fixa a inclinação zero. A ação por difeomorfismos preserva o tipo especial e o comprimento \(2n\). Logo \(D(\mathbf s_{2n}(0))\) continua sendo uma curva especial de inclinação zero e comprimento \(2n\).

Pela classificação das curvas especiais, a curva resultante pertence à mesma classe geométrica classificada por tipo, inclinação e comprimento, mas a classificação completa também registra a bigraduação. Assim, a conclusão segura é:
- o tipo especial, a inclinação zero e o comprimento \(2n\) são preservados;
- a classe geométrica subjacente é identificada pela classificação, a menos do dado de graduação;
- para afirmar estabilização como componente bigraduação-decorada, é necessário provar que o deslocamento de bigraduação induzido por \(D\) é zero (ou que coincide com a convenção de equivalência adotada).

Não se deve omitir a ressalva “a menos de deslocamento de bigraduação” presente no Teorema 2.5.

## 3. Como atacar a graduação

No artigo *Thin links and Conway spheres*, a Seção 6.1 e a Definição/Lema 6.6 descrevem a \(\delta\)-graduação das interseções de curvas lineares com as linhas horizontal e vertical da parametrização. Para inclinação zero, a graduação constante nas linhas horizontais é a exceção; a graduação nas linhas verticais permanece controlada. A ação do twist precisa ser comparada com essa estrutura de parametrização, e não inferida apenas da matriz de inclinações.

Uma prova completa deve:
1. escolher o representante de levantamento e a parametrização de arcos da fonte;
2. transportar os arcos e os pontos de interseção por \(D\);
3. calcular a mudança na graduação absoluta ou relativa dos geradores;
4. verificar que o deslocamento total é zero para a componente especial;
5. estender o resultado à multicurva, incluindo permutações de componentes idênticas.

## 4. Consequência e limite

Este resultado elimina a necessidade de reconstruir do zero a classe geométrica da curva especial a partir de uma parametrização analítica. A classificação publicada fornece a identificação geométrica, uma vez que tipo, inclinação e comprimento são preservados.

Ainda não se conclui que o Dehn twist estabiliza a multicurva bigraduação-decorada. A diferença entre estabilizador geométrico não graduado e estabilizador da multicurva completa permanece essencial.

## 5. Referências

- Kotelskiy, A.; Lidman, T.; Moore, A. H.; Watson, L.; Zibrowius, C. “Cosmetic operations and Khovanov multicurves”, Teorema 2.5 e Definição 2.4. *Mathematische Annalen* 389 (2024), 2903–2930. https://doi.org/10.1007/s00208-023-02697-5.
- Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”, Seção 6.1, Figura 14 e Definição/Lema 6.6. arXiv:2105.06308.
