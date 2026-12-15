# Etapa 314 — Comparação de caminhos duais no grupoide fundamental — 15/12/2026

## Objetivo
Comparar dois caminhos celulares diferentes do baricentro do tetraedro truncado 0 até a mesma face de truncamento ((3,1)), levantando-os à subdivisão baricêntrica e calculando a palavra do laço de diferença na apresentação semissimplicial de \\(\pi_1\\).

## Caminhos duais
O caminho direto é
\\[
0\longrightarrow3,
\\]
atravessando a face hexagonal \\((0,012)\leftrightarrow(3,013)\\).

Bloqueando a aresta dual não orientada \\({0,3}\\), o algoritmo encontra o caminho alternativo
\\[
0\longrightarrow1\longrightarrow2\longrightarrow3.
\\]
Os dois terminam no mesmo triângulo de truncamento \\((3,1)\\), pertencente à cúspide de 24 triângulos.

## Levantamento baricêntrico
Cada travessia de face foi levantada usando as duas ocorrências locais da face colada: a ocorrência no tetraedro de origem e a ocorrência no tetraedro de destino. Seus baricentros são identificados no quociente, mas as arestas de incidência com os baricentros dos tetraedros permanecem distintas. Essa distinção foi necessária para corrigir um primeiro erro de implementação, detectado pelo CI.

Contagens:
- caminho direto: 3 arestas baricêntricas;
- caminho alternativo: 7 arestas baricêntricas.

## Palavras na apresentação de pi1
Após colapsar a árvore geradora usada na apresentação semissimplicial, as palavras são:

\\[
W_d=g_{181}^{-1}g_{141}g_{137}^{-1},
\\]
\\[
W_a=g_{185}^{-1}g_{581}g_{51}g_{52}^{-1}g_{142}g_{137}^{-1}.
\\]

A palavra do laço de diferença, caminho direto seguido do inverso do alternativo, é:

\\[
W_dW_a^{-1}
=g_{181}^{-1}g_{141}g_{142}^{-1}g_{52}g_{51}^{-1}g_{581}^{-1}g_{185}.
\\]

Ela tem comprimento 7 e está livremente reduzida.

## Interpretação rigorosa
A palavra calculada representa o laço de diferença, transportado à base da apresentação pela árvore geradora. Os rótulos (g_i) são geradores computacionais não marcados.

Uma palavra não vazia livremente reduzida não é automaticamente não trivial no grupo apresentado: as 1.248 relações oriundas das 2-células ainda precisam ser consideradas. Portanto, o cálculo não prova que os caminhos sejam não homotópicos. Também não identifica nenhum (g_i) com (m_1,m_2,m_3).

## Conclusões
Foi obtida uma comparação efetiva, no nível da apresentação, entre dois caminhos de acesso à mesma cúspide. O resultado transforma a diferença de caminhos em uma palavra concreta de sete letras, mas sua classe no grupo fundamental ainda precisa ser decidida pelas relações.

A identificação com o ponto-base geométrico de Meilhan e a equivalência marcada com Wirtinger permanecem em aberto.

## Próxima etapa
Etapa 315: testar se a palavra de diferença é trivial na apresentação completa. Fazer redução por reladores com transformações de Tietze/Dehn ou uma apresentação simplificada certificada; se a redução não for conclusiva, registrar o limite em vez de inferir não trivialidade a partir da forma livre reduzida.
