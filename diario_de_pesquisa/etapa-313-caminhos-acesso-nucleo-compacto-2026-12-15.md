# Etapa 313 — Caminhos de acesso no núcleo compacto — 15/12/2026

## Objetivo
Investigar se o complexo do núcleo compacto contém dados suficientes para construir um caminho do interior até a cúspide da knot-strand, e separar esse caminho de uma identificação marcada com o ponto-base do diagrama de Meilhan.

## Construção
O núcleo é formado por oito tetraedros truncados, colados por 16 pares de faces hexagonais. Construímos o grafo dual:
- vértices: os oito tetraedros truncados;
- arestas: pares de faces hexagonais coladas.

O grafo dual é conexo. Escolhemos como ponto-base abstrato o baricentro do tetraedro truncado 0. A cúspide da knot-strand contém o triângulo de truncamento ((3,1)), pertencente à componente de 24 triângulos.

O caminho dual mínimo encontrado é
\[
0\longrightarrow 3,
\]
atravessando a colagem da face hexagonal
\[
(0,012)\longleftrightarrow(3,013).
\]
Um segmento no interior do tetraedro 0, seguido pelo arco dual através dessa face e por um segmento no tetraedro 3 até o triângulo de truncamento ((3,1)), fornece um caminho celular de acesso à fronteira da cúspide. Um colar da fronteira completa a extensão até o toro periférico.

Os dois outros componentes de fronteira, de quatro triângulos cada, também são acessíveis a partir do baricentro escolhido. O certificado não os associa a rótulos (m_i).

## Resultado
O grafo dual tem 8 vértices, 16 arestas e é conexo. A decomposição de fronteira mantém os tamanhos (4,4,24). Assim, a triangulação fornece caminhos de acesso não marcados entre um ponto interior escolhido e cada componente de cúspide.

## Limite essencial
O baricentro do tetraedro 0 foi escolhido combinatoriamente. Não há no complexo uma marcação que o identifique com o ponto-base externo do diagrama de Meilhan. Portanto, o caminho (0\to3) não é o whisker geométrico exigido para comparar diretamente as palavras semissimpliciais com (m_1,m_2,m_3).

A construção resolve a existência de caminhos de acesso no núcleo, mas não resolve a marcação do enlace. Não se afirma equivalência marcada, nem se atribui uma cúspide a um meridiano nomeado.

## Próxima etapa
Etapa 314: formalizar o caminho celular em termos do grupoide fundamental do núcleo, comparando diferentes caminhos dualmente escolhidos entre o mesmo ponto interior e a cúspide. Calcular a diferença como laço no núcleo e registrar a conjugação resultante. A identificação com o ponto-base de Meilhan continuará separada.
