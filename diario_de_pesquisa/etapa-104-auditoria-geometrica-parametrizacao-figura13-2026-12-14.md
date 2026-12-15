# Etapa 104 — Auditoria geométrica da parametrização da Figura 13 — 14/12/2026

## 1. Objetivo

Reexaminar a Figura 13 de Kotelskiy–Watson–Zibrowius (KWZ24) para separar a parametrização padrão da esfera quatro-puncturada das curvas invariantes específicas do tangle pretzel \(P_{2,-3}\). A pergunta é se a figura fornece dados suficientes para calcular as interseções dos dois arcos parametrizadores com a curva \(c_\infty\) da Etapa 103.

## 2. O que a fonte primária estabelece

Na p. 1498, Exemplo 5.4, os autores dizem que a esfera quatro-puncturada apontada é desenhada como o plano mais o ponto no infinito menos quatro punctures, e que sua parametrização padrão é indicada por dois arcos pontilhados nas Figuras 13(b) e 13(c). Os autores identificam essa esfera parametrizada com \(\partial B^3\setminus\partial T\), em conformidade com o Teorema 3.1.

A Figura 13(a) é o tangle pretzel \(P_{2,-3}\). As curvas sólidas e tracejadas nos painéis (b) e (c) são, respectivamente, os invariantes \(\widetilde{BN}(P_{2,-3})\) e \(\widetilde{Kh}(P_{2,-3})\); não são os arcos parametrizadores.

Na p. 1500, §6.1, os autores explicam que a parametrização Khovanov/Bar–Natan difere da parametrização HFT: são dois arcos, em vez de quatro, e um puncture é especial. No recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), o puncture especial é representado por quadrados marcados e os outros três por pontos marcados. Os arcos terminam nos vértices dos quadrados, como desenhado na Figura 13(d).

## 3. Leitura visual controlada da Figura 13

A inspeção da página original permite confirmar:
- painel (a): o tangle pretzel e a posição dos quatro punctures na representação esférica;
- painéis (b) e (c): a parametrização por dois arcos pontilhados, sobre a qual são desenhados os invariantes do pretzel;
- painéis (d) e (e): os levantamentos dos invariantes e da parametrização ao recobrimento \(\mathbb R^2\setminus\mathbb Z^2\);
- quadrados marcados: cópias do puncture especial;
- pontos circulares: cópias dos três punctures não especiais;
- regiões cinzentas: faces não adjacentes e suas pré-imagens, não os próprios arcos parametrizadores.

A figura confirma que os extremos dos arcos levantados pertencem a vértices dos quadrados marcados. Ela não fornece, em forma textual ou combinatória, uma lista de coordenadas orientadas desses vértices nem palavras de caminho para os dois arcos no recobrimento.

## 4. Consequência para a curva \(c_\infty\)

Na base modular adotada nas etapas 101–103, \(c_\infty\) tem classe \((0,1)\) no toro e sua projeção é a curva essencial de slope infinito na esfera. Para um caminho relativo \(\beta_i\), o teste relevante continua sendo o número algébrico de interseção
\[
\beta_i\cdot c_\infty.
\]
A Figura 13 permite localizar a estrutura do recobrimento e os tipos de endpoints, mas não permite, sem reconstrução adicional, calcular esses números para os dois arcos.

Em particular, não se deve:
1. tomar os contornos das regiões cinzentas como os arcos;
2. tomar automaticamente os centros das faixas como os arcos;
3. identificar os vértices dos quadrados com os endpoints do retângulo de entrada do kht++;
4. transferir a posição dos punctures do pretzel para o tangle \(T_{4_1}\) sem a identificação de fronteira correspondente.

## 5. Separação entre parametrização e tangle

A parametrização padrão é parte do modelo da esfera quatro-puncturada e não pertence exclusivamente ao pretzel. Portanto, os dois arcos podem ser usados como referência para outros tangles, inclusive \(T_{4_1}\), desde que seja especificado como a fronteira do tangle está identificada com essa esfera parametrizada.

O que não pode ser transportado do exemplo é a posição dos invariantes do pretzel ou uma identificação presumida entre seus punctures e os endpoints dos tangles do atlas kht++.

## 6. Próximo dado necessário

Para fechar o cálculo relativo, precisamos de uma destas duas formas equivalentes de informação:
- uma descrição combinatória dos dois arcos como caminhos no recobrimento, com vértices iniciais/finais e sequência de células atravessadas; ou
- uma figura de maior resolução/arquivo-fonte da construção da parametrização, com orientação e identificação explícita dos quatro punctures.

Com isso, podemos colocar os caminhos em posição transversal a uma representante de \(c_\infty\), contar as interseções com sinal e calcular \(\beta_i\cdot c_\infty\). Até lá, atribuir valores como 0, 1 ou -1 seria especulativo.

## 7. Classificação

- **Confirmado pela fonte:** a parametrização Khovanov usa dois arcos pontilhados; o puncture especial é representado por quadrados no recobrimento e os outros por pontos.
- **Confirmado pela fonte:** os arcos levantados terminam em vértices dos quadrados.
- **Confirmado pela fonte:** as curvas sólidas/tracejadas são invariantes do pretzel \(P_{2,-3}\), não os arcos parametrizadores.
- **Conclusão metodológica:** a parametrização pode ser reutilizada para \(T_{4_1}\), mas exige a identificação marcada da fronteira.
- **Não calculado:** os números \(\beta_i\cdot c_\infty\).
- **Não determinado:** a classe de mapeamento efetiva da rotação de §7.8.
- **Sem alegação de novidade.**

## 8. Referências

- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin links and Conway spheres”, *Compositio Mathematica* 160 (2024), pp. 1498–1500, Figura 13, Exemplo 5.4 e §6.1, DOI 10.1112/S0010437X24007152.
- Etapas 87, 102 e 103 deste diário.
