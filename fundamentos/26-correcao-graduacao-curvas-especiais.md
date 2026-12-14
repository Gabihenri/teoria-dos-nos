# Correção: graduação de curvas especiais e alcance do Lema 6.6

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** correção de escopo e resultado exato da fonte.

## 1. Distinção entre curvas especiais e curvas lineares

Em *Thin links and Conway spheres*, Seção 5.3, as curvas \(\mathbf r_n(0)\) e \(\mathbf s_{2n}(0)\) são definidas por levantamentos específicos na Figura 14(d). Os autores afirmam que cada componente de \(\widetilde{\mathrm{Kh}}(T)\) pode ser isotopada para uma vizinhança arbitrariamente pequena de uma reta de inclinação racional que passa por puncturas. Isso não identifica a curva especial \(\mathbf s_{2n}(0)\) com uma curva linear.

A Definição/Lema 6.6 é explicitamente enunciada para uma **curva linear** \(\gamma\). Portanto, não pode ser aplicada diretamente à curva especial \(\mathbf s_{2n}(0)\) sem um argumento adicional que transporte a graduação e controle a isotopia.

## 2. Fórmulas corretas para graduação

A Seção 6.1 fornece:
\[
\delta(x')-\delta(x)=-2e(\varphi)
\]
para um domínio de conexão \(\varphi\), e
\[
\delta(\bullet)=\delta(y)-\delta(x)-\frac12+2e(\varphi)
\]
para a graduação de uma interseção de curvas com notação da Definição 4.6.

Na Seção 6.2, Lema 6.6, para uma curva linear de inclinação \(s\):
- se \(s\ne0\), os pontos de interseção com as linhas horizontais têm graduação constante \(\delta_-\);
- se \(s\ne\infty\), os pontos de interseção com as linhas verticais têm graduação constante \(\delta_{|}\).

Logo, para \(s=0\), a constância horizontal não é garantida pelo lema, mas a constância vertical é. Esse enunciado é sobre curvas lineares, não automaticamente sobre a curva especial.

## 3. Ação da matriz e graduação

O elemento
\[
D=\begin{pmatrix}1&2\\0&1\end{pmatrix}
\]
atua no recobrimento por \((x,y)\mapsto(x+2y,y)\) e fixa a inclinação zero. A matriz determina a ação geométrica no recobrimento, mas não fornece, isoladamente, o deslocamento de graduação de uma curva especial.

Para calcular o deslocamento, é necessário acompanhar:
1. a curva levantada \(\widetilde{\mathbf s}_{2n}(0)\) e sua imagem por \(D\);
2. os arcos parametrizadores e seus pontos de interseção na convenção da fonte;
3. os domínios de conexão relevantes e suas medidas de Euler;
4. a correspondência dos geradores e o possível deslocamento absoluto de \(\delta\).

Não é válido concluir que a graduação muda apenas porque a imagem de uma linha vertical é inclinada: a ação da classe de mapeamento deve transportar a estrutura parametrizadora de forma coerente.

## 4. Correção dos registros anteriores

Fica corrigida qualquer leitura que tenha aplicado o Lema 6.6 diretamente a \(\mathbf s_{2n}(0)\), ou inferido a mudança de graduação somente pela imagem euclidiana de linhas verticais. O cálculo do deslocamento de graduação e o estabilizador da componente especial permanecem em aberto.

## 5. Fonte

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), 1467–1524. Seção 5.3, Figura 14(d); Seção 6.1, Lemas 6.1–6.2; Seção 6.2, Lema 6.6. DOI: https://doi.org/10.1112/S0010437X24007152.
