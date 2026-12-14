# Lema condicional de estabilização livre das curvas especiais — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** argumento topológico para a classe livre, condicionado à identificação do lado do twist; bigraduação ainda não calculada.

## 1. Identificação geométrica a partir das figuras

Na Figura 13(d) de Kotelskiy–Watson–Zibrowius, o levantamento do parametrizador distingue o puncture especial por quadrados e os demais por pontos. A direção horizontal de inclinação zero passa por um puncture especial e um puncture não especial em cada período fundamental. A ação matricial
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad (x,y)\longmapsto(x+2y,y)
\]
é o cisalhamento horizontal que fixa essa inclinação.

Na Figura 14(a)–(c), os representantes \(s_{2n}(0)\) aparecem no lado superior da esfera, contidos na região dos dois punctures que correspondem ao puncture especial e ao puncture não especial alinhados na direção horizontal. A curva é uma imersão compacta, mas sua imagem inteira está no interior dessa região de dois punctures. A identificação exata entre o lado da curva e o suporte do twist deve ser mantida como hipótese explícita até se fixar a convenção de orientação e a isotopia do núcleo no modelo da Figura 13(c)–(d).

Fonte primária: Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Figuras 13–14, §§5.2–5.3, pp. 1498–1501, DOI 10.1112/S0010437X24007152. PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf

## 2. Lema topológico

Seja \(U\subset S^2_{4,*}\) um disco contendo exatamente os dois punctures separados pelo núcleo do Dehn twist \(D\), e suponha que a imagem de uma curva imersa compacta \(\gamma\) esteja contida no interior de \(U\). Então a classe de homotopia livre de \(\gamma\) é fixa por \(D\).

### Prova

Escolha um representante do Dehn twist cujo suporte esteja em um anel estreito ao redor de \(\partial U\). Esse representante pode ser escolhido como identidade no disco interior que contém \(\gamma\). Logo, \(D\circ\gamma=\gamma\) como aplicação parametrizada para esse representante. Em particular, as classes de homotopia livre coincidem. A conclusão independe de orientação da curva para a igualdade não orientada.

Há também uma formulação algébrica. Com ponto-base fora de \(U\), os laços que percorrem \(U\) geram um subgrupo livre \(F_2=\langle x_1,x_2\rangle\). A ação do twist sobre esse subgrupo é conjugação pelo laço de contorno \(c=x_1x_2\) (ou pelo inverso, conforme a orientação):
\[
D_*(w)=cwc^{-1},\qquad w\in F_2.
\]
Assim, toda palavra de \(F_2\) representa a mesma classe de conjugação após o twist. Isso não vale para palavras gerais de \(F_3\) que envolvam o gerador do puncture exterior; a testemunha anterior de comprimento cíclico 4 versus 12 é precisamente desse tipo.

\(\square\)

## 3. Aplicação à família \(s_{2n}(0)\)

Se a identificação geométrica do item 1 for confirmada, a hipótese do lema vale simultaneamente para todos os representantes da Figura 14(a)–(c), e para a construção geral da Figura 14(d): cada \(s_{2n}(0)\) está no interior do disco de dois punctures. Consequentemente,
\[
[D(s_{2n}(0))]=[s_{2n}(0)]
\]
como classes de homotopia livre, para todo \(n\geq1\).

A prova não requer reconstruir a palavra cíclica de \(s_{2n}(0)\). O ponto crucial é a contenção da imagem no lado de dois punctures do núcleo do twist, não a inclinação ou a homologia.

## 4. Limites e questão graduada

Este argumento não demonstra, por si só, igualdade como multicurvas bigraduadas de Khovanov. A classificação usada em *Cosmetic operations and Khovanov multicurves* conserva dados de graduação; e *Thin links and Conway spheres*, Teorema 5.2, dá naturalidade da multicurva, não a invariância automática da decoração absoluta.

Assim, ficam separados:
- **Homotopia livre:** fixa sob a hipótese de identificação do disco e do núcleo acima.
- **Homotopia regular:** para o representante escolhido, a curva pode ser mantida ponto a ponto se sua imagem estiver disjunta do anel de suporte; a isotopia regular da imersão é então imediata. A verificação da contenção estrita deve ser explicitada.
- **Bigraduação de Khovanov:** shift ainda em aberto; exige comparar os geradores nos dois arcos parametrizadores e os domínios de conexão.

Não se conclui \(\Delta_D(0)=1\) nem igualdade bigraduada. A conclusão geométrica é condicional à identificação do par de punctures com a direção horizontal da matriz adotada.

## 5. Referências e verificação visual

- Figura 13(d): identifica quadrados como puncture especial e pontos como punctures não especiais; mostra o levantamento do parametrizador.
- Figura 14(a)–(c): mostra \(s_2(0),s_4(0),s_6(0)\) no lado superior e os levantamentos da família em (d).
- §5.2: a classificação de multicurvas é por classes de homotopia livre de curvas imersas, com decoração graduada adicional.
- §5.3: Definição 5.11 e Teorema 5.13 definem/classificam curvas especiais.

**Conclusão:** há um argumento curto para invariância da classe livre quando a curva está inteiramente no disco de dois punctures delimitado pelo twist. A identificação desse disco com a região de \(s_{2n}(0)\) é a hipótese geométrica a fechar; a bigraduação permanece separada. Estudo em andamento, sem alegação de originalidade/prioridade.
