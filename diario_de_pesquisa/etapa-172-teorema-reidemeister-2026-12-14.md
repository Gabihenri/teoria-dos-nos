# Etapa 172 — Teorema de Reidemeister — 14/12/2026

## 1. Enunciado

Sejam \(D_0,D_1\) diagramas de enlaces tame em \(S^3\). Eles representam enlaces ambientemente isotópicos se, e somente se, existe uma sequência finita de isotopias planares e movimentos de Reidemeister dos tipos I, II e III que transforma \(D_0\) em \(D_1\).

O enunciado também vale para diagramas orientados, desde que as orientações das componentes sejam respeitadas durante as transformações. A equivalência considerada é isotopia ambiente; não se está considerando equivalência por reflexão do espaço.

## 2. Definição operacional dos movimentos

Cada movimento ocorre dentro de um disco do plano, fora do qual o diagrama não muda.

- **Tipo I (RI):** introduz ou remove uma volta local com um único cruzamento.
- **Tipo II (RII):** introduz ou remove dois cruzamentos entre dois arcos que se tornam tangentes no evento singular. A informação de sobre/por baixo deve ser a correspondente à deformação espacial; não se pode escolher arbitrariamente os sinais dos dois cruzamentos.
- **Tipo III (RIII):** desloca um arco através de um cruzamento formado por dois outros arcos. Os três cruzamentos permanecem, e a informação de alturas é transportada coerentemente.

As imagens usuais dos movimentos devem ser lidas com os extremos dos arcos fixos na fronteira do disco local, salvo a deformação planar permitida. Os diagramas fora do disco coincidem.

## 3. Primeira implicação: movimentos implicam isotopia ambiente

Cada movimento pode ser realizado por uma deformação local do enlace em três dimensões, sem cortar os arcos e sem permitir que componentes ou pontos distintos do enlace se atravessem.

- Em RI, a volta local é introduzida ou desfeita no espaço.
- Em RII, os dois arcos são aproximados ou afastados, com a ordem de alturas compatível.
- Em RIII, um arco desliza sobre ou sob o cruzamento dos outros dois, mantendo a ordem espacial.

Uma isotopia planar também não altera o tipo do enlace. Como a composição de isotopias ambiente continua sendo uma isotopia ambiente, qualquer sequência finita desses movimentos preserva a classe do enlace.

**Ressalva sobre enquadramentos:** RI não preserva, em geral, o enquadramento/framing induzido por uma moldura desenhada no diagrama. O teorema clássico trata do tipo de nó ou enlace sem framing. Em teorias de enlaces enquadrados, a equivalência diagramática exige convenções e movimentos modificados.

## 4. Segunda implicação: isotopia ambiente implica sequência de movimentos

Suponha que \(L_0\) e \(L_1\) sejam enlaces tame ambientemente isotópicos. Podemos representar a isotopia por uma família de embeddings \(L_t\), \(t\in[0,1]\), após escolher representantes suficientemente regulares.

Fixe uma projeção genérica no plano. A família projetada varia continuamente. Uma perturbação genérica da isotopia, mantendo os extremos em projeções regulares, permite que:
- para quase todo \(t\), a projeção seja regular;
- os parâmetros excepcionais sejam finitos e isolados;
- em cada parâmetro excepcional ocorra apenas um evento singular elementar.

Os eventos elementares que alteram o tipo combinatório da projeção são:

1. **Evento de cúspide (dobramento local):** nasce ou desaparece uma pequena volta. Ao atravessar o evento, o diagrama muda por RI.
2. **Evento de tangência entre dois ramos:** dois cruzamentos nascem ou desaparecem juntos. A mudança é RII.
3. **Evento de ponto triplo:** três ramos passam por uma configuração de encontro triplo transversal. A mudança é RIII.

Fora desses instantes, a projeção varia por isotopia planar. Percorrendo o intervalo de parâmetros, obtemos uma sequência finita de isotopias planares e movimentos RI, RII e RIII que liga os diagramas extremos.

Este é o esqueleto geométrico da prova. A afirmação de que uma perturbação genérica pode ser escolhida com exatamente esses eventos é formalizada por argumentos de transversalidade/genericidade. Não se deve interpretar o esboço como uma demonstração completa desses resultados técnicos.

## 5. O papel de cada movimento

| Movimento | Evento na projeção | Variação do número de cruzamentos |
|---|---|---:|
| RI | Cúspide / volta local | \(+1\) ou \(-1\) |
| RII | Tangência de dois ramos | \(+2\) ou \(-2\) |
| RIII | Ponto triplo | \(0\) |

A tabela descreve a variação local. Isotopias planares não alteram o número de cruzamentos.

## 6. Consequências imediatas

1. O tipo de enlace pode ser estudado por diagramas, desde que se leve em conta a equivalência gerada pelos três movimentos.
2. Para provar que uma quantidade definida em diagramas é um invariante do enlace, basta verificar que ela não muda sob isotopia planar e RI, RII e RIII.
3. Se dois diagramas têm números de cruzamentos diferentes, isso não prova que representem enlaces diferentes: RI e RII podem alterar esse número.
4. O número mínimo de cruzamentos é um invariante, mas o teorema, por si só, não fornece um método eficiente para calcular esse mínimo.

## 7. Orientações e convenções

Para diagramas orientados, as setas nas componentes são transportadas ao longo da deformação. Há variantes orientadas dos três movimentos, mas todas decorrem dos mesmos eventos geométricos, com orientações locais compatíveis.

Não se deve confundir:
- isotopia ambiente com reflexão especular;
- inversão da orientação de uma componente com reflexão do espaço;
- equivalência de enlaces comuns com equivalência de enlaces enquadrados.

O teorema enunciado é para isotopia ambiente em \(S^3\) (ou \(\mathbb R^3\), com a convenção usual de compactificação), e não identifica automaticamente um enlace com sua imagem refletida.

## 8. Classificação do resultado

- **Teorema padrão estabelecido:** equivalência ambiente de enlaces corresponde a equivalência de diagramas por isotopia planar e movimentos RI–RIII.
- **Implicação direta:** cada movimento diagramático é realizável por isotopia ambiente local.
- **Implicação profunda:** a genericidade da família de projeções reduz os eventos excepcionais aos três tipos.
- **Nível da demonstração nesta etapa:** esboço geométrico; detalhes de transversalidade e aproximação tame/PL ficam registrados como aparato técnico, não demonstrados integralmente.
- **Originalidade/prioridade:** nenhuma reivindicação.
- **Bibliografia:** preliminar e não exaustiva.

## 9. Referências

- Encyclopedia of Mathematics, “Reidemeister theorem”: enunciado para enlaces em \(S^3\), incluindo isotopia planar e versão orientada. https://encyclopediaofmath.org/wiki/Reidemeister_theorem
- Simon Salamon, *Geometric Topology*, seção 2.3.2: interpretação dos movimentos como eventos singulares genéricos em uma família de projeções. https://nms.kcl.ac.uk/simon.salamon/GT2025.pdf
- *Low-Dimensional Topology and Knot Theory*, seção 3.2: enunciado e esboço pela isotopia genérica e eventos singulares. https://cjhb.site/Files.php/HTML/C3.12%20Low-Dimensional%20Topology%20and%20Knot%20Theory/notes.pdf
- Stanford, *Knot Theory*, Teorema 1.1.3: diagramas e movimentos de Reidemeister. https://stanford.edu/~sfh/knot.pdf
- J. W. Alexander, “On types of knotted curves”, *Annals of Mathematics* 28 (1927), 562–567.

## 10. Próxima etapa

Etapa 173 — Aplicações dos movimentos de Reidemeister: simplificação de diagramas, exemplos do nó trivial e do trevo, e distinção entre redução de cruzamentos e prova de trivialidade. A demonstração de não trivialidade será preparada sem antecipar os polinômios de Alexander e Jones.
