# Modelo algébrico de referência: componente especial s₄(∞) — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** correção bibliográfica e algébrica. A fonte fornece um modelo para s₄(∞), não para s₂(∞). O caso s₂ e a ação graduada do twist permanecem sem cálculo explícito.

## 1. Correção essencial

A entrada anterior identificava incorretamente o exemplo T₂ e a Figura 6 como um modelo de s₂(∞). A leitura direta da fonte primária corrige essa identificação:

- **Example 2.2:** Kh(T₂) contém a componente especial s₄(∞) e a componente racional r₁(4).
- **Figura 6:** apresenta a estrutura tipo D simetricamente bigraduada correspondente a s₄ₙ(∞), com n=1 no desenho, portanto s₄(∞).
- **Figura 7 e Lema 2.5:** calculam a graduação de HF(a(0),s₄(∞)), não de s₂(∞).

Fonte: Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, Open Book Series 5 (2022), §§2–3, especialmente Example 2.2, Figuras 6–7 e Lema 2.5, DOI 10.2140/obs.2022.5.10.

## 2. Dados efetivamente autorizados pela fonte

A parametrização da esfera quatro-pontuada usa dois arcos pontilhados. As interseções desses arcos com a multicurva dão os geradores da estrutura tipo D; caminhos entre interseções determinam os diferenciais.

A álgebra B tem graduações q(D)=2q(S)=-2 e h(D)=h(S)=0. Se há uma seta x --a--> y, então q(y)+q(a)-q(x)=0 e h(y)+h(a)-h(x)=1.

Para s₄ₙ(∞), a normalização simétrica fixa os extremos homológicos em ±(2n+1) e os extremos quânticos em ±(4n+1). No caso desenhado n=1, isso significa extremos ±3 e ±5, respectivamente.

O Lema 2.5 fornece:
HF(a(0),s₄(∞)) ≅ q⁰ δ⁻¹ᐟ² h¹ᐟ² Vₓ,
com Vₓ suportado em graduação δ=0 e graduações quânticas -5,-1,1,5. A prova calcula os graus dos pontos de interseção por caminhos relativos aos arcos parametrizadores e pelos rótulos 1,S,D.

Esses dados pertencem a s₄(∞). Não devem ser reetiquetados como dados de s₂(∞).

## 3. Relação correta com o problema atual

O alvo original é s₂ₙ(0). Para n=2, temos s₄(0), que pode ser relacionado ao modelo s₄(∞) por uma mudança de inclinação. Para n=1, o alvo é s₂(0), e a fonte acima não fornece o tipo D de s₂(∞) nessa figura.

Com J=[[0,-1],[1,0]] e D₀=[[1,2],[0,1]], a conjugação matricial é JD₀J⁻¹=[[1,0],[-2,1]]. Logo, qualquer uso do modelo de inclinação infinita deve empregar o parabólico conjugado, com convenções de ação e orientação explicitadas.

A naturalidade sob mapping classes fornece o transporte geométrico do invariante, mas não fornece automaticamente o shift absoluto da equivalência graduada.

## 4. Estado corrigido

**Demonstrado pela fonte:** existe um tangle T₂ cujo invariante contém s₄(∞); a Figura 6 dá o modelo tipo D simetricamente bigraduado de s₄(∞); o Lema 2.5 calcula um emparelhamento de Floer com a(0).

**Não demonstrado por essa fonte:** que T₂ realize s₂(∞); um modelo tipo D explícito de s₂(∞); a ação do parabólico conjugado no modelo; o shift graduado induzido.

## 5. Próximo passo

O avanço correto é começar pelo caso s₄(0), transportando o modelo publicado de s₄(∞) pela mudança de inclinação e estudando a ação do parabólico conjugado. Em paralelo, deve-se localizar ou construir, a partir de um tangle explícito, um modelo independente para s₂, sem inferi-lo por analogia visual.

## Referência

A. Kotelskiy, L. Watson e C. Zibrowius, *Khovanov homology and strong inversions*, Open Book Series 5 (2022), §§2–3, DOI: 10.2140/obs.2022.5.10. Texto integral: https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf.
