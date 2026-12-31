# Etapa 583-CZ.3-AH.7.407 — número de classes do subcampo real de Q(zeta_11)

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Objetivo

A etapa 406 identificou a torção como produto de unidades ciclotômicas e deixou em aberto a comparação entre o subgrupo gerado por \(\alpha_1,\ldots,\alpha_4\) e o grupo completo de unidades reais. Antes de tentar calcular esse índice, determinamos o número de classes ideais do corpo real
\[
K^+=\mathbb Q(\zeta_{11}+\zeta_{11}^{-1}).
\]

Este é um dado necessário para aplicar o teorema de índice das unidades circulares. Não é, isoladamente, uma prova de que os quatro \(\alpha_k\) formam uma base.

## 2. Polinômio mínimo e discriminante

Para \(\theta=\zeta_{11}+\zeta_{11}^{-1}\), o polinômio mínimo é
\[
f(X)=X^5+X^4-4X^3-3X^2+3X+1.
\]
O discriminante do subcampo real ciclotômico de condutor primo 11 é
\[
|\operatorname{disc}(K^+)|=11^{(11-3)/2}=11^4=14641.
\]
O grau é \(n=5\), totalmente real.

## 3. Limite de Minkowski

Para um corpo totalmente real de grau 5, cada classe ideal contém um ideal integral não nulo de norma no máximo
\[
M_{K^+}=\frac{5!}{5^5}\sqrt{14641}
=\frac{120}{3125}\cdot121
=\frac{2904}{625}
=4.6464.
\]
Logo, cada classe contém um ideal de norma inteira \(1,2,3\) ou \(4\).

## 4. Fatoração módulo 2 e módulo 3

A redução de \(f\) módulo 2 é
\[
\bar f_2=X^5+X^4+X^2+X+1,
\]
irredutível em \(\mathbb F_2[X]\).

A redução módulo 3 é
\[
\bar f_3=X^5+X^4+2X^3+1,
\]
irredutível em \(\mathbb F_3[X]\).

Como o polinômio é o polinômio mínimo de um inteiro algébrico que gera \(K^+\), essas fatorações mostram que 2 e 3 são inertes em \(K^+\). Assim, não existem ideais primos de norma 2 ou 3. Também não pode existir ideal de norma 4: qualquer ideal de norma 4 teria um fator primo de norma 2 ou seria um primo de norma 4, ambos impossíveis diante da inércia de 2 (o ideal primo acima de 2 tem norma \(2^5=32\)).

Portanto, o único ideal integral de norma até \(4.6464\) é o ideal unitário \(\mathcal O_{K^+}\), de norma 1.

## 5. Conclusão

Pelo limite de Minkowski, toda classe ideal contém um ideal de norma 1. Logo,
\[
\boxed{h(K^+)=1.}
\]

Este é um resultado demonstrado por argumento algébrico clássico, com as fatorações modulares verificadas exatamente.

Pelo teorema de índice das unidades circulares para corpos ciclotômicos reais de condutor primo, o subgrupo de unidades circulares tem índice \(h(K^+)=1\) no grupo de unidades totais. Portanto, neste caso, as unidades circulares geram o grupo completo de unidades reais, módulo \(\{\pm1\}\).

**Atenção:** isso ainda não prova que o conjunto específico \(\alpha_1,\alpha_2,\alpha_3,\alpha_4\) seja uma base integral. É necessário provar que ele gera o grupo de unidades circulares (ou calcular seu índice dentro dele). A etapa 406 permanece corretamente limitada a um sub-reticulado explicitamente descrito.

## 6. Verificador

O verificador \`simulacoes/torcao_whitehead_lens_11.py\` foi ampliado para conferir:
- o polinômio mínimo;
- as reduções módulo 2 e 3 e sua irredutibilidade;
- o discriminante \(11^4\);
- o limite racional de Minkowski \(2904/625<5\).

A conclusão \(h(K^+)=1\) combina esses cálculos exatos com o teorema de Minkowski. A identificação do índice das unidades circulares usa o teorema clássico de índice, não uma inferência do script.

## 7. Estado epistemológico e lacuna remanescente

- \(h(K^+)=1\): demonstrado por Minkowski e inércia de 2 e 3.
- Índice do grupo de unidades circulares no grupo de unidades reais: 1, pelo teorema de índice para condutor primo.
- Geração do grupo de unidades circulares pelo conjunto específico \(\{\alpha_1,\ldots,\alpha_4\}\): ainda não demonstrada.
- Coordenadas \((2,3,4,1)\) da torção em uma base integral completa de \(\operatorname{Wh}(C_{11})\): ainda não autorizadas.

## Referências

- J. Neukirch, *Algebraic Number Theory*, Springer, capítulo sobre o teorema de Minkowski.
- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, capítulos sobre unidades ciclotômicas e índice de unidades.
