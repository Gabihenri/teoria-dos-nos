# Etapa editorial Livro Volume I — 004: primeiro modelo local de Reidemeister I

**Data:** 2027-01-01  
**Prioridade:** Livro — Volume I de Teoria dos Nós.  
**Repositório:** Gabihenri/teoria-dos-nos, branch main.  
**Estado:** figura vetorial de trabalho criada; revisão matemática independente pendente; CI e Pages desta etapa pendentes.

## 1. Objetivo

Iniciar a substituição do SVG combinado por modelos locais individuais, começando pelo movimento de Reidemeister I. O objetivo é explicitar os dois estados, o cruzamento único e a convenção de sobre/baixo.

## 2. Artefato criado

- Arquivo: diagramas/reidemeister-I.svg
- ID do inventário: TN-V-006
- Formato: SVG vetorial, 1200×520
- Dois painéis: arco simples sem cruzamentos e arco com uma volta e um cruzamento.
- A figura representa uma única curva imersa com um ponto duplo transversal. O primeiro ramo diagonal é o sobrepassante; o segundo ramo diagonal tem uma interrupção branca indicando o subpassante.
- Uma seta dupla indica que a operação local é reversível.
- Foram adicionados legenda de trabalho e textos alternativos PT/EN ao inventário visual.

A geometria foi ajustada para que o ramo vertical e o ramo horizontal se encontrem transversalmente no cruzamento. O desenho continua esquemático: deve ser cotejado com uma realização espacial e com as duas variantes de sinal do curl antes da aprovação.

## 3. Limites

A figura não está aprovada para publicação. A CI verifica presença do SVG e metadados de acessibilidade, não a correção topológica do desenho. O SVG combinado TN-V-001 permanece não aprovado. Os movimentos II e III ainda precisam de arquivos dedicados com dados de altura completos.

## 4. Integração editorial

- docs/livro-volume-I/visual-inventory.md recebeu TN-V-006, legenda e alt text.
- manuscrito/en/ch04-reidemeister-moves-draft.md recebeu atualização de estado.
- docs/livro-volume-I/index.md referencia a figura e mantém a ressalva de não aprovação.
- verificadores/book_volume_i_editorial_dossier.py passou a incluir o novo arquivo no inventário estrutural.
- mkdocs.yml já inclui a auditoria de tradução e a página do inventário visual.

## 5. Próxima ação

Antes de desenhar RII, revisar o modelo RI com parametrização espacial explícita e conferir os sinais dos dois curls sob uma convenção de orientação declarada. Em seguida, criar diagramas/reidemeister-II.svg com os dois cruzamentos de sinais opostos e a mesma ordem de altura da mesma dupla de ramos.

## 6. Pesquisa AH

A frente AH continua independente, com próxima etapa AH.830. A colagem C15 e Wh(C15) permanecem em aberto. Nenhum resultado editorial altera essas questões científicas.

## 7. Homologação e publicação

- CI editorial run **53162319564**: concluído com sucesso.
- GitHub Pages run **53162319542**: concluído com sucesso no commit 1593f8d9b5494b9ca417e70da251a6255b5f8eec.
- O workflow validou a construção do site e as páginas essenciais; a publicação foi concluída.
- A abertura direta da página pública do inventário visual por navegador externo retornou erro interno de acesso. Portanto, não declaro inspeção visual independente da página; a evidência disponível é o workflow de publicação concluído com sucesso.

A CI confirma a integridade estrutural do dossiê e a presença da figura. Não certifica a correção topológica de TN-V-006.

## 8. Auditoria da conectividade do diagrama

Durante a revisão do próprio SVG, foi detectado e corrigido um defeito importante da primeira versão: ela desenhava um arco horizontal atravessando uma volta fechada, o que, com a conexão representada, poderia ser interpretado como duas componentes, e não como uma única curva com um ponto duplo. A versão atual usa um único caminho imerso, com duas visitas transversais ao ponto de cruzamento e pareamento de ramos que mantém a curva como uma única componente. A interrupção branca está no segundo ramo, e o primeiro ramo é redesenhado como sobrepassante.

O verificador agora exige que a descrição SVG identifique uma única curva imersa e um ponto duplo transversal. Isso é uma checagem estrutural da declaração do desenho, não uma prova de que a parametrização gráfica é um modelo topológico correto. A revisão matemática independente continua obrigatória.

A ponta de seta que aparecia indevidamente no ramo sobrepassante também foi removida; a seta de transformação entre os painéis permanece.

## 9. Verificação final após a correção da conectividade

- CI editorial run **53163234092**: sucesso, incluindo a checagem estrutural do SVG TN-V-006 e sua descrição de curva imersa única com ponto duplo transversal.
- Pages run **53163234094**: sucesso; build, páginas essenciais, verificação do arquivo SVG publicado, configuração, artefato e deploy concluídos.
- A inspeção direta via navegador externo das URLs públicas do inventário e do SVG retornou erro interno. Não declaro confirmação visual independente; o que está confirmado é a publicação pelo workflow e os testes do artefato.
- O último commit de documentação deste diário foi posterior ao deploy acima; um rebuild de Pages para esse commit pode ainda estar na fila. O SVG e o verificador já estavam incluídos no commit publicado pelo run 53163234094.
