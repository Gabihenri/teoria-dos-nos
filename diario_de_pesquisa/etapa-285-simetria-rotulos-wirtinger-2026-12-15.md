# Etapa 285 — Auditoria da simetria dos rótulos de Wirtinger — 15/12/2026

## Pergunta

A cúspide geométrica *knot strand* pode ser identificada, sem dados adicionais, com um índice único entre os meridianos (m_1,m_2,m_3) do diagrama de Meilhan?

## Fonte e convenções

No Exemplo 3.6 de J.-B. Meilhan, *Linking number and Milnor invariants*, o sistema de Wirtinger dos Borromeanos usa os meridianos (m_1,m_2,m_3), os arcos auxiliares (n_1,n_2,n_3), seis relações e as longitudes preferidas. O próprio texto informa que as outras duas longitudes são obtidas por permutação cíclica dos índices, devido à simetria do enlace.

Fonte primária: https://arxiv.org/abs/1812.03319 — Exemplo 3.6, p. 4 (PDF).

## Verificação algébrica

Foi implementada a substituição
[
m_1\mapsto m_2\mapsto m_3\mapsto m_1,
\qquad
n_1\mapsto n_2\mapsto n_3\mapsto n_1.
]

O verificador reconstrói as seis palavras-relatoras da apresentação de Wirtinger e verifica, em igualdade exata no grupo livre, que a substituição permuta ciclicamente os seis relatores. Verifica também que as três palavras das longitudes preferidas são permutadas ciclicamente e que a substituição tem ordem exatamente três.

Portanto, a ação é transitiva sobre ({m_1,m_2,m_3}).

## Conclusão

**Resultado estabelecido:** os dados não marcados do enlace dos Borromeanos, juntamente com a apresentação simétrica de Meilhan, não selecionam um índice privilegiado para a componente chamada *knot strand* em outra construção. A simetria cíclica leva qualquer rótulo (m_i) a qualquer outro.

Isso não significa que uma identificação marcada seja impossível. Significa que ela requer uma escolha explícita de simetria/isotopia e um mapa que transporte componentes, orientações, pontos-base e meridianos. O índice interno 2 da classe de cúspide e o fato de ela conter 24 triângulos não têm relação com o índice de Wirtinger.

## O que não foi afirmado

- Não foi construída uma isotopia ambiente marcada entre a Figura 2.1(A) de Ibarra–Mathews–Purcell e o diagrama de Meilhan.
- Não foi produzido um caminho edge-path do ponto-base semissimplicial a um dos laços meridianos de Meilhan.
- Não se atribuiu a cúspide strand a (m_1), (m_2) ou (m_3).
- A simetria da apresentação foi verificada algebricamente; isso não substitui a construção do mapa celular marcado.

## Reprodutibilidade

Script: `scripts/borromean_component_label_symmetry.py`.

Certificado: `certificados/borromean_component_label_symmetry.json`.

## Próxima etapa — Etapa 286

Escolher uma marcação explícita e construir uma equivalência diagramática concreta: registrar as três componentes orientadas, os cruzamentos e os arcos, definir a bijeção entre os diagramas e verificar que os pequenos laços meridianos positivos são transportados. A escolha de um rótulo só será aceita depois que esse mapa for certificado; não será inferida da simetria nem da numeração interna das cúspides.
