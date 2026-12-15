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

## Resultado e homologação
A execução GitHub Actions `49601872914` terminou com **success**. O artefato `borromean-stage506-three-meridian-cup-products` (ID `16909571659`) foi baixado e conferido.

Resultados:
- três cociclos integrais, cada um com 800 coeficientes de aresta;
- matriz de períodos exatamente (I_3), isto é, (langle u_i,[m_j]angle=\delta_{ij});
- as três cochains são cociclos nas 1.248 faces;
- os nove produtos ordenados de Alexander–Whitney são cociclos nos 576 tetraedros;
- os nove sistemas (delta P_{ij}=u_i\smile u_j) foram resolvidos exatamente;
- todas as nove primitivas escolhidas são integrais, com denominador comum 1.

Os produtos de cochains não são todos identicamente nulos: seus suportes têm, respectivamente, 18, 30, 40, 31, 77, 71, 11, 27 e 88 coeficientes não nulos. O resultado correto é que cada um é um cobordo integral explícito. Isso é mais informativo que afirmar apenas que a classe cup se anula.

O certificado-resumo versionado está em `certificados/borromean_stage506_three_meridian_aw_products.json`. O artefato completo conserva os 800 coeficientes de cada cociclo e de cada primitiva. SHA-256 do ZIP: `1f81b9ac3c329ed6d6164f030e75f60d6c9701003d888c7c92cfaee82fdb0766`; SHA-256 do JSON: `f2ce0217afb13095e516cdeb1fb7ac8307bb77686c836c9459fbb4ecf9d58999`.

## Relação com a marcação da cúspide strand
A Etapa 431 registra que a componente de fronteira 2 tem 72 vértices, 216 arestas e 144 faces — exatamente a componente subdividida que a Etapa 268 identifica como a cúspide strand. A Etapa 433 associa essa componente à reta meridiana de (m_1), com sinal (-1) na base de homologia escolhida. Assim, a ressalva da Etapa 505 pode ser refinada: a classe da cúspide strand corresponde à direção de (m_1), com sinal ainda dependente da marcação periférica orientada. Não se afirma que o mapa baseado e orientado esteja completamente construído.
