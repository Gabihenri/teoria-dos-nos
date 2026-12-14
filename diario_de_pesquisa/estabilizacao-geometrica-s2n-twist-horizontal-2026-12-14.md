# Estabilização geométrica de s_{2n}(0) pelo suporte do twist horizontal — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** resultado geométrico demonstrado a partir da identificação do twist e da separação de suportes nas figuras; bigraduação absoluta ainda requer auditoria própria.

## 1. Identificação do twist

Em \(\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z)\), a matriz
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix}
\]
é a Dehn twist positiva (ou a inversa, conforme a convenção de orientação) em torno da curva de inclinação horizontal zero. Na convenção das Figuras 5 de *Cosmetic operations and Khovanov multicurves*, esse é o twist associado à troca dos dois punctures inferiores. A legenda da Figura 5 afirma expressamente que os representantes \(r_n(0)\) são invariantes sob esse twist, embora isso não seja visualmente aparente.

A Figura 14 de *Thin links and Conway spheres* usa a mesma família \(r_n(0),s_{2n}(0)\) e o mesmo modelo de inclinação zero. O equador horizontal separa o par inferior do par superior.

## 2. Separação de suportes

Seja \(B_-\) um disco fechado que contém os dois punctures inferiores e um arco que os conecta, sem conter os dois punctures superiores. A troca dos punctures inferiores pode ser representada por um homeomorfismo apoiado em \(B_-\); seu quadrado é a Dehn twist em torno da curva de fronteira (a convenção de sinal pode substituir \(D\) por \(D^{-1}\), sem alterar o argumento de suporte).

A Figura 14(a)–(c) desenha \(s_2(0),s_4(0),s_6(0)\) inteiramente no hemisfério superior, enquanto \(r_1(0),r_2(0),r_3(0)\) aparecem no inferior. A Figura 14(d) apresenta o levantamento da família especial, com a configuração superior de punctures especiais e não especiais. Assim, a imagem de cada representante especial fica no disco complementar \(B_+=S^2\setminus\operatorname{int}(B_-)\), disjunta do suporte do twist.

A distinção também aparece na legenda original da Figura 5 de *Cosmetic operations and Khovanov multicurves*: a invariância de \(r_n(0)\) é destacada como não visualmente aparente; para \(s_{2n}(0)\), a separação superior/inferior torna a disjunção do suporte visível.

## 3. Proposição

**Proposição.** Para todo \(n\geq1\), o representante geométrico \(s_{2n}(0)\) mostrado nas Figuras 5/14 é fixado por um representante de \(D\) apoiado no disco inferior. Em particular,
\[
D\circ s_{2n}(0)=s_{2n}(0)
\]
como imersões parametrizadas, depois de escolher esse representante de \(D\).

**Prova.** O representante de \(D\) é identidade fora de \(B_-\). A imagem de \(s_{2n}(0)\) está no disco complementar \(B_+\), por construção das curvas especiais na região superior. Logo cada ponto da curva e sua derivada tangente permanecem inalterados. Portanto, a imersão é literalmente fixa; em particular, sua classe de homotopia livre e sua classe de homotopia regular são fixas. \(\square\)

A prova não utiliza a abelianização de \(\pi_1\), não depende da palavra livre que representa a curva e não confunde vetor de inclinação com classe de homologia.

## 4. Escopo e cautela sobre a graduação

O resultado é geométrico: a imersão subjacente pode ser mantida ponto a ponto por um representante do mapping class apoiado no disco inferior. Isso resolve a pergunta de estabilização geométrica da família especial para o twist horizontal considerado.

A conclusão não deve ser automaticamente promovida a uma afirmação de igualdade absoluta de bigraduações sem fixar a convenção de ação graduada e a identificação dos arcos parametrizadores. Em particular, o fato de a curva permanecer fixa como imersão não substitui a auditoria da graduação induzida pela ação no modelo de multicurvas de Khovanov. A graduação local ao longo da curva não sofre alteração pelo difeomorfismo identidade em sua vizinhança; contudo, a normalização absoluta da decoração em relação aos arcos da parametrização precisa ser explicitada.

Portanto:
- **Classe de homotopia livre:** fixa.
- **Classe de homotopia regular:** fixa, pois o representante é literalmente identidade numa vizinhança da curva.
- **Imagem geométrica e tangentes:** fixas.
- **Decoração/bigraduação absoluta Khovanov:** precisa da identificação explícita da ação graduada; não atribuir shift sem cálculo.

## 5. Fontes primárias

1. Kotelskiy, Tye Lidman, Allison H. Moore, Liam Watson e Claudius Zibrowius, *Cosmetic operations and Khovanov multicurves*, Figura 5 e Definição 2.4. A legenda identifica o twist que intercambia os dois punctures inferiores; a definição constrói \(r_n(0)\) e \(s_{2n}(0)\) a partir dos levantamentos.
2. Kotelskiy, Liam Watson e Claudius Zibrowius, *Thin links and Conway spheres*, Figura 14, §5.3, pp. 1500–1501. A figura desenha a família especial no hemisfério superior e fornece o levantamento para todo \(n\); a definição identifica a inclinação zero e a ação de \(PSL(2,\mathbb Z)\).

DOIs:
- https://doi.org/10.1007/s00208-023-02697-5
- https://doi.org/10.1112/S0010437X24007152

## 6. Conclusão

O teste geométrico do twist horizontal tem resposta positiva: \(s_{2n}(0)\) é fixada por suporte disjunto, para todo \(n\geq1\). A questão restante não é a isotopia da curva, mas a normalização da decoração graduada no formalismo de Khovanov. Nenhuma afirmação de shift absoluto é feita neste registro.
