# Etapa 506 — três cociclos meridianos e nove produtos cup de Alexander–Whitney — 15/12/2026

## Objetivo
Construir, no modelo semissimplicial global, representantes integrais para as três classes meridianas e calcular todos os nove produtos cup ordenados. Esta etapa supera o escopo de uma única classe da Etapa 505, sem ainda construir o produto triplo de Massey.

## Construção dos cociclos
As Etapas 431 e 433 certificaram:
- \(H_1(M;\mathbb Z)\cong\mathbb Z^3\) com coordenadas integrais exatas;
- a matriz cujas colunas são \(m_1,m_2,m_3\) é unimodular.

Seja \(M_\mu\) essa matriz. As três classes meridianas duais são as linhas de \(M_\mu^{-1}\). Representamos cada funcional no gauge da árvore geradora do 1-esqueleto: valor zero nas 127 arestas da árvore e valores determinados pela aplicação de coordenadas \(C\) nas 673 cordas. Como \(C\) anula todas as 1.248 relações de faces, cada funcional define um cociclo integral global.

A matriz de períodos resultante deve ser a identidade:
\[
\langle u_i,[m_j]\rangle=\delta_{ij}.
\]

## Produtos cup
Para cada par ordenado \(i,j\in\{1,2,3\}\), usamos a diagonal de Alexander–Whitney:
\[
(u_i\smile u_j)([v_0,v_1,v_2])
=u_i([v_0,v_1])u_j([v_1,v_2]).
\]
Cada produto é verificado como cociclo em todos os 576 tetraedros. Depois resolvemos exatamente o sistema integral de cobordo, primeiro sobre \(\mathbb Q\), registrando separadamente se a solução escolhida é integral.

## Escopo
O resultado esperado é a exatidão dos nove produtos, compatível com os números de ligação par a par nulos dos Borromeanos. Não inferimos o produto triplo a partir disso. A escolha de gauge e de parâmetros livres fixa representantes específicos, mas não torna as primitivas canônicas.

## Arquivos
- Script: \`scripts/borromean_stage506_three_meridian_aw_products.py\`
- Certificado: \`certificados/borromean_stage506_three_meridian_aw_products.json\`
- Workflow: \`.github/workflows/borromean-stage506.yml\`

Status inicial: aguardando CI.
