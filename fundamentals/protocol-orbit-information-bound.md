# AH.7.502 — limite informacional condicional das multiplicidades por órbitas

## Pergunta
Dada a simetria de reversão já verificada, quantas multiplicidades independentes permanecem na representação AH.501?

## Modelo
Fixam-se previamente:
1. o suporte de coordenadas de cada histograma;
2. a assinatura e sua órbita de classes sob reversão;
3. a ação de transposição ((x,y)\leftrightarrow(y,x)).

Nas classes auto-reversas, duas coordenadas permutadas representam a mesma multiplicidade; na diagonal, a coordenada é fixa. Nos representantes de pares não fixos, todas as coordenadas do histograma representante são livres no modelo.

## Resultado estrutural esperado
O número de escalares de multiplicidade independentes é o número de órbitas de coordenadas nas quatro classes fixas mais o suporte integral dos dois representantes de pares. AH.501 armazena 183 desses escalares, contra 348 entradas na representação integral.

## Limite condicional
Se houver (N) multiplicidades que podem variar independentemente, cada uma escolhida de um alfabeto com (q) valores, qualquer codificação binária injetiva de largura fixa necessita pelo menos
[
\left\lceil N\log_2 q\right\rceil
]
bits. O limite não se aplica sem a hipótese de independência nem contabiliza, por si só, metadados de suporte e de classe.

## Verificação
O verificador importa AH.501, conta as coordenadas-orbita e confirma que o total coincide com 183. Os testes não afirmam independência empírica das multiplicidades; verificam apenas a contagem estrutural e explicitam as hipóteses do limite.

## Limites
Não é um limite inferior para qualquer representação do arquivo específico, nem prova de compressão ótima universal. Não é invariante topológico de nós/links.
