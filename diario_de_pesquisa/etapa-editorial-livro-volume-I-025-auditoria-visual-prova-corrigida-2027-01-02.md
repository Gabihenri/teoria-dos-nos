# Etapa editorial 025 — auditoria visual da prova corrigida do Capítulo 4

**Data:** 02/01/2027  
**Escopo:** exclusivamente Teoria dos Nós — Livro Volume I.

## Prova e resultado

A CI 53227944809 (commit ba86dfa) terminou com sucesso em todas as etapas e gerou o artefato volume-I-latex-proof. A prova contém 16 páginas. O PDF foi renderizado e as páginas 7 a 13 foram abertas individualmente, cobrindo os oito itens visuais do Capítulo 4.

A inspeção confirmou:
- Figura 4.1 (mapa): caixas, setas e fluxo legíveis.
- Figura 4.2 (cruzamento): ramo superior contínuo, halo branco no ramo inferior, orientação e rótulos distinguíveis.
- Tabela 4.1: largura, colunas, sombreamento e legenda legíveis.
- Caixa conceitual: moldura e corpo legíveis.
- Lema 4.1: a correção com needspace funcionou; o enunciado não ficou mais dividido entre páginas.
- Lemas 4.3 e 4.5: caixas e provas legíveis.
- Proposição 4.7: caixa, enunciado e prova legíveis.

Todas as fontes listadas em pdffonts estão incorporadas. pdfinfo confirma 16 páginas, formato 6.5 × 9.5 in e Tagged: no.

## Defeito textual e correção

A leitura do texto extraído do PDF identificou uma referência antiga “original working Figure 4.1” no parágrafo do Movimento II, apesar de a figura atual de cruzamento ser a Figura 4.2. Corrigi a fonte no commit 586d867, substituindo a referência pelo label fig:generic-crossing e esclarecendo que o SVG anterior não integra a prova atual.

A recompilação da fonte corrigida foi concluída com sucesso na CI 53228262574. O PDF de 16 páginas foi extraído; a página 9 foi reaberta e a referência agora aparece corretamente como Figura 4.2. Os oito objetos visuais estão aprovados quanto à composição nas provas 53227944809 e 53228262574.

## Estado editorial

- Padrão visual da amostra: validado provisoriamente para composição, contraste, vetorização e hierarquia.
- Capítulo 4: ainda não liberado integralmente; aguarda nova prova da correção textual e verificação pública.
- PDF/UA: pendente (Tagged: no).
- Tradução integral e revisão linguística: não homologadas por esta auditoria.
- Capítulo 5: bloqueado até fechamento da auditoria do Capítulo 4.
- Pesquisa AH: sem alteração de estado ou homologação por esta etapa.
- Ressalvas preservadas: AH.854 não homologada; identificação original da colagem C15 e classe em Wh(C15) permanecem em aberto.

## Publicação

O workflow Pages 53228262633 do commit 586d867 concluiu com sucesso, mas a URL pública não pôde ser aberta diretamente pelo navegador nesta sessão. Não declarar verificação pública até que o conteúdo servido seja aberto e conferido.


## Fechamento da prova corrigida

A CI 53228262574 foi aprovada em todas as etapas. O artefato final 18435704602 contém PDF de 16 páginas, com fontes incorporadas. A extração textual confirmou que a referência antiga à Figura 4.1 foi eliminada e substituída pela referência à Figura 4.2; a página 9 foi inspecionada visualmente. A auditoria visual do Capítulo 4 fecha com 8/8 objetos aprovados na composição. Permanecem pendentes a verificação direta da página pública, PDF/UA, tradução integral e revisão matemática/editorial independente. O Capítulo 5 continua bloqueado até que os gates editoriais remanescentes sejam tratados.
