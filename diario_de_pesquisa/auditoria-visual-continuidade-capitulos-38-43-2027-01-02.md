# Auditoria visual de continuidade — capítulos 38–43 do Volume I — 02/01/2027

## Artefato efetivamente inspecionado

- Repositório: `Gabihenri/teoria-dos-nos`, branch `main`.
- PDF: artefato `volume-I-latex-proof`, ID `18450845666`.
- Workflow run: `53259881205`, conclusão `success`.
- Commit do PDF: `186f2df914a4694fcb6e64d7439fc6b594926bd0`.
- Extensão: 213 páginas; capítulos 38–43 nas páginas físicas 185–210 (26 páginas).

Este artefato é posterior à execução `53259874113` e contém a passagem explícita por BibTeX. Não é, porém, um build dos commits posteriores que corrigiram os caminhos de proveniência nos capítulos 30–34.

## Inspeção visual

As 26 páginas físicas 185–210 foram examinadas em folhas de contato; as páginas de abertura e as páginas com tabelas foram ampliadas para conferência.

- Capítulo 38: abertura, fórmulas do cone e blocos de texto legíveis; sem corte ou sobreposição evidente.
- Capítulo 39: hierarquia, equações e listas legíveis; a página de proveniência mantém a distinção entre resultados algébricos e a lacuna topológica.
- Capítulo 40: tabela comparativa C15/C21 cabe na largura útil; células, cabeçalho e texto posterior são legíveis. A fonte atual usa `tabularx`. Não há evidência visual de corte ou sobreposição nessa tabela.
- Capítulo 41: fórmulas e tabela de implicações legíveis; há um aviso residual pequeno de overfull no log-base (1,30823 pt), a reavaliar após recompilação.
- Capítulo 42: estrutura de seções e tabela de estado epistemológico legíveis; sem corte ou sobreposição evidente nas páginas inspecionadas.
- Capítulo 43: tabelas de direções e estado final legíveis; encerramento editorial e ressalvas visíveis, sem corte ou sobreposição evidente.

**Resultado limitado ao artefato:** composição visual dos capítulos 38–43 aprovada como inspeção de prova para as páginas examinadas. Isso não substitui revisão matemática, bibliográfica, linguística, acessibilidade ou aprovação editorial. A inspeção deve ser repetida no PDF produzido a partir do HEAD atual, pois houve correções posteriores nos capítulos 39, 41 e 43 e correções de proveniência nos capítulos 30–34.

## Diagnóstico BibTeX e referências

O artefato inclui `main.bbl` e `main.blg`. O `.blg` confirma a leitura de `references.bib` e registra 19 entradas processadas; o `.bbl` contém 19 itens bibliográficos. As chaves investigadas anteriormente — `Milnor1971`, `Quillen1973`, `Neukirch1999`, `Cohen1993` e `DavisKirk2001` — aparecem no `.bbl`. O `main.log` não contém avisos de citações ou referências cruzadas indefinidas, e a etapa de validação do workflow concluiu com sucesso.

O arquivo `references.bib` contém também entradas ainda não usadas nesta compilação; mantê-las no arquivo não é, por si só, erro. A conferência de metadados continua separada: nenhuma informação bibliográfica deve ser completada por inferência.

## Overfulls e dependência de nova prova

No log do artefato-base, os seis overfulls severos estavam associados a caminhos longos de proveniência:
- Capítulo 30: 298,28241 pt;
- Capítulo 31: 195,4948 pt;
- Capítulo 32: 111,42386 pt;
- Capítulo 33: 201,2939 pt e 186,49155 pt;
- Capítulo 34: 179,80464 pt.

As correções de quebra foram aplicadas posteriormente nos commits `ca787262`, `837a85a2`, `aa2a2f42`, `1f84af06` e registradas em lote no commit `cd46d748`. **Os valores depois das correções ainda não estão medidos**, pois não foi localizado build LaTeX posterior a esses commits.

O log-base também registra avisos pequenos de 0,31857 pt no capítulo 21 e 1,30823 pt no capítulo 41. O aviso do capítulo 41 não deve ser confundido com a tabela do capítulo 40.

## Página pública

A execução Pages `53260234784`, no commit `cd46d748`, terminou com sucesso e gerou o artefato `github-pages` ID `18450607510`. O artefato foi baixado e seus HTMLs foram examinados:
- a página `livro-volume-I/index.html` contém a navegação dos capítulos 1–43, o estado de 213 páginas e as ressalvas sobre C15, AH.854 e AH.886;
- o link do capítulo técnico 30 aponta para `pesquisa/30-colagem-integral-fronteira-c15/`;
- as sínteses editoriais do capítulo 30 estão identificadas como rascunhos;
- a página técnica do capítulo 30 mantém explícita a não identificação da colagem original e a questão aberta de `Wh(C15)`.

A abertura direta das URLs públicas por navegador não foi possível nesta sessão. O artefato Pages confirma o HTML produzido pelo workflow, mas **não equivale à inspeção direta do conteúdo servido no domínio público**.

## Estado e próximo gate

1. Executar nova compilação LaTeX sobre o HEAD atual, sem alterar o workflow.
2. Comparar os seis overfulls antes/depois e confirmar o aviso residual do capítulo 41.
3. Reinspecionar visualmente capítulos 38–43 no PDF novo, sobretudo as alterações posteriores nos capítulos 39, 41 e 43 e a tabela do capítulo 40.
4. Preservar a distinção entre a publicação Pages gerada e a verificação direta do URL público.

C15 e `Wh(C15)` associados à colagem geométrica original permanecem em aberto. AH.854 permanece não homologada como auditoria completa. AH.886 permanece homologada somente no escopo estrito registrado. O livro não foi submetido; PDF/UA e marcação semântica permanecem pendentes.
