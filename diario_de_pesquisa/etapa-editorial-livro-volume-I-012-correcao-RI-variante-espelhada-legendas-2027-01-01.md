# Etapa editorial Livro Volume I — 012: correção estrutural do TN-V-006 e variante espelhada

**Data:** 2027-01-01  
**Escopo:** correção da continuidade visual do Reidemeister I, verificação de autocruzamento, variante espelhada e legendas bilíngues.  
**Estado:** CI editorial aprovada; exportação PDF/EPS aprovada; Pages publicada com sucesso. A URL pública foi solicitada diretamente, mas o navegador e a conexão HTTP desta sessão retornaram erro de acesso; não afirmo inspeção visual pós-publicação.

## 1. Defeito reportado e diagnóstico

O autor conferiu diretamente o SVG público e observou que o painel After parecia composto por três partes desconectadas, sem cruzamento legível. A seta já estava na extremidade direita correta, mas a lacuna do subpassante estava ampla e a continuidade do sobrepassante não era suficientemente legível.

A crítica foi tratada como defeito real de produção, não como divergência cosmética.

## 2. Correção TN-V-006

O SVG agora possui identificadores semânticos separados:
- `ri-immersed-arc`: um único caminho SVG, com um único comando M e um percurso completo até a extremidade verdadeira;
- `ri-underpass-gap`: lacuna branca curta `M910 265 L920 275`, largura 9, centrada em (915,270);
- `ri-overpass-bridge`: redesenho contínuo do ramo sobrepassante, da aproximação inferior esquerda, através do cruzamento, até o laço superior.

O ponto (915,270) aparece exatamente duas vezes na parametrização do arco, representando as duas visitas ao único ponto duplo. A seta de orientação continua associada ao caminho completo.

## 3. Verificação geométrica fortalecida

O verificador `verificadores/reidemeister_diagram_geometry.py` agora:
1. analisa o XML SVG e exige um único caminho imerso e um único comando inicial;
2. exige duas visitas ao ponto duplo declarado;
3. exige que a ponte do sobrepassante passe pelo cruzamento;
4. exige lacuna curta, centrada e com largura definida, apenas no subpassante;
5. verifica a seta na extremidade real;
6. amostra as cinco cúbicas do arco e conta interseções entre segmentos não adjacentes: o conjunto de autocruzamentos deve ser exatamente `{(915,270)}`;
7. verifica transversalidade local pelo determinante 11700.

Isso detecta desconexão do caminho SVG, ausência da ponte sobrepassante, deslocamento/alargamento da lacuna e cruzamentos adicionais no modelo amostrado. Como todo teste numérico amostrado, não é um teorema de ausência de interseções infinitesimais não detectadas entre amostras; a precisão geométrica declarada deve ser preservada.

## 4. Variante espelhada TN-V-009

Foi criado `diagramas/reidemeister-I-mirror.svg`, refletindo a geometria de TN-V-006 no eixo horizontal. O verificador confirma a correspondência dos caminhos e a inversão do determinante de +11700 para −11700, mantendo a transversalidade e a relação de sobre/baixo.

A variante espelhada é um segundo tipo de curl, não um novo movimento de Reidemeister. As duas figuras têm legendas e textos alternativos PT/EN em `docs/livro-volume-I/reidemeister-I-captions-pt-en.md`.

## 5. CI

A execução editorial **53175479117** concluiu com sucesso, incluindo:
- Verify editorial dossier;
- Audit Reidemeister crossing geometry.

A homologação final após os ajustes de documentação ocorreu em CI editorial **53176381903**, sucesso. As falhas anteriores do novo verificador foram corrigidas:
- contagem de comando M substituiu regex incorreta;
- leitura do atributo marker-end passou a usar o valor XML parseado;
- verificação do sinal espelhado passou a usar o valor esperado independente.

## 6. Publicação e produção

A exportação PDF/EPS foi concluída no workflow **53176018889**, job de exportação com sucesso; artefato **18415763112** contém oito arquivos, incluindo TN-V-009. A publicação Pages da versão documental final concluiu com sucesso no workflow **53176381893**. A tentativa de abrir diretamente `https://gabihenri.github.io/teoria-dos-nos/diagramas/reidemeister-I.svg` retornou erro no navegador e falha de resolução DNS no ambiente HTTP desta sessão. Assim, a publicação está homologada por CI/Pages, mas a inspeção HTTP direta do conteúdo público permanece não confirmada.

## 7. Limites científicos

A CI confirma a conectividade do caminho SVG, a única interseção no modelo poligonal amostrado, a transversalidade local e a inversão de sinal na reflexão. Ela não substitui uma prova de isotopia ambiente ou uma revisão matemática independente.

A identificação da colagem C15 e `Wh(C15)` permanece em aberto.
