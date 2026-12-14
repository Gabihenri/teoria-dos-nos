# Etapa 92 — Conferência direta do atlas KWZ21a — 14/12/2026

## 1. Páginas originais consultadas

A página de índice do atlas kht++ lista explicitamente \(T_{4_1}\) e \(T_b\):
https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html

Páginas individuais:
- https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

## 2. Entradas verificadas

A página \(T_{4_1}\), seção “Input data and context”, registra:
\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0}
\]
e orientação superior \((1,0)\).

A página \(T_b\), na mesma seção, registra:
\[
\texttt{l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2}
\]
e orientação superior \((1,1)\).

As páginas exibem ainda os registros dos cálculos kht++, com datas de 1º de maio de 2021 para os resultados iniciais de ambos os tangles. Isso confirma que as palavras e orientações são dados publicados do atlas, e não reconstruções nossas.

## 3. Limite da informação de orientação

No formato kht++, cada bit da lista superior informa se a extremidade superior correspondente está orientada para cima (1) ou para baixo (0). Portanto, \((1,0)\) e \((1,1)\) são dados de orientação das extremidades na apresentação Morse.

Eles não codificam, isoladamente:
- o puncture especial \(*\);
- os dois arcos que parametrizam \(S^2_{4,*}\);
- uma identificação de cada endpoint da palavra com os rótulos de uma figura de Conway;
- a isotopia ou rotação espacial que relaciona os dois tangles.

A diferença entre os vetores de orientação é real e deve ser preservada, mas não pode ser interpretada como a permutação dos punctures sem informação adicional.

## 4. Imagens do atlas

As duas páginas ligam diagramas SVG transparentes:
- \(T_{4_1}\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1/T_4_1-transparent.svg
- \(T_b\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b/T_b-transparent.svg

As páginas HTML foram acessíveis e seus dados textuais foram lidos. Os SVGs, porém, retornaram erro de acesso no navegador desta consulta. Assim, não alego ter inspecionado visualmente os vetores originais nesta etapa.

## 5. Consequência para a investigação

Temos agora confirmação direta de:
1. palavra Morse de \(T_{4_1}\);
2. orientação superior de \(T_{4_1}\);
3. palavra Morse de \(T_b\);
4. orientação superior de \(T_b\);
5. resultados multicurva apresentados no atlas.

A etapa seguinte deve tentar obter o SVG ou outra representação visual verificável e, separadamente, localizar nos arquivos de KWZ21a a convenção de orientação/parametrização. Não se deve inferir o puncture especial nem a matriz de slopes a partir dos vetores binários.

## 6. Classificação

- **Confirmado por fonte primária do atlas:** palavras Morse e orientações superiores.
- **Confirmado:** os registros de cálculo são de maio de 2021.
- **Não acessível nesta consulta:** conteúdo vetorial SVG.
- **Não determinado:** mapa geométrico da rotação e transporte da parametrização apontada.
- **Sem alegação de novidade.**
