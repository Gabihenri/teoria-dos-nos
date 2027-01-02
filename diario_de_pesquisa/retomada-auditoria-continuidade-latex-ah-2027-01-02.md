# Retomada e auditoria de continuidade — Teoria dos Nós (02/01/2027)

## Estado do repositório

Auditoria realizada diretamente no branch `main`. HEAD consultado: `4a7fc680573f460da1f476bae169e032bef67083`. O histórico contém commits posteriores ao Avanço 086, mas não foi localizado registro explícito denominado **Avanço 087** no índice do diário nem no README. Os commits posteriores são intervenções técnicas de diagnóstico e correção; não serão renumerados retroativamente nem apresentados como uma etapa homologada.

## AH.854 — permanece não homologada

A CI `53242642956` falhou na asserção final. O log registra 214 raízes algébricas distintas, 692 verificações de células adjacentes, 12 contatos de extremidade em segmentos opostos, zero segmentos degenerados e 16 mudanças de estado de pares de segmentos entre células adjacentes. As contagens inicial/final por par diferem: início AB=1, AC=0, BC=1; fim AB=1, AC=1, BC=1. O teste interno de classificação de eventos terminou com PASS, mas a condição global de preservação falhou. Não homologar.

## AH.886 — divergência do ledger em investigação

A CI `53243261327`, executada no HEAD atual, falhou na asserção `sum(contact_pairs.values()) == 5`: a contagem coordenada obtida foi AB=0, AC=2, BC=2, total 4. A instrumentação registra 214 testes em raízes. Foram observados registros duplicados em pares de segmentos adjacentes que correspondem ao mesmo ponto geométrico. Em exemplos AC, o predicado legado baseado no produto escalar retorna verdadeiro mesmo quando os sinais dos produtos coordenados são (1,-1), caso em que o ponto está fora do segmento finito. Isso demonstra um falso positivo do predicado legado em candidatos específicos, mas não basta para fechar toda a reconciliação do ledger. Preservar as contagens e asserções atuais até uma classificação completa, sem forçar a CI a passar.

## CIs auxiliares

As execuções de AH.890 e AH.891 consultadas terminaram com sucesso após as correções de dependência e predicado. São verificações auxiliares; não substituem a homologação independente de AH.854 ou AH.886.

## Volume I — LaTeX

O documento mestre `latex/volume-I/main.tex` inclui atualmente os capítulos 1–4. A prova da CI `53237861428` tem 28 páginas, fontes incorporadas, sumário, bibliografia e índice. O PDF foi baixado e inspecionado em visão geral; não foram observados cortes ou sobreposições evidentes. O PDF informa `Tagged: no`; PDF/UA e marcação semântica permanecem pendentes.

O capítulo 5 ainda não está integrado ao documento mestre. Há um fragmento de tabela e testes isolado/em contexto; o PDF contextual de quatro páginas foi inspecionado e a tabela permanece sob correção visual devido à coluna de invariantes polinomiais comprimida e às quebras excessivas. O relatório visual dedicado é `diario_de_pesquisa/auditoria-visual-volume-I-capitulo-05-tabela-2027-01-02.md`. Os diagramas RI original e espelhado permanecem aprovados apenas no escopo da inspeção visual registrada anteriormente; isso não libera o capítulo 5 integralmente.

## Página pública

O workflow Pages `53243261341` terminou com sucesso e produziu o artefato `18443970283`. A inspeção do artefato gerado encontrou o estado editorial LaTeX atualizado (capítulos 1–5 com arquivos de trabalho), mas a seção científica publicada não refletia ainda os diagnósticos mais recentes de AH.854/AH.886. A URL pública `https://gabihenri.github.io/teoria-dos-nos/` não pôde ser aberta diretamente nesta sessão (falha de acesso/resolução); portanto, o artefato de build não é apresentado como verificação visual direta do site servido.

## Decisões

1. Não homologar AH.854 nem AH.886.
2. Não declarar Avanço 087 como etapa homologada; não foi encontrado registro explícito.
3. Reconciliar a página editorial e a fonte LaTeX com o estado efetivo do repositório, preservando os registros históricos.
4. Manter o Capítulo 5 fora do documento mestre até corrigir a tabela e concluir as auditorias matemáticas/visuais necessárias.
5. Manter C15 e `Wh(C15)` em aberto; capítulos 35–43 pendentes; livro não submetido.
