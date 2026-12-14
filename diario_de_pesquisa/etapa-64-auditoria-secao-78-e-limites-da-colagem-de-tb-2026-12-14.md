# Etapa 64 — auditoria da seção 7.8 e limites da colagem de T_b — 14/12/2026

**Estado:** a afirmação publicada sobre a construção de \(T_b\) foi confirmada diretamente; a seção 7.8 não fornece uma figura adicional nem uma identificação marcada da fronteira que permita recuperar a permutação dos punctures.

## 1. Texto primário da seção 7.8

A seção 7.8, “Exotica”, afirma que \(T_b\), da Tabela 2, é obtido tomando a soma de tangles de duas cópias de \(T_{4_1}\), da Tabela 1, depois de rotacionar uma delas por \(\pi/2\).

O texto explica ainda que \(T_b\) não admite A-link filling porque seus invariantes contêm componentes especiais em graduações \(\delta\) adjacentes em duas inclinações distintas. Essa explicação é sobre o invariante e não especifica o mapa de fronteira.

## 2. O que as figuras realmente mostram

A Tabela 1 apresenta o diagrama de \(T_{4_1}\), e a Tabela 2 apresenta os diagramas de \(T_a\) e \(T_b\). Os diagramas são úteis para visualizar os tangles, mas não rotulam individualmente os quatro extremos, não marcam o puncture especial \(*\), não desenham os dois arcos parametrizadores de \(S^2_{4,*}\) e não mostram as duas cópias de \(T_{4_1}\) antes e depois da rotação com uma correspondência de extremos.

A seção 7.8 não acrescenta uma figura de construção para a soma. A rotação de \(\pi/2\) é enunciada verbalmente.

## 3. Separação definitiva entre duas operações

Há duas operações distintas no artigo:

1. **Figura 1, convenção geral de colagem:** o tangle do lado direito é obtido rotacionando \(T_2\) em torno do eixo vertical. A figura demonstra a simetria da decomposição do link e fixa a convenção de colagem usada na definição de preenchimento racional.
2. **Seção 7.8, construção de \(T_b\):** uma cópia de \(T_{4_1}\) é rotacionada por \(\pi/2\) antes da soma de tangles.

Não há afirmação no artigo de que essas duas operações sejam a mesma transformação de fronteira. Não as identificamos.

## 4. O que pode e o que não pode ser inferido

Podemos afirmar:
- \(T_b\) é a soma de duas cópias de \(T_{4_1}\), com uma delas rotacionada por \(\pi/2\);
- os diagramas publicados de \(T_{4_1}\) e \(T_b\) estão nas Tabelas 1 e 2;
- a parametrização padrão de \(S^2_{4,*}\) é descrita separadamente na Figura 13 e no Exemplo 5.4;
- os arquivos kht++ publicados dão orientações das extremidades superiores, mas não uma identificação rotulada de todos os quatro punctures.

Não podemos inferir apenas dessas fontes:
- qual eixo tridimensional e qual sentido orientado foram usados na rotação de \(T_b\);
- qual puncture é o especial em cada cópia;
- a bijeção dos quatro punctures antes/depois da rotação;
- a identificação exata dos dois pares de extremos na soma;
- a matriz em \(SL(2,\mathbb Z)\) ou a transformação projetiva efetiva em slopes;
- a identidade dos rótulos de trabalho A3, B2, C2, C3, D2, E2 e E3.

## 5. Consequência metodológica

A derivação anterior \(s\mapsto -1/s\) continua correta para a rotação anti-horária padrão de \(90^\circ\) no modelo plano de coordenadas explicitamente escolhido. Entretanto, não se pode promovê-la a descrição da rotação tridimensional da seção 7.8 sem uma identificação marcada da fronteira. A ação efetiva pode depender de conjugação pelas parametrizações de cada cópia e pela identificação da soma.

Também não é correto usar a diferença dos sufixos superiores dos arquivos kht++ como se fosse uma permutação dos quatro punctures. Esses sufixos registram somente as orientações das extremidades superiores do diagrama Morse.

## 6. Próximo passo viável

A próxima investigação deve procurar a figura de construção em material suplementar, notas dos autores ou a versão de preprint/arquivos-fonte que tenha sido usada para preparar a Tabela 2. Em paralelo, devemos examinar os diagramas vetoriais originais e a orientação de cada componente. Se nenhum documento publicar a identificação marcada, a ação em slopes deve permanecer indeterminada a partir dos dados disponíveis, e será necessário formular explicitamente uma convenção adicional antes de qualquer cálculo.

## 7. Fontes primárias

- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), seção 7.8, p. 1518; Tabela 1, p. 1512; Tabela 2, p. 1519.
- PDF do artigo: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin_links_and_conway_spheres.pdf
- Preprint: https://arxiv.org/abs/2105.06308
- Base KWZ21a/kht++: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Kotelskiy, Watson e Zibrowius, *Immersed curves in Khovanov homology*, arXiv:1910.14584, para a construção e os invariantes de tangles apontados pelos autores.

## 8. Classificação

- **Fato textual confirmado:** construção de \(T_b\) por soma de duas cópias de \(T_{4_1}\), com uma rotacionada por \(\pi/2\).
- **Fato visual confirmado:** Tabelas 1 e 2 apresentam diagramas de \(T_{4_1}\) e \(T_b\).
- **Limite documental:** não há, na seção 7.8 nem nas tabelas, identificação marcada dos quatro extremos que determine a ação na esfera quatro-puncionada.
- **Derivação condicional preservada:** \(s\mapsto-1/s\) para o quarto de volta padrão no plano, sem identificação com a rotação efetiva da soma.
- **Não demonstrado:** correspondência dos sete rótulos A3, B2, C2, C3, D2, E2 e E3.

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
