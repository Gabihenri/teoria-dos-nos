# Reconstrução dos arcos parametrizadores: o que a Figura 13 determina — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** leitura visual e textual confirmada; classes relativas explícitas dos arcos ainda não calculadas.

## 1. Dado textual inequívoco

Em §5.1 / Exemplo 5.4 de *Thin links and Conway spheres*, os autores afirmam que a parametrização padrão de \(S^2_{4,*}\) é dada por dois arcos pontilhados mostrados nas Figuras 13(b) e 13(c). A Figura 13(c) mostra a parametrização sobre a esfera; as curvas sólidas e tracejadas são, respectivamente, os invariantes BN e Kh do tangle pretzel \(P_{2,-3}\).

Em §6.1, os autores esclarecem que:
- para Khovanov há dois arcos parametrizadores, não quatro;
- o puncture especial é representado por quadrados marcados no levantamento;
- os outros três punctures são representados por pontos;
- os arcos terminam nos vértices dos quadrados.

A Figura 13(d/e) mostra o levantamento das curvas e da parametrização ao plano \(\mathbb R^2\setminus\mathbb Z^2\). As regiões cinzentas são as duas faces não adjacentes e suas pré-imagens. Não se deve identificar automaticamente as faixas sombreadas, suas linhas centrais ou suas fronteiras com os próprios arcos pontilhados.

## 2. Consequência para a ação de D₀

A fórmula
\[
D_0(x,y)=(x+2y,y)
\]
permite calcular a imagem de qualquer caminho levantado quando esse caminho é conhecido. Mas a matriz, por si só, não fornece:
- os endpoints exatos dos dois arcos no levantamento;
- qual vértice de qual quadrado é usado em cada extremidade;
- a classe relativa dos caminhos entre esses endpoints;
- a isotopia relativa dos arcos e suas imagens.

Logo, o cálculo anterior \((a,b)\mapsto(a+2b,b)\) é apenas a ação em homologia do toro auxiliar. Não constitui ainda o cálculo da ação de \(D_0\) nos arcos Khovanov.

## 3. Próximo cálculo necessário

Para cada arco \(\alpha_i\), \(i=1,2\), deve-se produzir uma descrição com:
1. endpoints identificados como vértices específicos dos quadrados especiais;
2. um lift contínuo \(\widetilde\alpha_i\subset\mathbb R^2\setminus\mathbb Z^2\);
3. convenção de deck transformations e identificação dos endpoints no quociente;
4. caminho transformado \(D_0(\widetilde\alpha_i)\);
5. comparação de homotopia relativa dos caminhos, não apenas de homologia.

Só depois dessa etapa é possível identificar a bijeção entre os pontos de interseção com \(s_2(0)\) e os geradores da parametrização transformada.

## 4. Consequência graduada

A fórmula de §6.1,
\[
\delta(x')-\delta(x)=-2e(\varphi),
\]
só pode ser usada depois que os domínios de conexão correspondentes forem identificados. A fixação geométrica não graduada de \(s_2(0)\) não determina, isoladamente, as diferenças de graduação nem o shift absoluto.

## 5. Referência primária

A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), §5.1, Exemplo 5.4, Figura 13 e §6.1.
https://doi.org/10.1112/S0010437X24007152

PDF, página impressa 1498 (Figura 13 e Exemplo 5.4):
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin-links-and-conway-spheres.pdf#page=33

PDF, página impressa 1501 (descrição dos arcos e quadrados):
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin-links-and-conway-spheres.pdf#page=36

## Conclusão

A leitura correta das figuras restringe a reconstrução, mas ainda não fornece dados suficientes para afirmar as classes relativas dos dois arcos. Portanto, a ação de \(D_0\) sobre os arcos parametrizadores, a bijeção graduada dos geradores e o shift continuam em aberto. Este registro evita transformar uma inferência visual não verificada em resultado matemático.
