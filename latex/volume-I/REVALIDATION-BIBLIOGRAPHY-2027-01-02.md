# Revalidação bibliográfica e tipográfica do Volume I — 02/01/2027

Solicita-se nova execução do workflow LaTeX existente sobre o HEAD após a correção bibliográfica `Queffelec2025` (commit `5d2092170289e28ec5a9b2aa04b6d59a84d433c8`) e a atualização de continuidade do índice (commit `3878dfb70748b0c722b476a76b7ed977beaa3c3d`). Não alterar o workflow neste passo.

## Estado anterior

- Run LaTeX `53260887381`, commit `17949739912db0813f37d2b4d07beef90be43481`.
- O mestre compilou com sucesso.
- Smoke test matemático passou.
- Tabela do Capítulo 5 passou nos testes isolado e contextual.
- Na última consulta, a instalação das ferramentas SVG estava em andamento; ainda não havia artefato final nem conclusão do job.
- Esse run precede a correção do prenome em `Queffelec2025`.

## Verificações necessárias na nova prova

1. Confirmar o commit exato do checkout e a conclusão de todas as etapas.
2. Conferir `.aux`, `.bbl`, `.blg` e `.log`; garantir que Hoel Queffelec aparece no `.bbl` e que não há citações ou referências cruzadas indefinidas.
3. Medir os overfulls dos capítulos 30–34 depois das quebras de caminhos; comparar com os valores anteriores registrados no diário.
4. Reavaliar o aviso de 1,30823 pt do capítulo 41 e confirmar a tabela `tabularx` do capítulo 40.
5. Inspecionar visualmente capítulos 38–43 no PDF novo, com ampliação das tabelas e fórmulas; não reutilizar a aprovação visual do PDF anterior como se fosse do HEAD.
6. Confirmar validação de fontes e número de páginas; registrar que `Tagged: no` não é certificação PDF/UA.
7. Disponibilizar o artefato e o log para auditoria.

A correção bibliográfica não amplia a conclusão científica de nenhuma etapa. C15 e `Wh(C15)` da colagem original permanecem em aberto; AH.854 não está homologada; AH.886 permanece homologada somente no escopo estrito documentado. O livro não foi submetido.
