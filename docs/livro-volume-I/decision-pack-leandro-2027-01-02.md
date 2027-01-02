# Dossiê de decisões editoriais — Volume I

**Estado:** preparado para decisão do autor; nenhuma ação externa autorizada.
**Autor:** Leandro Sabino dos Santos. **Referência:** build LaTeX 337, PDF de prova com 219 páginas.
**Regra:** cada item exige aprovação expressa antes de convite, envio de amostra, negociação, cadastro, publicação de capa final ou submissão. Este dossiê não constitui aprovação.

## 1. Revisão matemática independente

### 1.1 Candidatos fundamentados

Seleção baseada em perfis institucionais públicos consultados em 02/01/2027. Pertinência temática não significa disponibilidade. Antes de qualquer convite, verificar coautorias, orientação, colaboração, vínculos institucionais, disputas e outros conflitos. Nenhum contato foi inventado.

| Candidato | Afiliação pública | Adequação | Ressalva |
|---|---|---|---|
| Jessica Purcell | Monash University, Topology group | 3-manifolds, geometria hiperbólica e teoria dos nós; adequada a complementos, cirurgia e geometrização. | Verificar conflitos e disponibilidade. |
| John Luecke | University of Texas at Austin | Teoria dos nós e 3-manifolds; experiência ligada a cirurgias e teoremas de complementos. | Muito sênior; verificar disponibilidade e escopo. |
| Hans U. Boden | McMaster University, Geometry & Topology | Topologia de baixa dimensão, variedades de caracteres e invariantes de nós, enlaces e 3-manifolds. | Adequado a invariantes e conexões geométricas. |
| In Dae Jong | Kindai University, Knot Theory Laboratory | Teoria dos nós e topologia de baixa dimensão; relação entre invariantes algébricos e geometria. | Correspondência com invariantes e cirurgia. |
| Ilya Kofman | CUNY College of Staten Island | Teoria dos nós e topologia geométrica; invariantes quânticos e geometria de complementos. | Mais adequado à parte de nós/invariantes do que à torção de Whitehead. |

Sugestão, não decisão: combinar um especialista em nós/invariantes (Jong ou Kofman), um em 3-manifolds/cirurgia (Purcell ou Luecke) e um em topologia algébrica/torção. A lista ainda não inclui candidato claramente especializado em torção de Whitehead e homotopia simples; essa lacuna deve ser pesquisada antes de fechar a seleção. Não convidar todos simultaneamente.

### 1.2 Modelo de convite — português

**Assunto:** Consulta sobre disponibilidade para avaliação independente de manuscrito em teoria dos nós

Prezado(a) Professor(a) [Sobrenome],

Estou preparando uma monografia provisoriamente intitulada *Nós e Enlaces: Fundamentos Topológicos, Invariantes Clássicos e Torção de Whitehead* (Volume I). O texto percorre fundamentos geométricos e diagramáticos da teoria dos nós, invariantes clássicos, cirurgias e espaços lens, chegando a cálculos de torção de Reidemeister e Whitehead.

Gostaria de consultar sua disponibilidade e interesse em realizar uma avaliação matemática independente, com atenção especial a [área/capítulos]. O texto distingue resultados estabelecidos, verificações computacionais, modelos auxiliares e questões abertas. A identificação da colagem geométrica original C15 e a questão de Wh(C15) permanecem explicitamente em aberto.

Nenhum manuscrito está sendo enviado com esta consulta. Caso tenha interesse, podemos combinar previamente escopo, prazo e condições. A amostra será encaminhada somente após sua concordância e autorização do autor.

Atenciosamente,  
Leandro Sabino dos Santos

### 1.3 Model invitation — English

**Subject:** Availability inquiry — independent review of a knot theory monograph

Dear Professor [Surname],

I am preparing a research-oriented monograph provisionally entitled *Knots and Links: Topological Foundations, Classical Invariants, and Whitehead Torsion* (Volume I). It develops the geometric and diagrammatic foundations of knot theory, classical invariants, Dehn surgery and lens spaces, and selected calculations involving Reidemeister and Whitehead torsion.

I am writing to ask whether you might be available and interested in providing an independent mathematical assessment, particularly of [relevant topics/chapters]. The manuscript distinguishes established results, computational verification, auxiliary models, and open questions. The identification of the original geometric C15 gluing and the question of Wh(C15) remain open.

No manuscript is being sent with this inquiry. If you are interested, I would be glad to discuss the proposed scope, schedule, and conditions before sharing a sample. No material will be sent without the author's approval.

Sincerely,  
Leandro Sabino dos Santos

**Estado:** modelos prontos; nenhum convite enviado. Aprovação específica necessária para destinatário, escopo, versão e envio.

## 2. Capa e contracapa

### 2.1 Direções visuais

Protótipo vetorial editável: [capa clara matemática](cover-approved-light.svg) e [contracapa](back-cover-approved-light.svg); construção reproduzível em `scripts/cover_trefoil_T23.py`. Alt text e descrição estão incorporados no SVG. A imagem gerada na sessão serviu como referência visual; o SVG é o artefato versionado para revisão.

- **Conceito A — marinho/cobre:** fundo azul-marinho, tipografia serifada em marfim, filetes em cobre e enlace estilizado. Direção sóbria e tradicional.
- **Conceito B — marfim/azul-petróleo:** fundo claro, tipografia azul-marinho, linhas geométricas em teal e enlace sobre superfície toroidal. Direção contemporânea.

**Auditoria visual preliminar:** A é legível em miniatura, tem hierarquia título/subtítulo/autoria clara e contraste adequado: **APROVADO como direção conceitual**. B comunica 3-manifolds, mas a malha toroidal pode sugerir geometria específica: **CORRIGIR** simplificando a malha e revisando o motivo de enlace. Nenhum dos dois é capa de produção aprovada.

Pendências de produção: formato de corte, lombada, sangria, código de barras, prova CMYK, fontes incorporadas, direitos de imagens, versão vetorial e revisão de cruzamentos sobre/baixo. É necessária arte completa frente/lombada/quarta capa e inspeção em tamanho real e miniatura.

### 2.2 Contracapa — português

**Nós e Enlaces: Fundamentos Topológicos, Invariantes Clássicos e Torção de Whitehead**

Como a geometria de um nó pode ser traduzida em informação algébrica — e quais são os limites dessa tradução?

Este volume conduz o leitor dos diagramas, movimentos de Reidemeister e superfícies de Seifert aos invariantes clássicos, grupos de nós, cirurgias de Dehn e espaços lens. Na sequência, desenvolve ferramentas de homotopia simples e cálculos selecionados de torção de Reidemeister e de Whitehead.

A exposição combina construções geométricas, apresentações de grupos, complexos celulares e verificações computacionais exatas. Distingue teoremas gerais, resultados sob hipóteses específicas e evidências obtidas por busca finita. O caso C15 é apresentado com ressalvas explícitas: os modelos algébricos auxiliares não são identificados com a colagem geométrica original, e a questão de Wh(C15) permanece aberta.

Destinado a estudantes avançados, pesquisadores em início de carreira e leitores de topologia interessados nas conexões entre teoria dos nós, 3-variedades e torção algébrica.

### 2.3 Back-cover copy — English

**Knots and Links: Topological Foundations, Classical Invariants, and Whitehead Torsion**

How can the geometry of a knot be translated into algebraic information—and where are the limits of that translation?

This volume takes the reader from diagrams, Reidemeister moves, and Seifert surfaces to classical invariants, knot groups, Dehn surgery, and lens spaces. It then develops tools from simple homotopy theory and selected calculations involving Reidemeister and Whitehead torsion.

The exposition combines geometric constructions, group presentations, cellular complexes, and exact computational checks. It distinguishes general theorems from results valid under specific hypotheses and evidence obtained through finite searches. The C15 case is treated with explicit qualifications: the auxiliary algebraic models are not identified with the original geometric gluing, and the question of Wh(C15) remains open.

Written for advanced students, early-career researchers, and readers interested in the connections between knot theory, 3-manifolds, and algebraic torsion.

**Estado:** textos preparados para decisão; requerem leitura crítica, limite de caracteres segundo as instruções vigentes do selo e aprovação do autor.

## 3. Direitos autorais e acesso aberto

| Opção | Direitos/licença | Acesso/custos | O que verificar |
|---|---|---|---|
| Springer Nature — tradicional | Contrato específico determina direitos; não presumir cessão, exclusividade ou reutilização. | Acesso comercial conforme selo e formato. | Direitos retidos, versões para depósito, embargo, royalties, tradução, território, figuras e reversão. |
| Springer Nature — Gold OA | Política oficial informa licenças Creative Commons e retenção de copyright pelo autor em livros/capítulos OA; direitos concedidos dependem da licença e contrato. | Pode haver book/chapter processing charge; cobertura por financiador/instituição deve ser confirmada. | Escolher licença, conferir BPC, financiamento, materiais de terceiros e contrato OA. |
| AMS — a consultar | Termos atuais para monografias não foram confirmados nesta consulta. Não inferir regras de periódicos para livros. | Disponibilidade, custo e modelo OA não verificados. | Solicitar por escrito opções de acesso, direitos retidos, licença, preço, permissões e depósito. |
| Tradicional com autoarquivo autorizado | Depende da versão e das permissões contratuais; PDF final não é automaticamente liberado. | Pode ampliar acesso conforme versão e embargo. | Versão permitida, repositório, embargo, metadados e direitos de terceiros. |

Fontes Springer Nature: [políticas OA para livros](https://www.springernature.com/gp/open-science/policies/book-policies); [publicação de livro OA](https://www.springernature.com/gp/open-science/journals-books/books/publish); [formulário de proposta](https://media.springer.com/full/springer-instructions-for-authors-assets/pdf/SN_BPF_EN.pdf). O formulário localizado pede consideração exclusiva e campos de autor, público, descrição, mercado e dados do livro; confirmar a versão vigente antes de qualquer envio.

AMS: páginas oficiais ams.org não foram recuperadas nesta consulta por bloqueio automatizado. O material institucional AMS sobre princípios gerais de OA não estabelece termos atuais de contrato para monografias. Logo, condições AMS permanecem **não verificadas**.

**Recomendação para decisão, não decisão tomada:** não escolher OA/tradicional até obter proposta/termos concretos, custo total por escrito, minuta contratual, confirmação de financiamento e auditoria de direitos de terceiros. Licenças CC BY/MIT existentes no repositório não liberam automaticamente materiais de terceiros nem substituem contrato editorial.

## 4. Pacote pronto para o “pode enviar”

### 4.1 Checklist

- [x] Proposta em inglês em proposal-en.md (rascunho; precisa de aprovação final e revisão factual).
- [x] Mapa dos capítulos 1–43.
- [x] PDF de prova build 337, 219 páginas.
- [x] Fontes LaTeX e bibliografia no repositório.
- [x] Inventário visual 43/43; não equivale a PDF/UA.
- [x] Contracapa PT/EN e convites PT/EN preparados neste dossiê.
- [x] Ressalvas científicas explícitas: C15 geométrico e Wh(C15) em aberto; AH.854 não homologada.
- [ ] PDF/UA: PDF indica Tagged: no.
- [ ] Auditoria de acessibilidade: ordem de leitura, estrutura de títulos, alt text, tabelas, links, idioma, marcadores e teste com leitor de tela.
- [ ] Revisão matemática externa concluída e incorporada.
- [ ] Revisão editorial e revisão linguística EN final.
- [ ] Amostra final: proposta capítulos 1–4 e um capítulo avançado representativo; não declarar final antes de revisão externa.
- [ ] Contagem definitiva de palavras/páginas e formato de produção.
- [ ] Permissões de figuras, tabelas e materiais de terceiros.
- [ ] Direitos de tradução/edição portuguesa.
- [ ] Capa, lombada e quarta capa vetoriais, com prova CMYK e aprovação.
- [ ] ORCID, e-mail de correspondência, afiliação/endereço e biografia curta aprovados pelo autor.
- [ ] CV curto do autor; não inventar credenciais ou vínculos.
- [ ] Declarações de conflitos, financiamento, ética e permissões conforme o formulário real.
- [ ] Escolha de editora/selo, modelo de direitos, licença e OA.
- [ ] Conferência do formulário e anexos vigentes.
- [ ] Aprovação individual do autor para cada item e autorização expressa de envio.

### 4.2 Metadados provisórios

- Title: Knots and Links
- Subtitle: Topological Foundations, Classical Invariants, and Whitehead Torsion
- Author: Leandro Sabino dos Santos
- Volume: I
- Language: English (proposta principal); Portuguese companion edition (provisória)
- Subject: Knot theory; geometric topology; 3-manifolds; classical invariants; simple homotopy theory; Reidemeister and Whitehead torsion
- Type: scholarly monograph / textbook-style exposition
- Extent: 219-page proof PDF (build 337; provisional)
- Status: manuscript in preparation; not submitted

Não preencher sem autorização: e-mail, endereço, afiliação, ORCID, preço, BPC, data de publicação, extensão final, tiragem, direitos, licença, financiamento ou declaração de exclusividade.

## 5. Registro de decisões do autor

| Decisão | Opções | Estado |
|---|---|---|
| Revisores | Lista e convites PT/EN | Aguardando escolha e verificação de conflitos |
| Capa | A marinho/cobre; B marfim/teal | Aguardando escolha e arte final |
| Contracapa | Textos PT/EN | Aguardando aprovação |
| Direitos | Tradicional, Gold OA, AMS a consultar, autoarquivo conforme contrato | Aguardando termos concretos |
| Editora | Springer Nature / AMS | Aguardando decisão |
| Amostra | Capítulos 1–4 + capítulo avançado | Aguardando revisão e seleção |
| Submissão | Pacote checklistado | **NÃO SUBMETER** |

## 6. Fontes públicas dos perfis

- Jessica Purcell, Monash: https://www.monash.edu/topology
- John Luecke, UT Austin: https://math.utexas.edu/directory/john-luecke
- Hans U. Boden, McMaster: https://math.mcmaster.ca/research/geometry-topology/
- In Dae Jong, Kindai: https://www.kindai.ac.jp/science-engineering/english/education/teachers/detail/01_dae_jong_in.html
- Ilya Kofman, CUNY CSI: https://www.math.csi.cuny.edu/People/faculty/Kofman-Ilya.html

---
AH.854 não homologada. A colagem geométrica original C15 e Wh(C15) permanecem em aberto. Nenhuma conclusão de inexistência ou minimalidade. **NÃO SUBMETER.**
## 7. Complemento — especialista em Whitehead torsion / K-theory

### Wolfgang Lück — candidato prioritário para o eixo algébrico
- **Afiliação oficial:** Mathematisches Institut, Universität Bonn; professor emérito/aposentado. Perfil institucional: https://www.math.uni-bonn.de/people/lueck/index.html
- **Justificativa:** sua lista institucional de publicações inclui trabalhos sobre K-theory de anéis de grupo, Whitehead groups, torsion e aplicações a 3-manifolds, incluindo “L²-torsion and 3-manifolds” e “The L²-Alexander torsion of 3-manifolds”. A página de orientação lista teses sobre Whitehead torsion, surgery on manifolds e classificação de lens spaces.
- **Disponibilidade:** a própria página declara aposentadoria e redução de relatórios/avaliações; disponibilidade incerta, potencialmente baixa.
- **Conflitos potenciais:** verificar coautorias, orientação, colaboração, vínculos institucionais, avaliação anterior do manuscrito e sobreposição direta de pesquisa. Nenhum conflito específico foi identificado nas fontes consultadas; isso não comprova ausência de conflito.

### Stefan Schwede — candidato complementar em K-theory/homotopia
- **Afiliação oficial:** Professor, Mathematisches Institut, Universität Bonn. Perfil: https://www.math.uni-bonn.de/people/schwede/index.html
- **Justificativa:** publicações em K-theory algébrica global e homotopia estável; integra o Bonn Topology Group, cujo escopo inclui K- e L-theory algébricas.
- **Limite:** as fontes consultadas não demonstram especialização direta em Whitehead torsion de 3-manifolds. Considerar apenas para fundamentos de K-theory/homotopia, não como único revisor do capítulo avançado.
- **Conflitos potenciais:** verificar coautorias, relações institucionais, orientação e projetos sobrepostos. Nenhum conflito concreto foi identificado publicamente.

### Andrew Ranicki — referência bibliográfica, não candidato
A página memorial institucional registra seu falecimento em 21/02/2018. Não é elegível para convite. Suas obras são referências relevantes para identificar a literatura e especialistas vivos.

**Composição sugerida, não decisão:** Lück para Whitehead/K-theory (sujeito à disponibilidade), um especialista em nós/3-manifolds da lista anterior e um revisor de exposição. Schwede poderia avaliar escopo limitado de K-theory/homotopia. Nenhum convite foi enviado.

## 8. Complemento — AMS: identificação correta e verificação de política editorial

**Desambiguação:** AMS aqui significa American Mathematical Society, não American Meteorological Society. Páginas ametsoc.org consultadas anteriormente não se aplicam a este livro e foram excluídas.

### O que foi efetivamente consultado
1. Página oficial AMS | MAA Press, hospedada pela Mathematical Association of America: https://maa.org/maa-press/ (consulta em 02/01/2027). Declara que MAA Press se associou à AMS em 2017 e que a operação conjunta publica textbooks, monographs e outros livros. Descreve uma via de proposta por formulário para conversar com acquisitions editor e informa que autores com manuscrito pronto podem baixar um submission form DOCX com requisitos.
2. A página identifica Thomas Sharland como acquisitions editor e informa o contato institucional tjs@ams.org. O contato não foi utilizado.
3. A página diz que pedidos de permissão para conteúdo de livros AMS | MAA Press são normalmente tratados pelo Copyright Clearance Center.
4. Acesso automatizado a ams.org e ams.org/publications/books foi bloqueado por robots.txt. Portanto, não foi possível examinar o conteúdo integral das páginas AMS de livros.
5. Foi encontrado um acordo antigo de transferência de copyright da MAA relativo a artigos de periódico. Foi excluído como fundamento para contrato de monografia, pois seu escopo declarado é periódico.

### O que se pode afirmar
- Existe uma via pública de proposta de livros AMS | MAA Press, com formulário inicial e submission form para manuscrito completo.
- O programa inclui monografias; a adequação deste título a uma série específica ainda não foi decidida.
- A página pública encaminha permissões de conteúdo da Press ao Copyright Clearance Center.

### O que permanece sem confirmação
- Minuta atual de contrato para monografia e cláusulas de cessão/licença.
- Direitos retidos pelo autor; reutilização em cursos, repositórios, página pessoal e edição portuguesa.
- Política de autoarquivo para versão submetida, aceita e publicada.
- Disponibilidade de Gold OA/licenças CC para monografias e custos.
- Custos de produção, impressão, figuras coloridas, indexação e subsídios.
- Exclusividade/consideração simultânea e em qual etapa se aplica.
- Requisitos completos do submission form DOCX e anexos.
- Prazo, revisão por pares e condições de retirada.

**Conclusão AMS:** a fonte institucional confirma a existência de uma via de proposta AMS | MAA Press, mas não basta para fechar direitos ou OA. Antes de decidir, será necessário obter e ler o formulário atual, solicitar minuta contratual e obter resposta escrita sobre OA, autoarquivo, custos e direitos. Nada foi solicitado ou enviado.

Fontes: https://maa.org/maa-press/ ; https://maa.org/policies-and-procedures/ (políticas gerais da MAA, não substituem contrato de livro). O acordo antigo de copyright de periódico foi excluído como base de decisão para monografia.

## 9. Amostra selecionada — revisão editorial EN/PT preliminar

### Seleção proposta
- Capítulo 1 — Program and Mathematical Method / Programa e método matemático.
- Capítulo 2 — Case Study: Projections Between Adjacent Normal Planes / Estudo de caso: projeções entre planos normais adjacentes.
- Capítulo 3 — The Reidemeister Theorem: Proof and Audit / Teorema de Reidemeister: demonstração, mecanismos locais e auditoria.
- Capítulo 4 — Reidemeister Moves: Local Models, Conventions, and Consequences / Movimentos de Reidemeister: modelos locais, convenções e consequências.
- Capítulo avançado 38 — A Reproducible Method for Reidemeister and Whitehead Torsion / Método reprodutível para torção de Reidemeister e Whitehead.

O capítulo 38 foi escolhido por representar o eixo algébrico avançado e distinguir avaliação de torção de Reidemeister por representação da classe integral em Wh(pi).

### Resultado da leitura de fontes
| Capítulo | Achado | Ação necessária para amostra final |
|---|---|---|
| 1 | O inglês preserva as distinções nó/enlace, suave/PL e níveis epistemológicos. A abertura é clara. | Revisão de estilo; uniformizar ambient isotopy, tame e rótulos epistemológicos; confirmar referências. |
| 2 | É estudo de caso local computacional, não teorema geral; escopo está declarado no cabeçalho. | Conferir frações/matrizes com AH.7.722; revisar normal plane, normal fibre e convenções de orientação; inserir nota de escopo. |
| 3 | Enunciado delimita enlaces tame, suaves ou PL, compactos e sem bordo; separa necessidade/suficiência e exclui embeddings wild. | Parecer matemático independente sobre general position, transversalidade e passagem de isotopia ambiente a sequência finita de movimentos. |
| 4 | Texto usa overpassing/underpassing e distingue equivalência diagramática de isotopia ambiente. | Conferir figuras, legendas PT/EN, alt text e referências cruzadas no PDF; padronizar crossing versus crossing number. |
| 38 | Distingue torção de Reidemeister por coeficientes locais de classe integral em Wh(pi); não infere equivalência homotópica de um chain map isolado. | Revisor de Whitehead torsion/K-theory; conferir mapping cone, bases celulares, unidades, sinais e dependências dos verificadores. |

### Inventário EN/PT
As fontes EN LaTeX dos capítulos 1–4 e 38 foram localizadas. Capítulos 1, 2 e 4 declaram ser working translations/drafts, não versões independentes aprovadas. O capítulo 3 requer revisão matemática externa. O capítulo 38 é síntese editorial de trabalho.

As fontes PT 01, 02, 03, 04 e 38 foram localizadas. O original PT do capítulo 2 é um estudo de caso AH.7.722, não tradução literal do capítulo de livro; comparar proposição por proposição. O capítulo 38 PT também se declara síntese editorial de trabalho.

Pendências: revisão linha a linha bilíngue; revisar terminologia diagram crossing count versus minimum crossing number; uniformizar overpassing branch/underpassing branch; conferir citações BibTeX e direitos de figuras; confirmar sumário, paginação e qualidade das figuras no PDF da amostra. A seleção é recomendada, mas **NÃO É AMOSTRA FINAL**.

## 10. Capa completa — dimensões e produção (provisórias)

### Formatos de estudo, não especificações de editora
- Formato A: 7 × 10 in (177,8 × 254 mm), hipótese para monografia de consulta.
- Formato B: 6,75 × 9,75 in (171,45 × 247,65 mm), hipótese compacta.
A escolha depende do catálogo e do template da editora; não são exigências atribuídas à Springer ou AMS.

### Fórmulas para capa aberta
- Largura total = 2 × largura de corte + lombada + 2 × sangria.
- Altura total = altura de corte + 2 × sangria.
- Sangria de protótipo: 3 mm por borda, a confirmar com o fornecedor.
- Área segura de estudo: 8–10 mm das linhas de corte/dobra, sujeita ao template final.
- **Lombada não calculada em milímetros:** depende de número final de páginas, papel/gramatura, encadernação e fórmula oficial da gráfica. As 219 páginas de prova não determinam a lombada final.

### Texto provisório de lombada
KNOTS AND LINKS — VOLUME I — LEANDRO SABINO DOS SANTOS. Orientação e tamanho mínimo só serão definidos após a largura real. Não inserir logotipo de editora antes da escolha.

### Especificação de produção
- PDF/X-4 ou padrão do fornecedor; preservar SVG/PDF vetorial-fonte.
- CMYK com perfil ICC fornecido pela editora/gráfica; não converter para perfil arbitrário.
- Fontes incorporadas ou convertidas conforme especificação e licença.
- Imagens raster a 300 ppi no tamanho final; preferir vetor para nós, malhas e linhas.
- Sangria, marcas de corte e área segura segundo template oficial.
- ISBN/código de barras reservado, não inventar.
- Verificar sobreposição na lombada, legibilidade em miniatura e prova impressa.
- Quarta capa PT/EN em arquivos separados para cada edição.

### Auditoria visual dedicada A/B
| Critério | A — marinho/cobre | B — marfim/teal |
|---|---|---|
| Hierarquia título/subtítulo/autor | APROVADO | APROVADO |
| Contraste/miniatura | APROVADO | APROVADO |
| Coerência acadêmica | APROVADO | APROVADO |
| Precisão matemática do nó | CORRIGIR: redesenhar cruzamentos sobre/baixo inequivocamente | CORRIGIR: simplificar malha e revisar topologia do enlace |
| Quarta capa/lombada | NÃO AUDITADAS: arte final inexistente | NÃO AUDITADAS: arte final inexistente |
| Sangria/CMYK/fontes/impressão | NÃO AUDITADOS | NÃO AUDITADOS |
| Direitos de fontes/elementos | PENDENTE | PENDENTE |

A é a direção preferencial para desenvolvimento, não capa final. B permanece alternativa sujeita a correção. Nenhum conceito está aprovado para impressão ou submissão.

## 11. Fontes oficiais adicionais
- Wolfgang Lück, Universidade de Bonn — perfil, campo de trabalho e aposentadoria: https://www.math.uni-bonn.de/people/lueck/index.html
- Wolfgang Lück — publicações K-theory, Whitehead groups e torsion/3-manifolds: https://www.math.uni-bonn.de/people/lueck/publications.html
- Wolfgang Lück — orientação de trabalhos sobre Whitehead torsion e surgery: https://www.math.uni-bonn.de/people/lueck/lehre.html
- Stefan Schwede, Universidade de Bonn: https://www.math.uni-bonn.de/people/schwede/index.html
- Bonn Topology Group — K- e L-theory algébricas: https://www.math.uni-bonn.de/ag/topo/
- AMS | MAA Press — proposta de livro: https://maa.org/maa-press/
- Andrew Ranicki — página memorial: https://webhomes.maths.ed.ac.uk/~v1ranick/

---
**Estado científico e editorial:** AH.854 não homologada. A colagem geométrica original C15 e Wh(C15) permanecem em aberto. Nenhuma conclusão de inexistência ou minimalidade. **NÃO SUBMETER.**


## 12. Verificação complementar das fontes e publicação do dossiê

Consulta adicional às páginas oficiais em 02/01/2027:
- O perfil atual de Wolfgang Lück confirma campo de trabalho em Topology e K-Theory e declara expressamente sua aposentadoria e redução de avaliações. A lista institucional de publicações registra “The L²-torsion function and the Thurston norm of 3-manifolds” (2019), “The L²-Alexander torsion of 3-manifolds” (2016), “L²-torsion and 3-manifolds” (1994), “Reidemeister torsion and the K-theory of von Neumann algebras” (1991) e “The involution on the equivariant Whitehead group” (1990). A lista de orientação inclui trabalhos intitulados “Whitehead torsion” (2025), “Whitehead torsion and its applications” (2020), “Surgery on manifolds” (2025) e “The knot-theoretic classification of 3-dimensional lens spaces” (2019). Isso reforça a adequação temática; não elimina a incerteza de disponibilidade.
- O perfil de Stefan Schwede lista “Global algebraic K-theory” (Journal of Topology, 2022) e confirma sua posição de professor na Universität Bonn. A pertinência é para K-theory e homotopia; não o reclassificar como especialista comprovado em Whitehead torsion de 3-manifolds.
- A página AMS | MAA Press consultada continua a confirmar formulário de proposta e submission form para livro concluído e remete permissões de conteúdo ao Copyright Clearance Center. Não publica, na página examinada, a minuta contratual ou condições de OA/autoarquivo suficientes para decisão de direitos.

Fontes oficiais atualizadas:
- https://www.math.uni-bonn.de/people/lueck/index.html
- https://www.math.uni-bonn.de/people/lueck/publications.html
- https://www.math.uni-bonn.de/people/lueck/lehre.html
- https://www.math.uni-bonn.de/people/schwede/index.html
- https://maa.org/maa-press/

### Confirmação Pages 5549
- Run: `53318376780`, Pages 5549.
- Commit/HEAD: `4f436fabf33fd0db042ea6ff9a702ef8554d9439`.
- Conclusão: success; artefato `github-pages` ID `18473024356`.
- O artefato foi extraído e a página `livro-volume-I/index.html` inspecionada. Confirmada a presença do link do dossiê, Wolfgang Lück, AMS | MAA Press, build 337, ressalva `NÃO SUBMETER`, status `Tagged: no` e referência ao gerador `scripts/cover_trefoil_T23.py`.
- O artefato corresponde ao HEAD consultado. Essa verificação do artefato não equivale a teste HTTP externo do domínio público.

Nenhum contato foi acionado, nenhum convite foi enviado, nenhuma proposta foi submetida e nenhuma licença/capa foi aprovada para produção.


## Pacote final de decisão e cadastro — estado consolidado (02/01/2027)

### Proposta editorial consolidada (para decisão do autor; não submissão)
- **Obra:** *Teoria dos Nós — Volume I: Fundamentos, invariantes e estruturas algébricas*.
- **Autor:** Leandro Sabino dos Santos.
- **Natureza:** monografia acadêmica em 43 capítulos, de diagramas e movimentos de Reidemeister a invariantes, espaços lens e torções de Reidemeister/Whitehead.
- **Estado:** mestre em LuaLaTeX; amostra EN dos capítulos 1–4 e capítulo avançado 38 aprovada apenas na auditoria visual do artefato build355. Não é ainda amostra final científica/editorial.
- **Ressalvas:** identificação geométrica da colagem integral C15 e classe original em Wh(C15) permanecem em aberto; AH.854 não homologada; sem alegações de inexistência ou minimalidade.
- **Decisão:** não submeter antes da revisão independente, revisão bibliográfica/linguística, validação final da amostra, acessibilidade e decisões contratuais.

### Metadados para eventual cadastro
| Campo | Proposta | Estado |
|---|---|---|
| Título | Teoria dos Nós — Volume I: Fundamentos, invariantes e estruturas algébricas | A aprovar |
| Autor | Leandro Sabino dos Santos | Confirmar forma editorial |
| Idioma principal | Português | Proposto |
| Idioma da amostra | Inglês | Parcial |
| Tipo | Monografia acadêmica | Proposto |
| Área | Matemática; topologia geométrica e algébrica | Proposto |
| Palavras-chave | teoria dos nós; movimentos de Reidemeister; invariantes; espaços lens; torção de Whitehead | Proposta |
| Ano | 2027 | Proposto |
| ISBN / DOI | Não atribuídos | Não inventar |
| Editora / série | Em aberto | Aguardar decisão |
| Direitos / licença | Em aberto | Aguardar contrato |

**Resumo proposto:** Esta monografia desenvolve uma introdução encadeada à teoria dos nós, começando por diagramas, equivalência ambiente e movimentos de Reidemeister, e avançando por invariantes algébricos e topológicos, superfícies de Seifert, grupos de nós, cirurgias em espaços lens e torções de Reidemeister e Whitehead. O texto combina demonstrações, exemplos computacionais exatos e auditorias explícitas do alcance de cada verificação. Resultados estabelecidos, verificações auxiliares, conjecturas e problemas em aberto são distinguidos, com atenção especial aos limites de modelos algébricos auxiliares na questão da colagem integral C15.

### Checklist de cadastro — não executado
- [ ] Aprovar título, subtítulo e forma editorial do autor.
- [ ] Aprovar editora/série e formatos impresso/digital.
- [ ] Obter requisitos oficiais atuais para proposta de monografia.
- [ ] Concluir revisão matemática independente e registrar respostas.
- [ ] Concluir revisão linguística e bibliográfica integral.
- [ ] Aprovar amostra final e versão integral correspondente.
- [ ] Validar PDF final, estrutura de acessibilidade, alt text, fontes e metadados.
- [ ] Definir dimensões, papel, lombada, orçamento e prova de produção.
- [ ] Aprovar capa, contracapa e prova.
- [ ] Decidir direitos, licença, autoarquivo e acesso aberto conforme contrato.
- [ ] Conferir resumo, palavras-chave, sumário, biografia e arquivos exigidos.
- [ ] Somente após autorização explícita, preencher cadastro; nenhum envio automático.

### AH.7.894 — condição local necessária para evitar o contato B/C [4,6]
Seja (u(t)=C_7(t)-C_6(t)) e (F(t)=\det(u(t),B_4(t)-C_6(t))). Para a família (B_4(t)=B_4^{\rm lin}(t)+t(1-t)Q(t)), o determinante é
[
F_Q(t)=F_0(t)+t(1-t)\det(u(t),Q(t)).
]
Se o evento limite ocorre em (t=0), com (F_0(0)=0), então
[
F_Q'(0)=F_0'(0)+\det(u(0),Q(0)).
]
Assim, para afastar a raiz para o lado de sinal desejado \(\sigma\in\{-1,1\}\), é necessário
[
\sigma\big(F_0'(0)+\det(u(0),Q(0))\big)>0.
]
Para (Q=\alpha u+\beta Ju), a componente tangencial não altera o determinante: (\det(u,\alpha u)=0); a normal contribui (\beta\|u\|^2). Logo a condição local torna-se (\sigma(F_0'(0)+\beta\|u(0)\|^2)>0). Isso explica a falha do controle tangencial isolado. Os controles normal e combinado testados também falharam globalmente: o determinante exato ainda teve raiz no intervalo aberto e o classificador confirmou incidência interior B/C [4,6]. A desigualdade de primeira ordem é necessária localmente, não suficiente em todo o intervalo; também é preciso controlar o parâmetro projetivo e todos os demais pares/degenerações. Os resultados atuais não provam obstrução para toda a família de controles polinomiais racionais; apenas rejeitam os controles executados. O próximo passo legítimo é resolver as desigualdades de sinal e incidência como restrições semialgébricas em (Q(0)), depois certificar globalmente por isolamento exato de raízes.

