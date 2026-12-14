# Etapa 60 — auditoria dos diagramas de T_{4_1}, T_b e dos pontos de fronteira — 14/12/2026

**Estado:** diagramas primários localizados e comparados; permutação dos extremos e ação em slopes ainda não determinada, pois as figuras não trazem marcação suficiente.

## 1. Fontes visuais primárias recuperadas

Foram examinadas diretamente as figuras do artigo de Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*:

- Figura 1, p. 1471: convenção de colagem de dois Conway tangles. O segundo tangle é substituído por \(\mathfrak{s}T\), descrito como o resultado de girar \(T_2\) em torno do eixo vertical. A legenda também observa que girar o enlace inteiro na figura da direita recupera a ordem invertida da soma.
- Tabela 1, p. 1512: apresenta o diagrama de \(T_{4_1}\), juntamente com os invariantes \(\widetilde{\mathrm{Kh}}(T_{4_1})\) e \(\mathrm{HFT}(T_{4_1})\).
- Tabela 2, p. 1519: apresenta os diagramas de \(T_a\) e \(T_b\), bem como os invariantes correspondentes.

A Figura 1 e os diagramas das tabelas têm funções distintas: a primeira fixa a convenção geral de colagem; as tabelas identificam os tangles concretos usados no exemplo.

## 2. O que os desenhos permitem afirmar

1. \(T_{4_1}\) é um Conway tangle de quatro extremidades, apresentado como tangle associado ao exterior do nó figura-oito.
2. \(T_b\) é outro Conway tangle, apresentado na Tabela 2.
3. A seção 7.8 declara explicitamente que \(T_b\) é obtido pela soma de duas cópias de \(T_{4_1}\), depois de rotacionar uma delas por \(\pi/2\).
4. A Figura 1 define uma operação de rotação em torno do eixo vertical para a convenção de colagem. Ela não declara que essa rotação seja a mesma rotação de \(\pi/2\) usada na construção de \(T_b\).

## 3. Limite da reconstrução a partir das figuras publicadas

Os desenhos da Tabela 1 e da Tabela 2 não identificam individualmente os quatro extremos com nomes, não assinalam a ordem cíclica dos punctures, e não exibem os dois arcos parametrizadores da identificação com \(S^2_{4,*}\). Também não fornecem uma orientação completa dos extremos ou a escolha do extremo distinguido usada na definição do invariante.

Assim, embora seja possível descrever visualmente a rotação e a soma de tangles, ainda não é possível derivar sem convenções adicionais:
- a permutação rotulada dos quatro punctures;
- a ação induzida na base de slopes;
- a matriz em \(SL(2,\mathbb Z)\) ou sua classe projetiva;
- a identificação individual dos pontos anteriormente chamados A3, B2, C2, C3, D2, E2 e E3.

Atribuir esses rótulos com base apenas na posição aparente dos fios seria uma inferência não certificada. Eles permanecem como rótulos de trabalho, não como identificações verificadas da fonte.

## 4. Próximo dado necessário

A reconstrução exige uma figura ou descrição marcada que contenha simultaneamente:
1. os quatro extremos do tangle e sua ordem cíclica;
2. o extremo distinguido \(*\);
3. os dois arcos pontilhados que parametrizam \(\partial B^3\setminus\partial T\) por \(S^2_{4,*}\);
4. a orientação do eixo e o sentido da rotação de \(\pi/2\);
5. a identificação da fronteira usada na soma de tangles.

O artigo remete à parametrização padrão nas Figuras 13(b) e 13(c), mas essas figuras ilustram o tangle pretzel \(P_{2,-3}\), não \(T_{4_1}\) ou \(T_b\). Portanto, não podem ser transplantadas para esses tangles sem uma identificação adicional.

## 5. Classificação do resultado

- **Fato textual confirmado:** descrição de \(T_b\) como soma de duas cópias de \(T_{4_1}\), com rotação de \(\pi/2\).
- **Fato visual confirmado:** diagramas de \(T_{4_1}\) e \(T_b\) estão nas Tabelas 1 e 2.
- **Fato geométrico confirmado:** a convenção geral da Figura 1 usa a rotação em torno do eixo vertical.
- **Não demonstrado:** a correspondência rotulada dos quatro punctures e a matriz projetiva da rotação.
- **Não demonstrado:** a correspondência dos rótulos A3, B2, C2, C3, D2, E2 e E3 aos punctures da construção publicada.

## 6. Referência

A. Kotelskiy, L. Watson e C. Zibrowius, “Thin links and Conway spheres”, *Compositio Mathematica* 160 (2024), 1467–1524, DOI: https://doi.org/10.1112/S0010437X24007152. Ver Figura 1 (p. 1471), Tabela 1 (p. 1512), Tabela 2 (p. 1519), seção 7.8 (p. 1518) e Exemplo 5.4 (Figuras 13(b)–(c)).

Dados computacionais primários citados pelos autores: base kht++ KWZ21a, com entradas para \(T_{4_1}\) e \(T_b\). A entrada de \(T_b\) confirma o código de entrada Morse, mas os dados algébricos não substituem a marcação geométrica dos quatro extremos.

## 7. Ressalvas

Pesquisa em andamento. Não há alegação de originalidade ou prioridade. Bibliografia preliminar. Nenhuma matriz de rotação ou identificação de perfurações foi inferida sem a marcação necessária. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
