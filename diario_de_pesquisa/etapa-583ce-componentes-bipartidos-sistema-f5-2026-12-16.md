# Etapa 583-CE — decomposição em componentes do grafo bipartido sobre F5

**Data:** 16/12/2026  
**Estado:** perfil estrutural calculado e reproduzível; nenhuma eliminação ou cálculo de posto foi realizado.

## 1. Construção

A partir do artefato 583-CC validado na Etapa 583-CD, construiu-se o grafo bipartido:
- vértices de linha para as equações escalares;
- vértices de coluna para as incógnitas globais compartilhadas;
- aresta entre uma linha e cada coluna cujo coeficiente é não nulo.

A decomposição foi calculada por union-find, com identificador canônico de cada componente igual ao menor `row_id`. X e Y permanecem acoplados porque compartilham o mesmo conjunto de vértices-coluna.

## 2. Resultado estrutural

- 1.629.156 linhas totais; 602.382 linhas com vetor de coeficientes nulo e RHS zero.
- 1.026.774 linhas não nulas distribuídas em 40.709 componentes.
- 787.326 colunas incidentes em pelo menos uma equação.
- 4.350 colunas isoladas, todas de deslocamento (4,4).
- 2.984.225 arestas no grafo, correspondentes aos coeficientes não nulos.
- Apenas **uma** componente contém as 1.051 linhas com RHS não nulo.

A componente não homogênea possui 59.950 linhas, 49.281 colunas e 240.468 coeficientes não nulos. As outras 40.708 componentes são homogêneas. As quatro maiores componentes estão registradas no certificado; a segunda maior tem 60.873 linhas, 41.870 colunas e 240.668 arestas, mas RHS inteiramente nulo.

## 3. Consequência para a estratégia

Após permutação simultânea de linhas e colunas, o sistema se separa em subsistemas independentes. A consistência global depende exclusivamente da componente não homogênea: as componentes homogêneas sempre admitem a solução nula. Isso não significa que a componente não homogênea seja consistente; sua compatibilidade ainda exige redução exata.

A prioridade da próxima etapa é testar a consistência da componente de 59.950 × 49.281. A redução deverá preservar os coeficientes em F5, medir fill-in e emitir certificado verificável. As componentes homogêneas poderão ser processadas separadamente para determinar seus postos e contribuições à nulidade total.

## 4. Reprodutibilidade

- Script: `scripts/borromean_stage583ce_componentes_bipartidos_f5.py`.
- Certificado: `certificados/borromean_stage583ce_componentes_bipartidos_f5.json`.
- Fonte: artefato homologado da Etapa 583-CC, run `49709895701`.

## 5. Limites

A decomposição em componentes não calcula posto, consistência, nulidade nem solução. A afirmação de que há uma única componente não homogênea é estrutural: ela identifica onde se deve procurar eventual contradição, mas não decide se existe solução global.
