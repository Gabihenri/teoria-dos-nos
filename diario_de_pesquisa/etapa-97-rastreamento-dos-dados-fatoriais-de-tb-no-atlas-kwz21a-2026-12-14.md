# Etapa 97 — Rastreamento dos dados fatoriais de T_b no atlas KWZ21a — 14/12/2026

## 1. Fontes primárias consultadas

- Artigo KWZ24, §7.8 e Tabela 2: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8
- Atlas KWZ21a: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Entrada T_{4_1}: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Entrada T_b: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

## 2. O que o artigo afirma

KWZ24 §7.8 afirma que T_b é obtido pela soma de tangles de duas cópias de T_{4_1}, depois de rotacionar uma delas por \(\pi/2\). A Tabela 2 fornece o invariante final de T_b.

A afirmação descreve a construção topológica, mas o texto consultado não especifica, em relação à parametrização marcada usada para os slopes:
- o eixo geométrico da rotação;
- a identificação dos quatro pontos de fronteira antes e depois da rotação;
- o transporte do puncture distinguido;
- a transformação dos dois arcos parametrizadores;
- a palavra Morse do exemplar já rotacionado.

## 3. O que o atlas publica

O índice do atlas KWZ21a lista entradas separadas para T_{4_1}, T_a e T_b.

A página T_{4_1} publica:
\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0}
\]
com orientação superior \((1,0)\).

A página T_b publica:
\[
\texttt{l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2}
\]
com orientação superior \((1,1)\).

A página T_b contém a palavra Morse final e seus resultados de Bar–Natan/Khovanov, mas não exibe uma decomposição em duas palavras fatoriais, nem um registro intermediário do tangle rotacionado. A página T_{4_1} tampouco identifica qual representante rotacionado foi usado como segundo fator.

## 4. Consequência lógica

Os dados publicados no atlas são suficientes para reproduzir ou verificar o cálculo do invariante do tangle final a partir da entrada T_b, mas não são suficientes, por si sós, para reconstruir a rotação dos fatores que a descrição topológica de §7.8 menciona.

Não se pode deduzir a transformação de fronteira comparando apenas as duas palavras Morse finais: elas codificam tangles inteiros em apresentações retangulares, e a palavra de T_b não vem acompanhada de uma fatoração marcada. Além disso, a soma do kht++ atua sobre complexos de invariantes já calculados, e não constitui uma rotação geométrica automática da palavra Morse.

## 5. Distinção entre dados conhecidos e ausentes

**Conhecido:**
- descrição topológica de T_b como soma de duas cópias de T_{4_1}, com uma rotação de \(\pi/2\);
- palavra Morse final e orientação superior de T_b;
- palavra Morse e orientação superior da entrada T_{4_1};
- multicurva final publicada de T_b.

**Não localizado nas fontes públicas consultadas:**
- palavra Morse/arquivo de entrada do segundo fator após rotação;
- identificação pontual da fronteira que implementa essa rotação;
- marcação do puncture distinguido e dos arcos parametrizadores para ambos os fatores;
- log de execução que conecte os dois fatores ao resultado T_b.

## 6. Conclusão e plano

A lacuna não deve ser preenchida por ajuste de matriz aos slopes. O caminho de verificação passa por obter dos autores ou de arquivos computacionais originais a apresentação marcada do segundo fator, ou então reconstruir geometricamente a rotação a partir dos diagramas originais em resolução suficiente, estabelecendo explicitamente a identificação da fronteira e o transporte da marcação.

A entrada T_b isolada permite estudar o tangle final, mas não documenta a transformação do fator antes da soma.

## 7. Classificação

- **Confirmado:** KWZ24 §7.8 descreve a construção por soma com uma rotação de \(\pi/2\).
- **Confirmado:** KWZ21a publica entradas independentes para T_{4_1} e T_b, com palavras Morse e orientações superiores próprias.
- **Não localizado:** a palavra/arquivo do fator rotacionado e os dados da marcação transportada.
- **Não determinado:** a classe de mapeamento e a matriz de slopes da rotação.
- **Sem alegação de novidade.**
