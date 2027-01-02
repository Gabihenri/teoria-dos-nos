# Etapa editorial 027 — auditoria visual do Capítulo 5

**Data:** 02/01/2027  
**Escopo:** preparação visual do capítulo sobre nó trivial e enlace de Hopf; nenhum recurso novo foi liberado.

## Inventário e critérios

Foram inspecionados os fontes dos dois SVGs usados pelo capítulo e a tabela comparativa em Markdown. Critérios: topologia do traço; número e transversalidade de cruzamentos; dados de sobre/baixo; orientação e sinal quando aplicável; legibilidade e contraste; correspondência com o texto; legenda e alt text; editabilidade; inspeção final no PDF e no site.

### TN-V-010 — nó trivial / Reidemeister I

Fonte: `diagramas/unknot-reidemeister-I.svg`. O painel mínimo apresenta uma circunferência simples. No painel com torção, a fonte desenha o caminho preto e depois desenha a lacuna branca e novamente um caminho preto sobre a mesma posição. A última camada preta cobre a lacuna; logo o subpassante não fica visualmente interrompido. Não há orientação/seta explícita para o arco. **Classificação: CORRIGIR.** Redesenhar a ordem de camadas, verificar exatamente um ponto duplo transversal e explicitar a relação de sobre/baixo com alt text preciso.

### TN-V-011 — enlace de Hopf

Fonte: `diagramas/hopf-link.svg`. O título declara o fecho positivo de `σ₁²`, mas o SVG não inclui setas de orientação. Os caminhos de gap são seguidos por traços pretos coincidentes, que os cobrem. A figura, portanto, não certifica os dados de sobre/baixo nem os sinais dos cruzamentos. **Classificação: CORRIGIR.** Redesenhar as componentes com ordem de camadas efetiva, setas e rótulos K₁/K₂; conferir os dois cruzamentos mistos e o sinal sob convenção explícita. A afirmação algébrica de linking number +1 não pode depender desta figura ainda defeituosa.

### TN-T-005 — tabela comparativa

A tabela resume componentes, cruzamentos mínimos, Alexander e Jones para unknot, Hopf e unlink. O aviso de que a expressão multivariável de Alexander depende da normalização é essencial. O item está em Markdown, não em LaTeX, e não foi inspecionado em PDF de prova. **Classificação: CORRIGIR / AGUARDAR PROVA.** Converter para tabela editável, preservar o aviso de convenção e conferir quebra de linha, largura e legibilidade em tamanho final.

## Decisão

O Capítulo 5 **não será incluído ainda** no manuscrito LaTeX. Os dois diagramas precisam ser corrigidos e submetidos a verificação geométrica e inspeção visual do PDF/site. A tabela precisa ser convertida e inspecionada. Esta etapa é inventário e diagnóstico, não aprovação visual. Nenhum dos três recursos recebeu classificação APROVADO.

## Estado paralelo — MathJax

A inspeção do artefato Pages do commit `f346879` confirmou que a configuração MathJax foi publicada, mas o HTML ainda continha duas barras invertidas em `\\cdot` e `\\leq` no trecho matemático do índice do livro. O código-fonte em `docs/livro-volume-I/index.md` foi corrigido para uma barra invertida em cada comando no commit seguinte. A CI editorial passou; a nova publicação Pages e a inspeção do artefato corrigido ainda devem ser concluídas. A URL pública não foi acessível diretamente por HTTP nesta sessão; portanto, não se declara inspeção ao vivo.
