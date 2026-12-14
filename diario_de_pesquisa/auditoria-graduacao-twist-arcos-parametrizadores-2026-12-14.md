# Auditoria da graduação absoluta sob o twist horizontal — arcos parametrizadores — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** critério de cálculo demonstrado; deslocamento numérico ainda não determinado.

## 1. Dado estrutural decisivo

Em *Thin links and Conway spheres*, §5.1, pp. 1496–1498, os autores explicam que a correspondência entre complexos bigraduados e multicurvas imersas usa uma parametrização de \(S^2_{4,*}\) dada por **dois arcos pontilhados**, Figura 13(c). Eles assumem interseção mínima das multicurvas com esses arcos; os pontos de interseção correspondem aos geradores dos complexos e os caminhos entre eles aos diferenciais (linhas 1517–1523).

Na §6.1, os autores dizem que, no recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), o puncture especial é representado por quadrados marcados e os outros punctures por pontos; os arcos parametrizadores terminam nos vértices dos quadrados (p. 1501, linhas 1737–1749).

Portanto, a graduação não é uma decoração determinada somente pela imagem geométrica da curva: a parametrização por arcos integra os dados que identificam geradores e diferenciais.

## 2. Fórmula local disponível

A convenção Khovanov da Seção 6 é:
\[
\delta(x')-\delta(x)=-2e(\varphi)
\]
para um domínio de conexão \(\varphi\) entre pontos de uma mesma curva (Lema 6.1). Para um ponto de interseção entre duas curvas, o Lema 6.2 dá
\[
\delta(\bullet)=\delta(y)-\delta(x)-\frac12+2e(\varphi).
\]
A prova dos Lemas 6.1–6.4 não exige linearidade das curvas; os autores calculam os domínios básicos por segmentos nas faces e sua medida de Euler (pp. 1501–1502).

Se \(a_1,a_2\) são os arcos parametrizadores, \(x\in\gamma\cap a_j\) e \(x'=\gamma\cap D(a_j)\) são pontos correspondentes após colocar os arcos em posição transversal mínima, e \(\varphi_j\) é o domínio de conexão efetivamente escolhido entre eles, então
\[
\Delta_j=\delta(x')-\delta(x)=-2e(\varphi_j).
\]
Esta é a fórmula que deve ser usada para calcular o shift. Não se pode substituir \(e(\varphi_j)\) por zero apenas porque \(D\) fixa a curva.

## 3. O que a estabilização geométrica resolve — e o que não resolve

O resultado geométrico anterior fornece um representante de \(D\) que é identidade numa vizinhança de \(s_{2n}(0)\). Isso fixa a curva imersa e suas tangentes. Porém, a parametrização Khovanov continua sendo dada pelos arcos \(a_1,a_2\). O representante de mapping class pode mover esses arcos mesmo quando deixa a curva fixa.

Assim, a identificação dos geradores antes/depois não é necessariamente a identidade. O conjunto de pontos \(\gamma\cap a_j\), a ordem em que aparecem no arco e os domínios que conectam as interseções precisam ser comparados.

O Teorema 5.2 assegura naturalidade de \(\widetilde{Kh}\) sob a ação de mapping classes, mas não fornece por si só o shift absoluto dos geradores quando a parametrização é mantida fixa. A própria discussão da Figura 17, p. 1517, assinala que a descrição por cisalhamento ali é não graduada e que os dados de graduação são sutis.

## 4. Critério de shift nulo

Para cada arco parametrizador \(a_j\), fixe uma correspondência entre os geradores de \(\gamma\cap a_j\) e os de \(\gamma\cap D(a_j)\), compatível com a isotopia e com a ordem dos pontos. Se os domínios de conexão correspondentes puderem ser escolhidos com
\[
e(\varphi_j)=0
\]
para todos os geradores, então \(\Delta_j=0\) para todos eles. Para concluir preservação da decoração absoluta, também é necessário verificar que a identificação preserva os rótulos dos diferenciais e a graduação quântica.

Se os domínios tiverem medidas de Euler diferentes, a mudança de \(\delta\) pode depender do gerador. Nesse caso não existe necessariamente um shift global único; deve-se verificar se as mudanças são compatíveis com uma equivalência bigraduada de complexos.

## 5. Dados ainda necessários para calcular \(\Delta_D(n)\)

1. Extrair da Figura 13(c) os dois arcos parametrizadores com seus extremos e orientação, no mesmo modelo de punctures usado na Figura 14(d).
2. Aplicar a matriz \(D=\left(\begin{smallmatrix}1&2\\0&1\end{smallmatrix}\right)\) aos arcos, mantendo a curva especial fixa pelo representante de suporte disjunto.
3. Colocar \(a_j\) e \(D(a_j)\) em posição mínima relativa a \(s_{2n}(0)\), sem atravessar punctures ou alterar a classe relativa.
4. Listar as interseções correspondentes e decompor os domínios \(\varphi_j\) em regiões básicas da Figura 16.
5. Somar as medidas de Euler e aplicar \(\Delta_j=-2e(\varphi_j)\); conferir os rótulos \(S^i,D^{i/2}\) e a graduação quântica.

A figura esquemática, sem coordenadas combinatórias ou uma codificação exata dos arcos, não permite executar honestamente os itens 1–4. Não se atribui valor a \(\Delta_D(n)\).

## 6. Conclusão

**Demonstrado:** a curva geométrica pode ser fixada ponto a ponto pelo representante do twist horizontal.

**Demonstrado pela fonte:** a graduação Khovanov é lida por meio dos dois arcos parametrizadores; diferenças de graduação entre geradores são calculadas por \(-2e(\varphi)\).

**Em aberto:** a correspondência exata entre os geradores definidos pelos arcos antes e depois do twist, os domínios de conexão correspondentes e, portanto, o shift absoluto \(\Delta_D(n)\) e a preservação da bigraduação.

Referência: Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Compositio Math. 160 (2024), §§5.1, 6.1–6.3, especialmente Figuras 13, 14 e 16, pp. 1496–1503. DOI: https://doi.org/10.1112/S0010437X24007152.
