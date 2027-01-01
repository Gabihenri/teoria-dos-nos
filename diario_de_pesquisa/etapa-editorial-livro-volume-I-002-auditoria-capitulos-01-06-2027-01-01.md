# Etapa editorial Livro Volume I — 002: auditoria dos capítulos 1–6

**Data:** 2027-01-01  
**Prioridade:** Livro — Volume I de Teoria dos Nós.  
**Repositório:** Gabihenri/teoria-dos-nos, branch main.  
**Estado:** auditoria editorial registrada; CI e publicação Pages pendentes.

## Trabalho realizado

Foram relidos os seis arquivos-fonte iniciais:
- docs/pesquisa/01-programa-e-metodo.md
- docs/pesquisa/02-estudo-de-caso-ah-722.md
- docs/pesquisa/03-teorema-reidemeister-demonstracao-auditada.md
- docs/pesquisa/04-movimentos-reidemeister-modelos-locais.md
- docs/pesquisa/05-no-trivial-e-enlace-de-hopf.md
- docs/pesquisa/06-poder-de-distincao-e-limites-dos-invariantes.md

Nenhum foi marcado como pronto para submissão. A auditoria individual está em docs/livro-volume-I/audit-capitulos-01-06.md.

## Decisões editoriais de trabalho

1. Capítulos 4 e 5 são os candidatos mais promissores para a primeira amostra inglesa, mas dependem de revisão matemática, bibliográfica e visual.
2. Capítulo 3 não deve ser apresentado como prova autocontida: a rota suave depende de posição geral/transversalidade e classificação dos eventos; a rota PL ainda não enumera autonomamente todos os casos locais.
3. Capítulo 1 precisa ser convertido de protocolo de pesquisa em introdução didática.
4. Capítulo 6 precisa de auditoria das convenções de Alexander, Jones e Milnor, e de referências bibliográficas completas.
5. Capítulo 2 não tem ligação editorial suficientemente explicada com a sequência introdutória de teoria dos nós. Recomenda-se interlúdio, suplemento ou retirada do corpo, aguardando decisão do autor.

## Figuras

Foram confirmados quatro SVGs de fundamentos no inventário anterior. Ainda não são figuras aprovadas para publicação: requerem auditoria matemática, legenda, alt text EN/PT, proveniência/licença e formatos de produção da editora. O desenho de Hopf deve ser cotejado com a orientação e a convenção positiva de σ₁² antes de confirmar o sinal de linking number.

## Critério de amostra

A CI verifica existência, navegação e rastreabilidade. Não certifica correção matemática, revisão externa, tradução ou aceite editorial. Um capítulo só será liberado como amostra após revisão independente e conclusão das pendências específicas.

## Pesquisa AH e C15

A prioridade desta etapa foi editorial. A frente AH permanece registrada e independente, com próxima etapa AH.830. A identificação da colagem geométrica original C15 com os modelos auxiliares e Wh(C15) continuam em aberto; nada nesta etapa altera esse estado.

## Arquivos e navegação atualizados

- docs/livro-volume-I/audit-capitulos-01-06.md
- docs/livro-volume-I/chapter-map-pt.md
- docs/livro-volume-I/index.md
- mkdocs.yml
- README.md
- indice-mestre.md
- verificadores/book_volume_i_editorial_dossier.py
- .github/workflows/pages.yml

## Primeira tradução de trabalho em inglês

Foi criada a primeira tradução de trabalho para o manuscrito internacional:

- manuscrito/en/ch04-reidemeister-moves-draft.md

O texto traduz o capítulo 4 (movimentos de Reidemeister), preserva o escopo da fonte portuguesa e declara explicitamente que ainda não passou por revisão matemática independente, copy-editing ou formatação editorial. As referências de Reidemeister, Adams e Kawauchi continuam provisórias, com edição/paginação a confirmar. A tradução não é uma amostra aprovada para submissão.

A ordem de produção mantém capítulos 4 e 5 como candidatos iniciais. O próximo trabalho deve cotejar a tradução com o texto português parágrafo a parágrafo, revisar as figuras I–III e completar a bibliografia antes de preparar a versão do capítulo 5.

## CI da etapa

A CI dedicada foi homologada no run **53160179992**, job **164618752635**, com sucesso. O verificador confirma os oito documentos do dossiê, a matriz e a proposta 1–43, os cinco SVGs conhecidos, a auditoria individual 1–6 e a existência do rascunho inglês do capítulo 4 com rótulo explícito de tradução não revisada.

As execuções anteriores falharam por defeitos de sintaxe no próprio verificador e por uma comparação sensível a maiúsculas/minúsculas. Esses problemas foram corrigidos; não eram falhas dos capítulos. O verificador agora passou.

A publicação Pages do commit final 228ed42a66a84de48a3fad4dd0d37e86fa634d32 está em execução no run 53160179853; não registrar como publicada até o término com sucesso.


## Auditoria do SVG Reidemeister

A inspeção direta do SVG combinado diagramas/reidemeister-moves.svg mostrou que ele não deve ser aprovado para produção ainda. O painel RI não separa claramente os estados; os painéis RII e RIII precisam de verificação de todas as lacunas de sobre/baixo e da ordem de altura. O inventário visual agora registra a não aprovação e recomenda três figuras vetoriais separadas, revisadas matematicamente. Isso é uma pendência do desenho, não uma objeção aos movimentos clássicos.

## Homologação final e publicação

A versão fortalecida do verificador passou no run **53160670071**, job **164620283069**. A checagem inclui agora a condição de que o SVG combinado de Reidemeister permaneça explicitamente marcado como não aprovado até revisão matemática.

O site foi reconstruído e publicado no run **53160670039**, job **164620376912**, com sucesso. O build, a verificação de páginas essenciais e a etapa de publicação passaram. A página editorial da auditoria dos capítulos 1–6 está incluída na publicação.


## Etapa editorial 003 — auditoria da tradução inglesa

Foi criada a nota docs/livro-volume-I/ch04-translation-audit.md. A revisão confirma consistência terminológica geral, mas registra três limites matemáticos importantes:
- os lemas locais I–III ainda são argumentos esquemáticos, sem modelos coordenados explícitos nem referência precisa para a isotopia local;
- o novo diagrama de RII deve mostrar sinais opostos e a mesma ordem de altura da mesma dupla de ramos nos dois cruzamentos;
- o diagrama RIII deve mostrar os três cruzamentos e a ordem total de altura coerente.

A grafia bibliográfica do título de Reidemeister foi corrigida para *Knotentheorie*, mas os dados editoriais e páginas ainda precisam ser conferidos no exemplar realmente consultado. A tradução permanece não liberada.
