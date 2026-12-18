# AH.7.467 — extensão relativa à fronteira: hipóteses e certificado

## Resultado bibliográfico
O princípio de Heffter–Edmonds–Ringel identifica sistemas de rotação com embeddings celulares de grafos em superfícies orientadas, a menos de equivalência topológica apropriada. Gross e Tucker descrevem que as rotações determinam os passeios de fronteira das faces por composição com a involução que inverte os darts; também formulam a equivalência de embeddings pela igualdade dos sistemas de rotação. Ver Gross & Tucker (2021), seção 2, DOI 10.54550/ECA2021V1S1S1; Mohar & Thomassen (2001), *Graphs on Surfaces*, seção 3.2, em particular o teorema 3.2.4.

## Proposição relativa ao disco (formulação de trabalho)
Sejam (G_1,G_2) grafos finitos, conexos, orientados e celularmente embutidos em (S^2). Suponha que cada um contém um ciclo simples marcado (C_i), cuja caminhada facial é a face externa distinguida. Suponha ainda que:
1. os sistemas de rotação são isomorfos por uma bijeção de darts que preserva α e σ;
2. o isomorfismo preserva, na ordem cíclica orientada, todos os vértices e arestas do ciclo de fronteira marcado;
3. a face externa é preservada.

Então a equivalência de embeddings pode ser escolhida para preservar o ciclo de fronteira marcado. Ao restringir ao lado de (C_i) oposto à face externa, obtemos um homeomorfismo entre os discos-patches que leva (G_1) a (G_2) e preserva a fronteira ponto a ponto, após fixar parametrizações correspondentes das arestas de fronteira.

Como todo homeomorfismo do disco que fixa a fronteira ponto a ponto é isotópico à identidade relativamente à fronteira (Alexander trick), a equivalência resultante é uma isotopia ambiente relativa à fronteira.

## Por que as hipóteses são importantes
- **Celularidade:** a codificação por rotações determina uma embedding celular; não autoriza ignorar regiões complementares não-disco.
- **Ciclo simples:** o ciclo marcado deve ser uma curva de Jordan; não basta uma lista de darts que apenas se fecha como caminhada.
- **Face externa:** identifica o lado do ciclo que será descartado ao restringir de (S^2) ao disco.
- **Fronteira integralmente marcada:** marcar somente os portos, sem subdividir e identificar os intervalos de fronteira entre eles, não fixa automaticamente toda a parametrização da fronteira.
- **Orientação:** a isomorfia deve preservar as rotações; uma reflexão global não é aceita como isomorfismo orientado.

## Certificado AH.7.467
O verificador recebe um mapa combinatório com:
- darts (D);
- involução sem pontos fixos α;
- permutação de rotação σ;
- ciclo de fronteira orientado, listado como darts;
- rótulos únicos para todos os vértices do ciclo;
- um dart da face externa.

Ele verifica conectividade, que o ciclo marcado é simples, que constitui exatamente uma caminhada facial externa, e que (V-E+F=2). Para duas instâncias, busca um isomorfismo que preserve α, σ e cada rótulo de fronteira.

## Limites
O resultado é condicional à correção dos mapas combinatórios fornecidos. O verificador não lê diagramas raster, não prova que uma transcrição G2 é correta e não resolve a objeção de isotopia relativa já levantada na auditoria G2. A proposição é uma aplicação do princípio clássico ao caso de um ciclo de fronteira marcado; não é reivindicada como novo teorema.

As fixtures são sintéticas. A prova de que a construção geométrica do patch satisfaz as hipóteses acima continua sendo uma obrigação separada.
