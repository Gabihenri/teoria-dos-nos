# Correção: suporte do twist e fixação geométrica de s₂(0) — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** correção de argumento; conclusão geométrica para s₂(0) permanece, mas a justificativa correta não é suporte disjunto. A extensão para todo s₂ₙ(0) não está demonstrada por esse argumento.

## 1. Erro a corrigir

O registro anterior “Prova geométrica: D₀ fixa s₂ₙ(0) como curva não graduada” afirmou que o twist em torno do par inferior de punctures poderia ser suportado em um anel disjunto da curva superior s₂ₙ(0). Essa afirmação não é correta para s₂(0): a curva simples superior que envolve o par superior de punctures representa a mesma classe de isotopia essencial que a curva que envolve o par inferior, pois em uma esfera quatro-pontuada as duas curvas são fronteiras complementares do mesmo tipo de separação 2+2.

Portanto, não existe representante de uma classe essencial de Dehn twist cujo anel de suporte seja disjunto de um representante da mesma classe essencial. O argumento de “suporte disjunto” deve ser retirado.

## 2. Argumento correto para s₂(0)

Pela Figura 14(a) de Kotelskiy–Watson–Zibrowius, s₂(0) é a curva simples superior que separa o par superior de punctures do par inferior. Pela Observation 3.2 e Figura 17 de Zibrowius, a matriz
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix}
\]
é o quadrado da meia-torção do par inferior, portanto representa uma torção de Dehn ao redor de uma curva simples que separa o mesmo par 2+2.

Em uma superfície orientada, uma torção de Dehn fixa sua curva central: escolha um representante do twist em um anel e escolha a curva central como o núcleo desse anel. O representante padrão do twist é a identidade no núcleo. Como s₂(0) é uma curva simples nessa classe de isotopia, ela pode ser isotopada para esse núcleo. Assim, a classe de isotopia não orientada de s₂(0) é fixa por D₀.

Isso prova apenas a fixação da classe geométrica simples de s₂(0). Não afirma que o representante desenhado seja pontualmente fixo sem antes escolher a isotopia que o leva ao núcleo do anel.

## 3. Por que não se estende automaticamente a s₂ₙ(0)

Para n>1, as curvas s₂ₙ(0) são curvas especiais imersas e não se pode concluir que sejam o núcleo simples do anel do twist. Mesmo que sejam isotópicas a curvas em uma vizinhança da classe de slope zero, a ação de um twist nessa vizinhança pode alterar a imersão, a ordem dos ramos ou a classe livre da curva. A fixação de slope não basta.

Logo, a afirmação anterior de que o mesmo argumento prova D₀(s₂ₙ(0))=s₂ₙ(0) para todo n deve ser considerada não demonstrada. É necessário estudar cada curva imersa ou usar um resultado geral que prove sua invariância sob essa mapping class.

## 4. Consequências para a pergunta graduada

Mesmo para s₂(0), a fixação da classe geométrica não implica:
- fixação dos dois arcos pontilhados;
- preservação dos pontos de interseção como geradores;
- preservação dos domínios de conexão;
- preservação das diferenças de graduação;
- shift absoluto zero.

A parametrização Khovanov pode ser movida pelo twist, e o cálculo graduado exige comparar os arcos transportados e os domínios.

## 5. Fontes

1. A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, §5.3, Figura 14; §6.1.
https://doi.org/10.1112/S0010437X24007152

2. C. B. Zibrowius, *On symmetries of peculiar modules or δ-graded link Floer homology is mutation invariant*, Observation 3.2 e Figura 17.
https://arxiv.org/abs/1909.04267

## Conclusão corrigida

- **Demonstrado:** D₀ é uma torção de Dehn em torno da classe essencial 2+2; essa classe é a classe simples representada por s₂(0). Portanto, D₀ fixa a classe de isotopia não graduada de s₂(0).
- **Não demonstrado:** fixação de s₂ₙ(0) para n>1 por esse argumento.
- **Em aberto:** ação nos arcos Khovanov e equivalência bigraduada de grau zero.

Esta nota substitui explicitamente o argumento de suporte disjunto usado no registro anterior.


## Errata posterior — 14/12/2026

A afirmação desta nota de que não se pode escolher o suporte do twist disjunto de uma curva paralela ao núcleo está incorreta. Uma curva paralela pode ser posicionada fora de um anel de suporte suficientemente estreito e, assim, ser fixada ponto a ponto pelo representante do Dehn twist. A prova para (s_4(0)), usando a posição superior mostrada na Figura 5(b), está registrada em [Fixação geométrica de s₄(0) pelo twist D₀](fixacao-geometrica-s4-zero-twist-D0-2026-12-14.md). Esta errata corrige o argumento, não afirma equivalência bigraduada.
