# Etapa 94 — Comparação dos corpos de coeficientes para T_b — 14/12/2026

## 1. Fonte primária consultada

Foi aberta a página completa do atlas:
https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

A página fornece os dados de entrada, resultados de Bar–Natan e de Khovanov, metadados e versões do programa. Para a presente etapa, foram examinadas as seções da multicurva de Khovanov.

## 2. Metadados das seções de Khovanov

A página registra, entre outras, as seguintes execuções:

- \(-c0\): kht++ v0.1-18-g2cfd40e, 1 maio 2021;
- \(-c2\): kht++ v0.1-23-ga307146, 16 maio 2021;
- \(-c3\): kht++ v0.1-18-g2cfd40e, 1 maio 2021;
- \(-c5\): kht++ v0.1-18-g2cfd40e, 1 maio 2021;
- \(-c7\): kht++ v0.1-18-g2cfd40e, 1 maio 2021;
- \(-c11\): kht++ v0.1-18-g2cfd40e, 1 maio 2021.

O campo \(-c2\) foi calculado com uma revisão posterior do programa, enquanto os outros listados aparecem com a revisão anterior. Logo, comparação entre campos também mistura uma alteração de versão do software.

## 3. Comparação dos dados geométricos resumidos

Nas seções visíveis de \(-c0\), \(-c2\), \(-c3\) e \(-c5\), a decomposição em tipos de curvas, slopes e graduações exibida é a mesma no nível dos componentes registrados:
- 24 componentes especiais de slope \(\infty\), distribuídos nas graduações \(\delta_-^{7/2},\delta_-^{9/2},\delta_-^{11/2}\), com multiplicidades \(4,12,8\);
- um componente racional de slope \(15/4\), na graduação \(\delta_{|}^{3}\);
- dois componentes especiais de slope \(4\), nas graduações \(\delta_{|}^{3}\) e \(\delta_{|}^{4}\).

Isso coincide com a forma resumida na Tabela 2 de KWZ24:
\[
\widetilde{Kh}(T_b)=
\left\{
s_4(\infty):4\delta_-^{11/2}+12\delta_-^{9/2}+8\delta_-^{7/2};
\quad s_4(4):\delta_{|}^{3}+\delta_{|}^{4};
\quad r_1(15/4):\delta_{|}^{3}
\right\}.
\]

A apresentação gráfica dos componentes e seus sistemas locais pode variar de sinal conforme a característica do corpo (por exemplo, \(S\) e \(-S\) coincidem em característica 2). Assim, a igualdade acima é uma comparação do tipo, slope, multiplicidade e graduação, não uma afirmação de igualdade integral de todos os dados de sistemas locais sobre corpos distintos.

## 4. O que pode e o que não pode ser concluído

**Conclusão positiva:** os slopes \(\infty\), \(4\) e \(15/4\), bem como as multiplicidades e graduações da Tabela 2, são compatíveis com os resultados exibidos em diferentes corpos no atlas. Portanto, esses dados resumidos não identificam univocamente qual opção \(-c_i\) foi usada para produzir a tabela.

**Não concluído:** não foi possível determinar, apenas pela comparação da tabela resumida, qual corpo e qual revisão exata do programa foram usados pelos autores na construção da Tabela 2. A referência bibliográfica [Zib21] identifica o software kht++, enquanto KWZ21a contém os dados brutos; isso não equivale a especificar uma opção de coeficientes particular para cada linha da tabela.

**Cautela:** a comparação entre \(-c0\) e \(-c2\) não isola o efeito do corpo, pois também muda a revisão do programa. Para uma comparação controlada seria necessário executar a mesma revisão do código para cada corpo ou obter os arquivos originais e os metadados completos de geração.

## 5. Relação com a investigação geométrica

Nenhuma das opções de coeficientes modifica a palavra Morse de entrada ou a orientação superior informada. As opções alteram o anel/corpo de coeficientes do cálculo algébrico. Não fornecem a identificação do puncture especial, os arcos parametrizadores ou a classe de mapeamento da rotação de \(\pi/2\).

Portanto, esta etapa fecha uma questão metodológica: a informação resumida da Tabela 2 não pode ser usada para inferir a rotação ou sua matriz de slopes.

## 6. Classificação

- **Confirmado:** metadados de geração e opções de coeficientes na página do atlas de \(T_b\).
- **Confirmado:** slopes, multiplicidades e graduações resumidos são compatíveis entre os resultados de diferentes corpos consultados.
- **Não determinado:** campo e revisão exatos usados na Tabela 2.
- **Não determinado:** mapa geométrico da rotação.
- **Sem alegação de novidade.**
