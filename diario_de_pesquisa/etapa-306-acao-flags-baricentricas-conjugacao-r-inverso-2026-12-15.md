# Etapa 306 — Ação no complexo de flags baricêntricas — 15/12/2026

## Objetivo
Investigar se os elementos de ordem quatro r e r^{-1}, indistinguíveis pelos perfis celulares da Etapa 305, podem ser separados pela ação na subdivisão baricêntrica da cúspide strand.

## Construção
Um flag é uma cadeia estrita de células:
\[
v\subset e\subset T,
\]
onde v é vértice, e é aresta incidente e T é triângulo incidente. Cada triângulo original fornece 3 escolhas de aresta e 2 escolhas de extremidade, portanto 6 flags.

Para a triangulação com 12 vértices, 36 arestas e 24 triângulos, a subdivisão baricêntrica tem:
- 72 vértices (baricentros das células originais);
- 216 arestas (72 incidências vértice–aresta, 72 vértice–face, 72 aresta–face);
- 144 triângulos, um por flag.

A característica de Euler permanece:
\[
72-216+144=0.
\]

## Resultado computacional
A ação foi construída em todos os 144 flags a partir das permutações induzidas nas células originais.

Para r (índice canônico 6) e r^{-1} (índice 7), ambos de ordem quatro:
\[
\operatorname{cycle}(r)=\operatorname{cycle}(r^{-1})=4^{36}.
\]
Cada ação é livre nos 144 flags: 36 ciclos de comprimento quatro.

Mais forte que a igualdade de tipos de ciclo, verificou-se diretamente a conjugação:
\[
srs=r^{-1}
\]
em cada um dos 144 flags, onde s é a reflexão de índice 2. Os mapas de flags satisfazem também r r^{-1}=r^{-1}r=1.

## Conclusão matemática
Não existe invariante de conjugação da ação não marcada de D8 que distinga r de r^{-1}: eles são conjugados dentro do próprio grupo. A subdivisão baricêntrica confirma isso explicitamente, em vez de apenas repetir a igualdade de perfis.

Para distinguir os dois representantes como mapas com marcação fixa, seria necessário introduzir dados adicionais que não sejam preservados pelo conjugador s — por exemplo, um flag distinguido ou uma marcação periférica/baseada cuidadosamente definida. Tal marcação deve ser justificada topologicamente; não pode ser escolhida arbitrariamente e depois interpretada como meridiano nomeado.

## Auditoria e CI
A primeira implementação usou incorretamente 72 flags; a contagem correta é 144, pois cada face tem seis flags. A segunda execução corrigiu ambas as asserções de contagem. CI [49475800452](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49475800452) success; o log confirma:
- V=72, E=216, F=144;
- 36 ciclos de comprimento 4 para r e r^{-1};
- srs=r^{-1} em todos os 144 flags;
- verificação integral da Etapa 306 PASS.

Verificador: `scripts/borromean_semisimplicial_barycentric_flags.py`.

## Limites
O resultado é combinatório para os oito automorfismos simpliciais do complexo especificado. Não prova realização por isometrias hiperbólicas, isotopia ambiente marcada, nem identificação da cúspide strand com qualquer m_i de Meilhan.

## Próxima etapa
Etapa 307: introduzir marcações periféricas/baseadas com definição geométrica explícita e estudar o estabilizador dessas marcações em D8. A primeira pergunta será se o estabilizador reduz a conjugação que troca r e r^{-1}; só então faz sentido comparar os elementos como automorfismos marcados.
