# Etapa editorial 023 — padrão visual e auditoria dedicada do Volume I

**Data:** 02/01/2027  
**Frente:** exclusivamente Teoria dos Nós — Livro Volume I.  
**Prioridade:** visual editorial e controle de entrada de figuras.

## Decisão incorporada

O Volume I adotará padrão de livro científico com diagramas vetoriais TikZ ricos, curvas suaves, sobreposições inequívocas, halos brancos nos ramos inferiores, cores sóbrias, setas de orientação quando semanticamente pertinentes, rótulos legíveis, caixas discretas para conceitos e resultados, tabelas bem compostas e esquemas conceituais. Renderizações 3D só serão usadas quando sustentadas por uma realização espacial matematicamente definida. Legendas e textos alternativos são bilíngues PT/EN.

## Aplicação inicial ao Capítulo 4

- O cruzamento genérico foi redesenhado com curvas Bézier, azul/teal, halo branco, seta de orientação, rótulos e sombra sutil.
- Foi adicionado um mapa sequencial do capítulo.
- A definição de diagrama regular ganhou caixa conceitual.
- Os três lemas e a proposição central receberam molduras tipográficas discretas.
- A tabela comparativa recebeu maior altura de linha e sombreamento alternado.
- O preâmbulo contém os estilos reutilizáveis e as bibliotecas TikZ; o PDF continua sendo exportação vetorial.

## Auditoria visual obrigatória

Foi criado o relatório diario_de_pesquisa/auditoria-visual-volume-I-capitulo-04-2027-01-02.md. O inventário atual contém oito itens efetivamente incluídos por main.tex:
1. diagrama de cruzamento;
2. mapa do capítulo;
3. tabela comparativa;
4. caixa conceitual de diagrama regular;
5–7. três caixas de lema;
8. caixa de proposição.

Cada item tem ID, capítulo, arquivo-fonte/código, exportação, legenda/referência, alt text PT/EN e classificação. Os critérios abrangem correção matemática, sobreposição, vetor/resolução, cor/contraste, legenda/alt text, numeração/referências, consistência e inspeção visual do PDF e do site.

**Estado inicial de todos os oito itens: CORRIGIR.** Isso significa que o novo desenho ainda não foi aprovado: a compilação e a inspeção visual são gates obrigatórios. O workflow LaTeX foi ajustado para empacotar o inventário e o relatório junto com os PDFs.

## Pendências e regras de liberação

- Compilar a fonte atual e abrir o PDF principal; inspecionar separadamente cada um dos oito itens.
- Se houver falha matemática, substituir o desenho; se houver falha de layout/contraste, corrigir e recompilar.
- Atualizar a classificação item a item apenas após inspeção do PDF.
- Publicar a documentação e abrir a página pública diretamente para conferir o conteúdo servido. O sucesso do workflow Pages, isoladamente, não conta como verificação.
- PDF/UA permanece pendente: alt text registrado e emitido no log não cria tags semânticas.
- Os SVGs antigos dos movimentos I–III continuam fora do documento mestre e não estão aprovados.

## Estado científico preservado

Esta etapa é editorial. Não altera os resultados matemáticos. AH.854 permanece não homologada. A identificação da colagem original C15 e a classe em Wh(C15) continuam em aberto. A homologação anterior AH.7.885 não deve ser usada para extrapolar a equivalência planar dos três fios.

**Conclusão:** padrão visual especificado e aplicado como piloto; auditoria dedicada criada; os oito itens permanecem em CORRIGIR até a conferência da nova prova e da publicação direta.
