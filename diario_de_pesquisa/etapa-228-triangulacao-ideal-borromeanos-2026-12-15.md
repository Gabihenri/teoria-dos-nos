# Etapa 228 — Triangulação ideal explícita do exterior Borromeano — 15/12/2026

## 1. Objetivo

A Etapa 227 concluiu que os diferenciais de Fox, sem diagonal celular, não determinam operações multiplicativas em cochains. O objetivo agora é fornecer um modelo combinatório explícito do exterior dos Borromeanos sobre o qual possamos construir uma diagonal.

## 2. Fonte bibliográfica e triangulação

Ibarra, Mathews e Purcell, em *On Geometric Triangulations of Double Twist Knots*, seção 2.1, descrevem uma triangulação ideal do complemento dos Borromeanos com oito tetraedros. Ela é obtida subdividindo cada um dos dois octaedros ideais em quatro tetraedros. A Tabela 2.2 fornece os 32 dados de emparelhamento de faces na convenção de Regina.

A referência está disponível como arXiv:2504.09901 e foi publicada como manuscrito aceito no *Canadian Journal of Mathematics* em 14/12/2026. A tabela foi transcrita para o script desta etapa; a imagem da página 4 do manuscrito foi conferida visualmente para evitar erros de transcrição.

A decomposição em dois octaedros também é descrita por Hui e Purcell, Lema 2.3. A literatura de geometria computacional registra ainda que as arestas da triangulação ideal podem ter valências 4, 6 e 8.

## 3. Auditoria combinatória independente

O script scripts/borromean_ideal_triangulation_audit.py transcreve a Tabela 2.2 e implementa verificações exatas com inteiros e conjuntos finitos.

O script confirma:

1. Há oito tetraedros e 32 faces locais.
2. As 32 faces locais formam 16 pares de identificação.
3. Cada identificação tem a identificação recíproca, com aplicação de vértices inversa.
4. As 32 permutações completas de colagem são ímpares, compatíveis com a orientação coerente dos tetraedros.
5. As identificações dos vértices ideais produzem exatamente três classes, correspondentes às três cúspides.
6. As 48 ocorrências locais de arestas produzem oito classes globais.
7. As valências dessas oito classes são
   \[
   4,4,6,6,6,6,8,8.
   \]
8. A característica de Euler da estrutura celular ideal, com os vértices ideais removidos, é
   \[
   \chi=0-8+16-8=0.
   \]

A contagem de valências coincide com a descrição publicada de valências 4, 6 e 8. Essa coincidência é uma verificação cruzada, não substitui a auditoria das colagens, que o script realiza diretamente.

## 4. O que foi efetivamente construído

Temos agora:
- uma triangulação ideal de oito tetraedros com todos os emparelhamentos de faces explícitos;
- uma auditoria computacional exata das colagens;
- identificação das três cúspides;
- classes de arestas e valências;
- compatibilidade de orientação e característica de Euler esperada para o interior.

Isso fornece o ponto de partida combinatório para construir o núcleo compacto do exterior: truncar os vértices ideais, triangular as faces de truncamento e aplicar uma subdivisão baricêntrica ou outra subdivisão ordenada que produza um complexo simplicial genuíno.

## 5. Limite essencial: ainda não há produto cup

A triangulação ideal não é, por si só, a triangulação simplicial finita do núcleo compacto. Além disso, colagens de faces podem produzir identificações não regulares no quociente. Por isso, não aplicamos Alexander–Whitney diretamente aos oito tetraedros como se o quociente já fosse um complexo simplicial abstrato.

O passo seguinte deverá:
1. truncar as três cúspides e obter uma decomposição celular compacta;
2. subdividir essa decomposição para eliminar identificações não regulares;
3. ordenar os vértices de cada simplex de modo compatível;
4. construir o complexo de cochains e a diagonal de Alexander–Whitney;
5. transportar as classes meridianas e calcular os produtos cup;
6. só então escolher cochains homotópicas e calcular o produto triplo.

**Não calculamos nesta etapa** a diagonal, o produto cup em nível de cochains, as cochains primitivas ou o produto de Massey. A triangulação e sua auditoria são o resultado desta etapa, não uma derivação prematura do invariante.

## 6. Referências

- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, arXiv:2504.09901 (2025), seção 2.1, Tabela 2.2. Publicado como manuscrito aceito no *Canadian Journal of Mathematics*, online em 14/12/2026.
- C. O. Y. Hui e J. S. Purcell, “On the Geometry of Rod Packings in the 3-Torus”, *Bulletin of the London Mathematical Society* (2024), Lema 2.3, para a decomposição do complemento Borromeano em dois octaedros ideais.
- Regina, documentação de análise de triangulações e convenção de emparelhamento de faces, para a interpretação das permutações de vértices.

Bibliografia consultada para este passo; não há alegação de originalidade da triangulação.

## 7. Próxima etapa

Etapa 229 — construir explicitamente o núcleo compacto a partir dos oito tetraedros ideais: truncar as três classes de vértices, produzir as faces de fronteira toroidais, triangular as células truncadas e verificar os grupos de homologia e as três componentes de fronteira. A meta é obter um complexo simplicial ordenado ao qual Alexander–Whitney possa ser aplicado sem ambiguidades.
