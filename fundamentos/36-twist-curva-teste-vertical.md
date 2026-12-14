# O twist da curva teste vertical: cálculo transversal e limite

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** cálculo de inclinação e graduação de Floer determinado; deslocamento absoluto da curva teste não determinado.

## 1. Imagem geométrica exata

Considere a curva teste vertical
\[
\eta_\infty=\{(x,y):x=k\}.
\]
Sob
\[
D(x,y)=(x+2y,y),
\]
sua imagem satisfaz \(x'-2y'=k\), logo
\[
D(\eta_\infty)=\eta_{1/2}.
\]
A inclinação é \(dy'/dx'=1/2\), portanto \(0<1/2<\infty\).

## 2. Aplicação de Definition/Lemma 6.6

Como \(D\eta_\infty\) tem inclinação \(1/2\), o Lema 6.6 dá
\[
\delta_{|}(D\eta_\infty)
=\delta_-(D\eta_\infty)-\frac12.
\]
A curva original \(\eta_\infty\), de inclinação infinita, possui \(\delta_-\), mas não \(\delta_{|}\) definido por esse lema. Portanto, não se pode subtrair \(\delta_{|}(\eta_\infty)\) para obter um deslocamento absoluto.

## 3. Graduação da interseção entre a curva vertical e sua imagem

Aplicando o Lema 6.7 às inclinações \(s=\infty\) e \(s'=1/2\), na ordem cíclica correspondente, obtemos:
\[
\delta(\eta_\infty,D\eta_\infty)
=\delta_{|}(D\eta_\infty)-\delta_-(\eta_\infty)-\frac12.
\]
Substituindo a relação anterior:
\[
\boxed{
\delta(\eta_\infty,D\eta_\infty)
=\delta_-(D\eta_\infty)-\delta_-(\eta_\infty)-1.
}
\]
Essa é uma fórmula efetiva para a graduação do Floer entre as duas curvas. Pela Corolário 6.8, como as inclinações são distintas,
\[
\delta(\eta_\infty,D\eta_\infty)
+\delta(D\eta_\infty,\eta_\infty)=-1,
\]
o que fornece uma verificação de consistência.

## 4. O que ainda não se pode concluir

A expressão não determina \(\delta_-(D\eta_\infty)-\delta_-(\eta_\infty)\). A naturalidade do Teorema 5.2 transporta a estrutura geométrica, mas não declara que a graduação absoluta de uma curva arbitrária permaneça numericamente fixa sob o mapa. Para avaliar essa diferença é preciso calcular as interseções com os arcos parametrizadores e os domínios que conectam os geradores correspondentes, ou provar uma equivariância graduada específica.

Além disso, mesmo que o deslocamento da curva teste fosse calculado, a identidade do Fundamento XXXV ainda exigiria o deslocamento da graduação de Floer sob a identificação induzida pelo twist para isolar \(\Delta_D(\gamma_0)\).

## 5. Conclusão

Foi calculada a inclinação da imagem, a relação entre \(\delta_-\) e \(\delta_{|}\) para a imagem e a graduação relativa de \(\operatorname{HF}(\eta_\infty,D\eta_\infty)\). Não foi calculado o deslocamento absoluto da curva teste nem o de \(\mathbf s_{2n}(0)\). A questão de estabilização graduada permanece aberta.

## 6. Fonte primária

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), Seção 6.2, Definition/Lemma 6.6, Lemma 6.7 e Corollary 6.8. DOI: https://doi.org/10.1112/S0010437X24007152.
