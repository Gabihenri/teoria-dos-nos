# AH.7.583-C15 — quociente toroidal dos estratos unidimensionais

**Data:** 01/01/2027

## Objetivo

Identificar segmentos do cubo fundamental que representam o mesmo estrato no toro \(\mathbb R^4/\mathbb Z^4\) e testar a invariância pela aplicação afim \(f(x)=Hx+a/2\).

## Codificação

Para um segmento levantado \([p,q]\), registra-se o par de extremos reduzidos módulo \(\mathbb Z^4\) e o vetor de deslocamento \(q-p\). A chave é tomada a menos de reversão da orientação. Assim, translações inteiras simultâneas dos extremos não alteram o descritor; o vetor de deslocamento preserva a informação do segmento levantado e evita identificar arcos distintos apenas porque possuem os mesmos extremos no toro.

A aplicação afim é aplicada aos extremos levantados. A parte linear transforma o vetor de deslocamento em \(H(q-p)\), e os extremos são reduzidos módulo \(\mathbb Z^4\). O verificador compara o conjunto de descritores antes e depois da aplicação.

## Limite metodológico

Esta codificação é um teste de invariância dos segmentos retos levantados e de suas classes por translação. Não constitui ainda a construção de um CW-complexo regular: não foram calculadas todas as relações de incidência entre estratos de dimensões distintas, nem demonstradas propriedades de interseção dos fechos no quociente. A igualdade dos descritores é uma verificação computacional no modelo enumerado, não uma prova de que o poset completo de faces foi construído.

## Próxima etapa

AH.584: auditar a completude da enumeração de segmentos e estudar os pontos de junção e incidências vértice-aresta no toro, incluindo casos de arestas cujos extremos coincidem após quociente.
