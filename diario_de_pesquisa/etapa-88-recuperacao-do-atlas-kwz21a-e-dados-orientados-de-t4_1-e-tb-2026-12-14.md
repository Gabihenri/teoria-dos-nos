# Etapa 88 — Recuperação do atlas KWZ21a e dados orientados de T4_1 e T_b — 14/12/2026

## 1. Fonte primária recuperada

A página pública do atlas kht++ associada a KWZ21a foi recuperada:
https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html

Ela contém entradas separadas para \(T_{4_1}\) e \(T_b\), com imagem do diagrama, palavra Morse de entrada, orientação dos endpoints superiores e invariantes computados. Não foi possível baixar os SVGs nesta sessão (o servidor rejeitou o acesso direto), mas o HTML textual das páginas está acessível.

Fontes consultadas:
- Índice do atlas: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Página \(T_{4_1}\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Página \(T_b\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

## 2. Dados exatos publicados no atlas

Para \(T_{4_1}\), a página publica:
\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0}
\]
com orientação superior \((1,0)\).

Para \(T_b\), publica:
\[
\texttt{l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2}
\]
com orientação superior \((1,1)\).

Esses dados coincidem com as palavras e cortes reconstruídos nas Etapas 72–73. Logo, a reconstrução combinatória anterior está confirmada independentemente pela página pública do atlas.

Pela semântica documentada do kht++, as listas de orientação são as orientações dos endpoints superiores da apresentação retangular, lidas da esquerda para a direita. A palavra Morse e essa lista não contêm, por si só, nomes de punctures na esfera nem a identificação dos arcos de parametrização de Khovanov.

## 3. Saídas Khovanov publicadas

Na página de \(T_{4_1}\), a opção \(-c0\) lista:
- uma componente \(r(4)\), em \(\delta=5/2\) na convenção absoluta exibida pelo atlas;
- duas componentes especiais \(s_4(\infty)\), em \(\delta_-=3\) e \(\delta_-=4\).

Na página de \(T_b\), a opção \(-c0\) lista:
- 24 componentes \(s_4(\infty)\) no bloco inicial;
- uma componente \(r(15/4)\);
- duas componentes \(s_4(4)\).

Isso concorda com a estrutura de slopes registrada nas tabelas de KWZ24. O atlas fornece, assim, uma confirmação computacional e uma fonte dos dados brutos, mas não fornece na camada textual uma identificação marcada entre os quatro endpoints e o puncture especial.

## 4. Variações -c0, -c2, -c3, -c5, -c7 e -c11

As páginas publicam diversas opções de diagramas/metadata para as saídas Khovanov e Bar–Natan. Para \(T_{4_1}\), aparecem \(-c0,-c2,-c3,-c5,-c7,-c11\); para \(T_b\), também aparecem várias opções, com diferenças nos sinais/apresentações das curvas e em versões do kht++ usadas na geração.

Não devemos interpretar esses índices \(c_i\) como punctures, escolhas de rotação ou posições dos endpoints: são opções de representação/cálculo da saída do programa. A documentação textual da página não autoriza uma interpretação geométrica adicional.

## 5. Resultado sobre a reconstrução da rotação

A recuperação do atlas fecha uma lacuna de proveniência: agora temos os dados de entrada exatos e as saídas públicas de \(T_{4_1}\) e \(T_b\), em vez de depender apenas da transcrição das tabelas do artigo.

Mas a lacuna geométrica central permanece:
- a palavra Morse codifica uma apresentação retangular do tangle;
- a lista superior codifica orientações, não nomes dos punctures;
- o SVG do diagrama está linkado, mas não pôde ser baixado nesta sessão;
- não foi localizada uma marcação dos dois arcos de Khovanov nem do endpoint especial na página de dados.

Portanto, não há base para determinar a matriz da rotação apenas a partir desses dados. A matriz \(J\) continua condicional.

## 6. Próximo passo técnico

O caminho mais promissor é obter os SVGs ou a fonte original que os gera e comparar:
1. o diagrama planar do \(T_{4_1}\);
2. o diagrama planar de \(T_b\);
3. a identificação dos lados superior/inferior do retângulo com a esfera de quatro punctures;
4. a marcação especial usada na parametrização Khovanov.

Se os SVGs continuarem inacessíveis, a alternativa é reconstruir os diagramas diretamente das palavras Morse e cruzamentos, mas será necessário adicionar explicitamente a marcação dos arcos e do puncture; a palavra Morse sem essa informação é insuficiente.

## 7. Classificação

- **Confirmado por fonte primária do atlas:** palavras Morse e orientações superiores de \(T_{4_1}\) e \(T_b\).
- **Confirmado por consistência:** reconstruções de cortes e conectividade das Etapas 72–73.
- **Confirmado por saída computacional publicada:** slopes especiais \(\infty,4\) em \(T_b\), racional \(15/4\), e estrutura de \(T_{4_1}\).
- **Não autorizado pelos dados:** interpretação dos índices \(c_i\) como punctures ou como rotações.
- **Não determinado:** identificação geométrica marcada da rotação e sua matriz de slopes.

Nenhuma alegação de novidade.
