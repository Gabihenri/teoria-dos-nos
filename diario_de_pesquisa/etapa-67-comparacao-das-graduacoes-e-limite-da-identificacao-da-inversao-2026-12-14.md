# Etapa 67 — comparação das graduações e limite da identificação da inversão — 14/12/2026

**Estado:** comparação visual e textual direta das tabelas de KWZ22 e de *Thin links and Conway spheres*. Os dados estão recuperados, mas a identificação de \(T_{4_1}\) com \(4_1^1\) ou \(4_1^2\) não está demonstrada por uma simples comparação numérica.

## 1. Dados da Tabela 1 de Thin links and Conway spheres

A página impressa 1512 (PDF, página 46 na contagem zero) contém a Tabela 1 e apresenta explicitamente o tangle \(T_{4_1}\). A tabela registra:

- \(\widetilde{\mathrm{Kh}}(T_{4_1})\): \(\mathbf{s}_4(\infty):\delta_-^3+\delta_-^4\) e \(\mathbf{r}_1(4):\delta_-^3\);
- \(\mathrm{HFT}(T_{4_1})\): \(\mathbf{s}_4(\infty):\delta_-^3+\delta_-^4\) e \(\mathbf{r}(4):\delta_-^3\);
- espaço de preenchimentos finos: \(\Theta(T_{4_1})=\{\infty\}\).

A nota da tabela esclarece que os dados brutos e as orientações do tangle que fixam a graduação absoluta em \(\delta\) estão em KWZ21a. A graduação absoluta de HFT foi escolhida para coincidir com a de Khovanov.

## 2. Dados de KWZ22 para as duas inversões

Na seção 4, p. 238–239, de *Khovanov homology and strong inversions*, os autores dão a fórmula explícita:
\[
\chi(4_1^1)=h^{2.5}\delta^{5.5}V_x\oplus h^{6.5}\delta^{4.5}V_x.
\]
A figura da tabela mostra separadamente os painéis de 4_1^1 e 4_1^2, com dois números de referência no canto inferior esquerdo de cada painel. O texto explica que o número superior indica a coordenada delta e o inferior a coordenada homológica do canto inferior-esquerdo da grade; eles são uma origem de referência para ler os pontos da grade, não uma lista de todos os bigradings dos geradores. O texto alerta que, na comparação com a referência [10] daquele artigo, a graduação \(\delta\) tem sinal oposto e a graduação quântica é duas vezes maior.

## 3. Por que a identificação ainda não está fechada

Não é válido igualar diretamente a expressão de KWZ22 com a linha da Tabela 1 de 2024:
- as duas publicações usam convenções e normalizações de graduação que precisam ser traduzidas com cuidado;
- o aviso de inversão de sinal e duplicação do quantum em KWZ22 é explicitamente relativo à referência [10] de sua bibliografia, não constitui por si só uma regra de conversão automática para a tabela de 2024;
- os registros kht++ fornecem palavras Morse e orientação dos extremos superiores, mas não declaram o rótulo de Sakuma \(4_1^1\) ou \(4_1^2\);
- a Tabela 1 de 2024 fixa o \(\delta\) absoluto da apresentação \(T_{4_1}\), mas não identifica explicitamente a inversão forte por número.

Assim, a comparação estabelece os dados de cada fonte, mas não a correspondência entre as duas notações. Para completar a identificação, será necessário consultar a referência [10] de KWZ22 e rastrear as convenções intermediárias, ou encontrar uma declaração direta dos autores sobre qual inversão está representada pela palavra Morse KWZ21a.

## 4. Resultado geométrico que permanece

O artigo de 2024 afirma que a troca entre as duas inversões fortes do figure-eight produz o tangle espelhado. Isso é compatível com a necessidade de controlar o espelhamento e a marcação da fronteira, mas não determina a rotação usada na soma de \(T_b\), nem a permutação dos quatro punctures.

A transformação plana padrão \(s\mapsto-1/s\) continua sendo apenas uma derivação condicional para uma marcação cartesiana específica; não é promovida a mapa da construção \(T_b\).

## 5. Próximo passo

1. Identificar precisamente a referência [10] em KWZ22 e comparar suas convenções com a normalização de 2024.
2. Verificar se a referência [10] contém o mesmo tangle diagramático ou uma identificação da inversão por \(k\), fechamento \(0/\infty\), ou enquadramento.
3. Se isso identificar a inversão, registrar a conclusão como correspondência entre apresentações, sem confundi-la com a marcação dos quatro punctures.
4. Continuar buscando o mapa de fronteira específico da soma \(T_b\).

## 6. Fontes

- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Compositio Math. 160 (2024), Tabela 1, p. 1512; §7.6–7.8. DOI 10.1112/S0010437X24007152. https://arxiv.org/abs/2105.06308
- Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, Open Book Series 5 (2022), §4, pp. 238–239. DOI 10.2140/obs.2022.5.223. https://arxiv.org/abs/2104.13592
- Base kht++ KWZ21a: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html

## 7. Classificação

- **Fato confirmado:** Tabela 1 de 2024 registra as componentes especiais em \(\delta=3,4\), a componente racional em slope \(4\) e \(\Theta(T_{4_1})=\{\infty\}\).
- **Fato confirmado:** KWZ22 distingue \(4_1^1\) e \(4_1^2\), fornece a fórmula de \(4_1^1\) e uma tabela visual com coordenadas absolutas para ambos.
- **Limite:** as normalizações entre as duas publicações ainda não foram reconciliadas.
- **Não demonstrado:** a correspondência entre a palavra Morse KWZ21a e o rótulo \(4_1^1\) ou \(4_1^2\).
- **Não demonstrado:** o mapa marcado de fronteira para a rotação e a soma que definem \(T_b\).

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
