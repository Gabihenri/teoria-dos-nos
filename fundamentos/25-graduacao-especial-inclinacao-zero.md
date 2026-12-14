# Graduação das curvas especiais de inclinação zero

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** restrição classificatória identificada; deslocamento sob twist não calculado.

## 1. Resultado da Seção 6 de *Thin links and Conway spheres*

Na parametrização de Khovanov usada por Kotelskiy–Watson–Zibrowius, a graduação \(\delta\) de curvas imersas é calculada por domínios de conexão. O Lema 6.1 dá
\[
\delta(x')-\delta(x)=-2e(\varphi),
\]
e o Lema 6.2 fornece a fórmula para a graduação de interseções entre curvas em termos de \(\delta\) e da medida de Euler do domínio.

O Lema 6.6 trata especificamente de curvas lineares. Para uma curva de inclinação \(s\):
- se \(s\ne0\), todos os pontos de interseção com as linhas horizontais têm a mesma graduação \(\delta_-\);
- se \(s\ne\infty\), todos os pontos de interseção com as linhas verticais têm a mesma graduação \(\delta_{|}\).

Portanto, quando \(s=0\), o lema garante constância na família vertical, mas não na família horizontal.

## 2. Consequência para o Dehn twist

O twist considerado é
\[
D(x,y)=(x+2y,y).
\]
Ele preserva a inclinação zero, mas não preserva cada linha vertical \(x=k\): sua imagem é a reta \(x'=k+2y\). Assim, não se pode deduzir a invariância da graduação vertical apenas da invariância da inclinação.

A graduação da multicurva é uma função nos pontos de interseção com os arcos parametrizadores, e uma bigraduação relativa pode ainda sofrer deslocamento global. Para provar que o twist estabiliza a componente especial decorada, é preciso calcular a correspondência dos pontos de interseção após aplicar \(D\), comparar os domínios de conexão e determinar o deslocamento global.

## 3. Correção de escopo

O Lema 6.6 é enunciado para curvas lineares. O artigo afirma que as componentes de \(\widetilde{\mathrm{Kh}}(T)\) são lineares no sentido geométrico da teoria e classificadas por tipo, inclinação, comprimento e graduação. A aplicação do lema deve respeitar a parametrização e os dados da componente; não se deve tratar o desenho da curva especial como uma reta euclidiana.

## 4. Conclusão

Estabelecido: o caso \(s=0\) tem uma exceção explícita na constância da graduação horizontal.  
Não estabelecido: o deslocamento de graduação produzido por \(D\) em \(\mathbf s_{2n}(0)\).  
Não estabelecido: estabilização da multicurva bigraduação-decorada.

## 5. Referência

Kotelskiy, A.; Watson, L.; Zibrowius, C. “Thin links and Conway spheres”. *Compositio Mathematica* 160 (2024), 1467–1524. Seção 6.1, Lemas 6.1–6.2; Seção 6.2, Lema 6.6 e Teorema 6.16. DOI: https://doi.org/10.1112/S0010437X24007152.
