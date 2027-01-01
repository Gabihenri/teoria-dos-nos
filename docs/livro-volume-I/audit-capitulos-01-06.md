# Auditoria editorial dos capítulos 1–6 — etapa Livro 002

**Data:** 2027-01-01  
**Objetivo:** transformar o corpus de pesquisa inicial em amostra editorial defensável, sem reescrever silenciosamente resultados científicos e sem confundir verificação computacional com revisão matemática.

## 1. Diagnóstico executivo

Os seis arquivos existem, mas nenhum deve ser marcado como pronto para submissão. Os capítulos 1, 3, 4, 5 e 6 formam uma sequência coerente para a abertura do livro. O capítulo 2 é um estudo geométrico AH muito específico e não se integra naturalmente à progressão introdutória; recomenda-se movê-lo para suplemento/interlúdio ou retirá-lo do Volume I, sujeito à decisão do autor.

**Primeira amostra recomendada:** capítulo 4 (movimentos de Reidemeister), acompanhado do capítulo 5 (nó trivial e Hopf), depois de uma revisão matemática e visual. O capítulo 3 é mais ambicioso e depende de uma exposição rigorosa da genericidade e da classificação dos eventos; não deve ser a primeira amostra até fechar as dependências bibliográficas e os casos PL.

## 2. Auditoria individual

### Capítulo 1 — Programa e método matemático

**Arquivo-fonte:** docs/pesquisa/01-programa-e-metodo.md  
**Estado:** existe; adequado como material de introdução metodológica, não como capítulo final.

**Pontos fortes**
- Define nós e enlaces por embeddings e isotopia ambiente.
- Distingue categorias suave, PL e tame.
- Explicita uma hierarquia epistemológica entre teorema, verificação computacional, evidência numérica e conjectura.
- Adota uma estrutura útil para demonstrações e rastreabilidade.

**Pendências**
- Converter o texto de protocolo interno em prosa de livro: motivação, exemplos e referências externas.
- Fixar notação de orientação, diagramas regulares, projeção e categorias.
- Explicar brevemente os pré-requisitos e o papel de S³ versus R³.
- Decidir se o protocolo de evidência será capítulo inicial, prefácio metodológico ou apêndice.
- Acrescentar bibliografia introdutória e referências precisas para os resultados clássicos.

**Risco:** baixo a moderado. A maior lacuna é didática/editorial, não uma contradição matemática identificada nesta leitura.

### Capítulo 2 — Estudo de caso AH.7.722

**Arquivo-fonte:** docs/pesquisa/02-estudo-de-caso-ah-722.md  
**Estado:** existe; não recomendado como capítulo 2 na arquitetura atual.

**Pontos fortes**
- Problema local claramente formulado.
- Operador de projeção e matrizes são explícitos.
- A auditoria aritmética do determinante é reproduzível.

**Pendências**
- Explicar ao leitor por que a construção pertence a um livro de teoria dos nós.
- Inserir contexto topológico e ligação demonstrada com nós/enlaces, se existir.
- Se não houver essa ligação, mover para suplemento ou retirar do Volume I.
- Não converter o resultado sobre projeções de planos normais em conclusão sobre invariantes de nós sem uma ponte matemática demonstrada.

**Risco:** alto de quebra de unidade editorial. A recomendação é não incluir no corpo principal sem decisão e justificativa do autor.

### Capítulo 3 — Teorema de Reidemeister

**Arquivo-fonte:** docs/pesquisa/03-teorema-reidemeister-demonstracao-auditada.md  
**Estado:** existe; exposição avançada em desenvolvimento; não pronta como demonstração autocontida.

**Pontos fortes**
- Separa corretamente as direções necessária e suficiente.
- Identifica o uso de posição geral/transversalidade.
- Não infere finitude apenas da compacidade.
- Distingue a rota suave da rota PL.
- Reconhece que a enumeração PL de casos locais ainda não foi reconstruída.

**Pendências críticas**
1. Identificar precisamente o teorema de posição geral usado para a família de projeções, com hipótese e referência.
2. Demonstrar que a perturbação preserva a condição de que cada seção espacial seja um embedding.
3. Justificar que os únicos eventos de codimensão um relevantes são os três movimentos, com a classificação local e as condições de altura.
4. Tornar rigorosa a afirmação de finitude dos parâmetros excepcionais.
5. Na rota PL, enumerar os casos locais da triangulação/disk moves ou declarar com precisão que a demonstração é citada e não reconstruída.
6. Corrigir e completar referências: edição/paginação de Kawauchi, dados completos de Ozsváth–Stipsicz–Szabó e referência exata para disk moves.
7. Não apresentar o mapa de Whitney como prova isolada do movimento I.

**Risco:** alto, por dependências técnicas e bibliográficas. Recomenda-se um revisor externo em topologia geométrica antes de tratar o texto como prova completa.

### Capítulo 4 — Movimentos de Reidemeister

**Arquivo-fonte:** docs/pesquisa/04-movimentos-reidemeister-modelos-locais.md  
**Estado:** fonte PT existente; tradução de trabalho EN em manuscrito/en/ch04-reidemeister-moves-draft.md. A formatação foi limpa e as notas de produção foram retiradas do corpo do manuscrito. Ainda não é amostra pronta: revisão matemática, bibliográfica, linguística e visual pendente.

**Pontos fortes**
- Define diagramas regulares e dados de sobre/baixo.
- Isola os movimentos I, II e III.
- Explica por que o cruzamento triplo é apenas projetado no movimento III.
- Distingue isotopia planar dos três movimentos.
- Evita alegar que o número de cruzamentos é invariante.

**Pendências**
- O SVG combinado atual não está aprovado: RI precisa de estados mais claros; RII e RIII precisam de auditoria completa das lacunas de sobre/baixo e da ordem de altura. Produzir/validar figuras individuais e variantes admissíveis de cada movimento.
- Conferir que cada argumento local em bola espacial é suficiente para a isotopia ambiente relativa à fronteira.
- Uniformizar nomenclatura, orientação e convenção de sinal.
- Substituir a referência bibliográfica incompleta “knotentheorie” por dados editoriais corretos da obra de Reidemeister consultada.
- Completar edição de Adams e páginas/teoremas de Kawauchi.
- Evitar repetição com o capítulo 3; o capítulo 4 deve ser expositivo, enquanto o capítulo 3 contém o argumento global e suas dependências.

**Risco:** moderado. Requer revisão das figuras e das referências.

### Capítulo 5 — Nó trivial e enlace de Hopf

**Arquivo-fonte:** docs/pesquisa/05-no-trivial-e-enlace-de-hopf.md  
**Estado:** fonte PT existente; tradução de trabalho EN criada em manuscrito/en/ch05-unknot-hopf-link-draft.md. Candidato a amostra junto ao capítulo 4, mas ainda não liberado.

**Pontos fortes**
- Define o unknot e o Hopf positivo.
- Usa linking number para provar que Hopf e unlink são distintos.
- Explica a minimalidade de dois cruzamentos do Hopf.
- Apresenta o exterior T²×I e seu grupo fundamental.
- Declara as convenções de Jones e Alexander e limita o escopo dos verificadores.

**Pendências críticas**
1. Verificar o sinal do linking number em relação ao desenho SVG e à orientação efetiva das componentes. O SVG atual não contém setas de orientação e as lacunas brancas são recobertas pelos traços pretos desenhados em seguida; portanto, não certifica o sinal nem a relação sobre/baixo.
2. Verificar que o SVG de Hopf representa exatamente o fecho positivo de σ₁² sob a convenção declarada.
3. Confirmar a convenção de variável e normalização de Jones para Hopf positivo e unlink de duas componentes em uma fonte padrão.
4. Completar a demonstração celular do módulo de Alexander multivariável e identificar precisamente o anel e a noção de ordem adotados.
5. Explicar com clareza a diferença entre exterior e complemento aberto ao escrever π₁(S³\\H).
6. Completar dados bibliográficos de Rolfsen e Adams.
7. Corrigir o SVG Hopf: setas de orientação, lacunas de sobre/baixo realmente visíveis, legenda e alt text em idioma consistente.
8. Verificar se a tabela compara invariantes sob normalizações compatíveis.

**Risco:** moderado. As identidades são plausíveis e internamente coerentes, mas a orientação do desenho e a normalização polinomial precisam de cotejo externo.

### Capítulo 6 — Poder de distinção e limites dos invariantes

**Arquivo-fonte:** docs/pesquisa/06-poder-de-distincao-e-limites-dos-invariantes.md  
**Estado:** existe; adequado como capítulo de síntese didática após revisão bibliográfica.

**Pontos fortes**
- Formula corretamente a assimetria lógica: valores diferentes distinguem; valores iguais não classificam em geral.
- Usa Hopf/unlink e Borromeu/unlink para comparar dados par a par e triplos.
- Distingue a especialização e normalização dos polinômios.
- Evita reivindicar completude ou originalidade.

**Pendências críticas**
1. Conferir a expressão multivariável de Alexander dos Borromeanos, incluindo unidades e convenção.
2. Conferir a expressão de Jones para a palavra de trança (σ₁σ₂⁻¹)³ e a identificação do fecho como Borromeu.
3. Citar a definição de μ₁₂₃, o sistema de basing e a indeterminação; não depender apenas de referência a uma etapa interna.
4. Verificar a aplicação exata do resultado de Landvoy a P(-3,5,7), com página/proposição e convenções.
5. Explicar que a igualdade de Alexander entre o pretzel e o unknot é um exemplo específico, não um método geral para detectar não trivialidade.
6. Acrescentar fontes completas para Milnor, Jones e Alexander e conferir DOI/volume/páginas.

**Risco:** moderado a alto, porque reúne várias convenções e fontes distintas.

## 3. Ordem recomendada de produção

1. **Capítulo 4:** revisão matemática e visual; primeira amostra inglesa.
2. **Capítulo 5:** tradução inglesa criada; revisar orientação, linking number, Alexander e Jones, corrigir o SVG Hopf e obter cotejo bibliográfico antes de liberar a segunda amostra.
3. **Capítulo 1:** converter protocolo em introdução didática e decidir sua posição.
4. **Capítulo 6:** consolidar como capítulo de síntese dos invariantes.
5. **Capítulo 3:** revisão especializada da prova suave/PL; só depois preparar versão inglesa.
6. **Capítulo 2:** aguardar decisão autoral; não bloquear os demais capítulos.

## 4. Controle editorial de figuras

Os arquivos SVG existentes são fontes vetoriais, não figuras editoriais aprovadas:
- diagramas/reidemeister-moves.svg
- diagramas/unknot-reidemeister-I.svg
- diagramas/hopf-link.svg
- diagramas/hopf-group-comparison.svg

Para cada um: revisão matemática, legenda, alt text EN/PT, proveniência/licença, chamada sequencial no texto e arquivo de produção no formato indicado pela editora. A figura C15 não será incorporada à amostra inicial.

## 5. Critério de liberação da amostra

Um capítulo só será marcado como **amostra editorial pronta** quando:
- o argumento matemático tiver sido revisto por pessoa independente;
- cada afirmação tiver fonte ou demonstração suficiente;
- todas as convenções estiverem explícitas e consistentes com as figuras;
- as referências bibliográficas estiverem completas;
- as figuras tiverem revisão matemática, legenda, alt text e direitos;
- a tradução inglesa tiver sido revisada;
- a versão e o commit estiverem identificados.

A CI automatizada pode validar estrutura e rastreabilidade, mas não pode declarar que a prova está matematicamente correta nem substituir parecer externo.

## 6. Decisões autorais que permanecem abertas

- Capítulo 2: corpo, interlúdio, apêndice ou exclusão.
- Capítulo 3: manter duas rotas (suave e PL) no corpo ou apresentar uma prova principal e a outra como nota.
- Capítulo 4: convenção de orientação e padrão de figuras.
- Capítulo 5: confirmar preferência de normalização Jones e notação de Alexander.
- Capítulos 1–6: confirmar inglês americano ou britânico.
