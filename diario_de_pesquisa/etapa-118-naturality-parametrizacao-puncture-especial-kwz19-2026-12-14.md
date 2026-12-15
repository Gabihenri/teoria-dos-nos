# Etapa 118 — Naturalidade, parametrização e puncture especial em KWZ19 — 14/12/2026

## 1. Pergunta

O que exatamente precisamos reconstruir para transportar o invariante de um tangle de quatro extremidades para a esfera \(S^2_{4,*}\)? A parametrização por dois arcos é indispensável para a classe geométrica das curvas, ou apenas para suas coordenadas e gradings?

## 2. Definição topológica de tangle apontado — KWZ19, Definition 1.11

KWZ19 distingue:
- um tangle apontado não parametrizado: dois arcos propriamente embutidos na bola (mais possíveis círculos), considerado até isotopia, junto com um extremo distinguido \(*\);
- um tangle apontado parametrizado: os mesmos dados, acrescidos de um círculo orientado na fronteira da bola que contém os quatro extremos.

A parametrização pelo círculo induz um disco de projeção e, portanto, um diagrama, único a menos de movimentos de Reidemeister. A escolha do extremo distinguido é dado separado da orientação do círculo e das orientações dos fios.

Consequência para o atlas: os vetores de orientação superior \((1,0)\) e \((1,1)\) não identificam, por si, o extremo distinguido \(*\). Tampouco determinam a parametrização circular da fronteira.

## 3. Identificação da fronteira e naturalidade — KWZ19, §1.4 e Teorema 1.13

A fronteira do tangle menos os quatro extremos já é uma esfera com quatro punctures. KWZ19 observa que tanto essa fronteira quanto \(S^2_{4,*}\) possuem um puncture distinguido. Pode-se fazer uma identificação entre elas; a pergunta é se o invariante depende da identificação.

Sobre \(\mathbb F_2\), o Teorema 1.13 responde que, para uma aplicação de classe de mapeamento \(\rho\) que fixa o extremo especial,
\[
\widetilde{BN}(\rho(T);\mathbb F_2)
=\rho(\widetilde{BN}(T;\mathbb F_2)),
\]
e analogamente para \(\widetilde{Kh}\) e \(Kh\).

Portanto, não é correto exigir uma identificação canônica de todos os quatro punctures para definir a classe geométrica abstrata do invariante. O requisito topológico essencial é preservar a marcação do extremo especial; as demais identificações são transportadas pela ação do grupo de classes de mapeamento.

A naturalidade citada é demonstrada em característica 2. KWZ19 diz esperar uma afirmação análoga sobre campos gerais, mas não a prova nesse teorema.

## 4. Papel real dos dois arcos parametrizadores — KWZ19, §1.2, Example 1.6 e §6.1

Os dois arcos cinzentos em \(S^2_{4,*}\):
- separam/organizam os três punctures não especiais e definem o modelo parametrizado usado para embutir o quiver;
- permitem ler geradores como interseções das curvas com os arcos;
- permitem ler diferenciais a partir dos caminhos retraídos no quiver.

Há, contudo, uma ressalva decisiva em §6.1: sobre \(\mathbb F_2\), pode-se ignorar a parametrização dada pelo sistema de arcos sem perder informação de \(\widetilde{BN}(T;\mathbb F_2)\), ou equivalentemente de \(\mathcal D(T;\mathbb F_2)\), exceto pelos gradings bigraduados absolutos.

Assim, corrigimos a formulação anterior:
- a classe de homotopia da curva no punctured sphere não exige que fixemos previamente coordenadas de slope;
- para atribuir um número de slope em uma coordenatização escolhida, comparar matrizes e calcular gradings absolutos, precisamos fixar a identificação/parametrização correspondente;
- o puncture especial continua indispensável e não pode ser deduzido apenas dos vetores de orientação do atlas.

## 5. O que Example 6.7 efetivamente oferece

KWZ19, Example 6.7, trata dos invariantes \(\widetilde{Kh}\) de tangles pretzel de duas tranças \(T_{2,-n}\). Para \(n=3\), descreve a decomposição da curva em duas componentes após resolver uma teardrop. Uma componente corresponde a um tangle racional de dois twists; a outra começa e termina no puncture superior direito e contorna duas vezes os dois punctures superiores.

Esse exemplo explica a geometria da Figura 13 de KWZ24, mas não é uma receita para identificar os extremos de \(T_{4_1}\) ou \(T_b\): o objeto é \(P_{2,-3}\), não os tangles do §7.8.

## 6. Consequência para nossa reconstrução de \(T_b\)

A ordem correta de trabalho fica refinada:

1. identificar no modelo de tangle qual dos quatro extremos é o distinguido (*), para cada fator e para o tangle composto;
2. determinar a identificação da fronteira induzida pela operação geométrica de soma de §7.8, transportando esse extremo;
3. só então expressar a ação na esfera marcada e, se desejado, escolher os arcos parametrizadores para converter a ação em slopes e matrizes;
4. comparar os invariantes geométricos após transportar a marcação, não pela simples comparação das strings de Morse.

O dado do atlas atualmente auditado — palavra de slices e orientação dos extremos superiores — não fornece sozinho o extremo distinguido nem a identificação da Conway sphere. Portanto, ainda não determina a classe modular da rotação de \(\pi/2\).

## 7. Classificação e correção de escopo

- **Resultado bibliográfico demonstrado:** naturalidade sobre \(\mathbb F_2\) sob mapeamentos que fixam o puncture especial (KWZ19, Teorema 1.13).
- **Resultado bibliográfico demonstrado:** o sistema de arcos pode ser ignorado para o invariante de curvas sobre \(\mathbb F_2\), exceto pelos gradings absolutos (KWZ19, §6.1).
- **Correção:** não devemos tratar a recuperação dos arcos como pré-requisito para toda a classe geométrica; é pré-requisito para coordenadas, slopes e normalizações absolutas.
- **Ainda desconhecido:** qual extremo do atlas é o extremo distinguido em cada tangle, e como ele é transportado na soma de §7.8.
- **Sem alegação de novidade.**

## 8. Referências

- A. Kotelskiy, L. Watson, C. Zibrowius, *Immersed curves in Khovanov homology*, arXiv:1910.14584v2, Definition 1.11, §1.2, Example 1.6, §1.4, Theorem 1.13, §6.1 e Example 6.7.
- A. Kotelskiy, L. Watson, C. Zibrowius, *Thin links and Conway spheres*, §5.1, Example 5.4 e Figure 13.
