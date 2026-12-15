# Etapa 106 — Retração ao quiver, identificação da fronteira e slope infinito — 14/12/2026

## 1. Fonte primária examinada

A. Kotelskiy, L. Watson e C. Zibrowius, “Immersed Curves in Khovanov Homology”, arXiv:1910.14584v2, §§1.2–1.4, Figuras 1, 2 e 5, Teoremas 1.5 e 1.13.

PDF: https://arxiv.org/pdf/1910.14584

Foram examinados o texto integral das páginas 2–7 e as imagens das Figuras 1 e 5.

## 2. Modelo topológico da Figura 1

Os autores definem \(S^2_{4,*}\) como uma esfera com quatro punctures, um deles especial, equipada com:
- dois arcos parametrizadores cinzentos que separam os outros três punctures;
- um quiver embutido;
- chords de fronteira no puncture especial rotulados \(S\) e \(D\).

A superfície se retrai por deformação ao quiver. O quiver tem dois vértices, um loop \(D\) em cada vértice e duas arestas \(S\) entre os vértices, com orientação oposta. Seu grafo subjacente conectado tem
\[
V=2,\qquad E=4,\qquad \operatorname{rank}H_1=E-V+1=3.
\]
Isso coincide com o fato de uma esfera com quatro punctures ter tipo de homotopia de um bouquet de três círculos. É uma verificação topológica de consistência da retração, não uma identificação dos arcos parametrizadores com arestas específicas do quiver.

## 3. O que os arcos realmente codificam

Pela definição e pelo texto após o Exemplo 1.6:
- pontos de interseção de uma curva imersa com os dois arcos parametrizadores correspondem aos geradores do complexo;
- segmentos da curva, após a retração, determinam caminhos no quiver;
- esses caminhos determinam potências de \(S\) ou \(D\) que aparecem nos componentes do diferencial.

Logo, os arcos são dados auxiliares da parametrização algébrica usada na classificação. Não são, por si, uma base de \(H_1\), nem devem ser confundidos com os ciclos fechados do quiver.

## 4. Distinção fundamental da §1.4

A §1.4 afirma expressamente que:
1. \(S^2_{4,*}\) tem uma parametrização por dois arcos;
2. a noção de curvas imersas com sistemas locais em \(S^2_{4,*}\) não exige a escolha dessa parametrização;
3. a fronteira do tangle, após retirar os quatro extremos, também é uma esfera quatro-puncturada com puncture especial;
4. pode-se identificar a fronteira do tangle com \(S^2_{4,*}\);
5. a questão da naturalidade dessa identificação é não trivial.

A Figura 5 ilustra a identificação para o tangle pretzel \(T_{2,-3}\). Ela não constitui, por si só, a identificação marcada para \(T_{4_1}\).

O Teorema 1.13 demonstra a naturalidade dos invariantes sob a ação do grupo de mapeamentos que fixa o extremo especial, sobre \(\mathbb F_2\). Os autores dizem esperar resultado análogo sobre campos gerais, mas não o demonstram ali.

## 5. Consequência para \(c_\infty\)

O slope \(\infty\) é definido na estrutura de slopes da fronteira parametrizada do tangle (KWZ24, §5.3). Já a Figura 1 de KWZ19 é uma parametrização abstrata de \(S^2_{4,*}\).

Para representar \(c_\infty\) no quiver, é necessário escolher e registrar uma identificação marcada
\[
\phi:\partial B^3\setminus\{\text{quatro extremos}\}\longrightarrow S^2_{4,*}
\]
que transporte:
- os quatro punctures e o puncture especial;
- a orientação da fronteira;
- a convenção de slopes de KWZ24;
- os dois arcos parametrizadores e o quiver.

Sem \(\phi\), não há curva específica \(c_\infty\) no desenho do quiver. A retração por deformação não supre essa falta: ela transporta classes depois que a curva e a identificação estão definidas.

## 6. Verificação homológica e limite do cálculo

A retração permite identificar grupos fundamentais e homologia da superfície com os do grafo, após fixar a retração. Entretanto:
- os arcos parametrizadores são caminhos/objetos relativos na superfície, não automaticamente classes fechadas em \(H_1\);
- a informação de endpoints e de classes relativas depende da marcação e da identificação;
- o cálculo de interseção algébrica com \(c_\infty\) requer curvas representadas simultaneamente na mesma superfície marcada.

Portanto, nesta etapa não atribuímos coordenadas ao puncture especial, não inventamos palavras de caminho para os arcos e não calculamos \(\alpha_i\cdot c_\infty\).

## 7. Efeito sobre a hipótese da rotação de §7.8

O Teorema 1.13 fornece o princípio de transporte uma vez conhecida a classe \(\rho\). Não identifica qual \(\rho\) corresponde à rotação espacial de \(\pi/2\) mencionada em KWZ24 §7.8.

A matriz candidata \(A=\begin{pmatrix}0&1\\-1&4\end{pmatrix}\) permanece condicional. Não há, nesta etapa, prova de que ela represente a rotação efetiva. Para avançar será necessário:
1. obter a identificação marcada da fronteira de \(T_{4_1}\);
2. escrever a rotação espacial como homeomorfismo dessa fronteira;
3. transportar esse homeomorfismo por \(\phi\) e obter sua classe \(\rho\);
4. calcular a ação em slopes e comparar com os dados de \(T_b\).

## 8. Classificação dos resultados

- **Confirmado:** o grafo do quiver tem primeiro número de Betti 3, compatível com a esfera quatro-puncturada.
- **Confirmado:** os arcos parametrizadores codificam geradores por interseção e diferenciais por caminhos retraídos ao quiver.
- **Confirmado:** a identificação da fronteira do tangle com \(S^2_{4,*}\) é uma escolha topológica adicional; a Figura 5 ilustra apenas o pretzel \(T_{2,-3}\).
- **Confirmado:** Teorema 1.13 garante naturalidade sobre \(\mathbb F_2\) para mapeamentos que fixam o puncture especial.
- **Não determinado:** imagem de \(c_\infty\) no quiver para \(T_{4_1}\).
- **Não determinado:** classe \(\rho\) da rotação de §7.8.
- **Condicional:** a matriz \(A\) e os cálculos modulares anteriores.
- **Sem alegação de novidade.**

## 9. Referências

- Kotelskiy, Watson e Zibrowius, “Immersed Curves in Khovanov Homology”, arXiv:1910.14584v2, §§1.2–1.4, Figuras 1, 2 e 5, Teoremas 1.5 e 1.13. https://arxiv.org/abs/1910.14584
- Kotelskiy, Watson e Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), §§5.3 e 7.8. DOI: 10.1112/S0010437X24007152.
- Diário de pesquisa, Etapas 102–105.
