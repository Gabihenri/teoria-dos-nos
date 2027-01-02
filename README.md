

**AH.7.856 — correção do predicado (02/01/2027):** CI `53231667434` passou com 108 instantes algébricos, 4 instantes com incidência finita, 8 registros de incidência e 4 pontos geométricos únicos. O resultado antigo de 5/10/5 foi preservado como histórico da supercontagem, não como estado vigente. AH.889/AH.890 foram atualizadas no commit `d819381`; novas CIs pendentes. A divergência entre AH.856 e AH.847 continua sem reconciliação. AH.854 não homologada.\n\n**AH.7.886 (02/01/2027):** CI `53229141457` passou. A contagem de cruzamentos projetados é um por par A–B, A–C e B–C em todas as 217 células abertas do filme PL, com 108 instantes algébricos e cinco passagens por vértices classificadas sem mudança de cruzamento. Isso resolve a ambiguidade dos indicadores por segmento, mas não homologa a AH.854: coerência over/under e isotopia ambiente permanecem gates separados. Ver [AH.7.886](diario_de_pesquisa/etapa-583cz3ah7-886-tn-v-008-censo-exato-cruzamentos-interfios-2027-01-02.md).


## Nova prioridade visual do Volume I — 02/01/2027

O Capítulo 4 recebeu o padrão visual científico e a auditoria final foi concluída: **8/8 objetos aprovados quanto à composição visual** nas CIs 53227944809 e 53228262574. A referência da Figura 4.2 foi corrigida e conferida no PDF final de 16 páginas; o Lema 4.1 não se divide mais entre páginas. A classificação provisória CORRIGIR foi preservada como histórico na auditoria dedicada, mas não representa o estado atual. Permanecem pendentes revisão matemática independente, tradução integral/revisão linguística, PDF/UA e acessibilidade semântica (Tagged: no). AH.854 não homologada; identificação original da colagem C15 e classe em Wh(C15) permanecem em aberto.
**Atualização AH.7.454-C15 (31/12/2026):** as três extensões sem torção da etapa anterior foram provadas dois a dois não isomorfas, por índices integrais de holonomia 1, 2 e 6. Isso distingue os grupos abstratos e as variedades planas correspondentes, sem estabelecer relação com L(15,1). Verificador: verificadores/ah7454_c15_bieberbach_distinction.py.

**Atualização AH.7.453-C15 (31/12/2026):** exatamente três das 16 classes de extensão de H² são livres de torção e definem grupos de Bieberbach de dimensão quatro, com holonomia efetiva C₂. Isso realiza variedades planas, não autoequivalências de L(15,1). Verificador: verificadores/ah7453_c15_extension_torsion.py.

**Atualização AH.7.452-C15 (31/12/2026):** as quatro classes de H²(G,Wh(C₁₅)) foram representadas por extensões abstratas explícitas de G por Wh(C₁₅). Isso não demonstra realização por variedades ou autoequivalências lens. Verificador: verificadores/ah7452_c15_h2_extensions.py.

**Atualização AH.7.451-C15 (31/12/2026):** para a ação do grupo G={1,4,11,14} em Wh(C₁₅), foram calculados H⁰≅Z², H¹≅Z/2, H²≅(Z/2)⁴ e coinvariantes Z²⊕Z/2. A realização geométrica das classes de H² permanece aberta. Verificador: verificadores/ah7451_c15_whitehead_cohomology.py.

**Atualização AH.7.450-C15 (31/12/2026):** calcula-se H¹(G,Wh(C₁₅))≅Z/2 para G={1,4,11,14}. O cociclo geométrico v=(0,−2,0,3) é um cobordo integral, pois v=(I−M₄)(0,−1,0,0); isso não anula a torção individual. Verificador: verificadores/ah7450_c15_whitehead_h1.py.

**Atualização AH.7.449-C15 (31/12/2026):** a ação de t↦t⁴ na base integral de Wh(C₁₅) tem matriz M₄=[[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,3,0,1]], com M₄²=I e M₄τ₄=−τ₄. A fórmula de cociclo da torção foi verificada nos 16 pares do grupo {1,4,11,14}. Verificador: verificadores/ah7449_c15_whitehead_automorphism_cocycle.py.

**Atualização AH.7.446-C15 (31/12/2026):** foi construída uma base integral explícita (V₁,V₂,V₃,V₄) de Wh(C₁₅), com quatro unidades de Z[C₁₅] e seus inversos verificados. A unidade residual satisfaz U₄=V₂²V₄⁻³; logo [F₃⁽⁴⁾]=(0,2,0,−3) e o inverso tem coordenadas (0,−2,0,3). A comparação dos demais multiplicadores e a interpretação geométrica continuam abertas. Verificador: verificadores/ah7446_c15_whitehead_integral_basis.py.

**Atualização AH.7.445-C15 (31/12/2026):** na base real corrigida (ξ₂,ξ₄,u₅), a enumeração de 460800 alvos determina o reticulado ajustado por raízes: geradores (2,0,−2), (0,1,4), (0,0,8), índice 16. Os três geradores têm levantamentos unitários explícitos; o reticulado da família antiga AH.7.441 tem índice 2 nesta rede. A direção não real λ foi incorporada à análise de pullback na AH.7.446-C15, que também determinou as coordenadas integrais em Wh(C₁₅).

**Atualização AH.7.443–444-C15 (31/12/2026):** a base integral das unidades reais é (ξ₂,ξ₄,u₅), e a família antiga (η₂,η₄,u₅) tem índice 4. A fronteira externa foi determinada: im(Δ)=F₃××⟨y⟩, ordem 80; im(∂)≅C₂. A classe de colagem [P_(1,1−x)]−[R] é não nula em K₀(R). A classe residual em Wh(C₁₅) é não trivial e de ordem infinita; suas coordenadas integrais foram determinadas na AH.7.446-C15. A comparação completa dos multiplicadores foi concluída na AH.7.447-C15 e interpretada topologicamente na AH.7.448-C15. Verificadores: verificadores/ah7443_c15_corrected_real_unit_basis.py e verificadores/ah7444_c15_full_k1b_image.py.

# Nós, enlaces e estruturas combinatório-algébricas: fundamentos topológicos e auditoria computacional de uma construção associada aos Borromeanos

**Autor:** Leandro Sabino dos Santos  
**Título adotado em:** 16/12/2026  
**Status:** estudo em andamento

## Objetivo

Construir um estudo matemático rigoroso de teoria dos nós, começando pela linguagem geométrica e topológica, avançando para invariantes clássicos e, somente após consolidar os fundamentos e examinar a literatura, selecionar e desenvolver problemas de pesquisa.

Este repositório documenta definições, resultados, demonstrações, experimentos computacionais e questões em aberto. Não há, nesta etapa, alegação de originalidade, prioridade ou resultado inédito. A bibliografia é preliminar e será ampliada e auditada ao longo do estudo.

## Linhas de pesquisa

- **Fundamentos e invariantes:** nós, enlaces, isotopia ambiente, diagramas regulares e movimentos de Reidemeister.
- **Geometria de diagramas:** otimização da transversalidade angular em diagramas poligonais que representam um tipo de nó fixado. É uma linha geométrica complementar, não um invariante topológico.
- **Dinâmica topológica de fios e emaranhamentos:** estabilidade topológica e geométrica sob perturbações; distinção entre fios fechados, arcos abertos e tangles; relação entre diagramas projetados e configurações espaciais. A Teoria dos Nós é o núcleo matemático; modelos físicos são motivação e fonte de exemplos.

## Mapa de navegação

- [Livro — Volume I: proposta, capítulos 1–43, checklist e inventário visual](docs/livro-volume-I/index.md) — frente editorial prioritária; Capítulo 33 registra uma isotopia ambiente explícita para o modelo normal-form de Reidemeister III, sem afirmar ainda correspondência exata com o SVG. Dossiê inicial CI 53157504247 é registro histórico; a homologação mais recente anterior à reconciliação foi CI 53183453388 / Pages 53183453340; auditoria editorial dos capítulos 1–6 registrada; figuras vetoriais de trabalho dos movimentos I, II e III (TN-V-006, TN-V-007 e TN-V-008) adicionadas; RII recebeu correção visual homologada (CI 53165073515; Pages 53165073540); a URL pública não pôde ser aberta por esta sessão para inspeção visual independente. A figura RIII foi adicionada e as três aguardam revisão matemática independente.

- [Registro da decisão de título](diario_de_pesquisa/decisao-titulo-estudo-2026-12-16.md) — Opção E escolhida pelo autor em 16/12/2026; o nome do repositório e do chat permanece inalterado.
- [Propostas de nome para o estudo](diario_de_pesquisa/propostas-de-nome-do-estudo-2026-12-16.md) — histórico das opções consideradas.
- [Marco de síntese](diario_de_pesquisa/sintese-geral-estado-literatura-conjecturas-e-fechamento-2026-12-16.md) — estado da pesquisa, literatura, conjecturas e critério de parada.

- [Índice-mestre](indice-mestre.md) — organização geral e percurso de estudo.
- [Fundamentos](fundamentos/README.md) — nós, enlaces, diagramas e movimentos de Reidemeister.
- [Bibliografia](bibliografia/README.md) — referências preliminares e critérios de leitura.
- [Diário de pesquisa](diario_de_pesquisa/README.md) — histórico datado das decisões e avanços.
- [Problemas abertos](problemas_abertos/README.md) — questões candidatas, sem compromisso de originalidade.
- [Simulações](simulacoes/README.md) — experimentos e visualizações computacionais.
- [Verificadores](verificadores/README.md) — rotinas para checagem simbólica, combinatória e computacional.

## Princípios de trabalho

1. Definir com precisão os objetos, convenções e hipóteses.
2. Distinguir conjecturas, evidências computacionais, lemas e teoremas demonstrados.
3. Registrar fontes e verificar a literatura antes de qualquer alegação de novidade.
4. Preservar exemplos, contraexemplos, código e resultados reproduzíveis.
5. Não apresentar simulação como prova.
6. Manter separados os registros desta pesquisa e o repositório independente de trajetórias poligonais; referências cruzadas não transferem resultados nem autorizam alterações naquele projeto.

## Licenciamento

Textos, diagramas e tabelas são disponibilizados sob [CC BY 4.0](LICENSE-CC-BY-4.0). Códigos-fonte e verificadores são disponibilizados sob [MIT](LICENSE-MIT).


## Estado atual e estrutura editorial (31/12/2026)

A publicação acompanha o repositório científico e organiza uma possível obra em capítulos numerados e encadeados. Os capítulos 1–29 constituem a sequência editorial inicial; o capítulo 30 desenvolve a colagem integral de Z[C15], a torção e a distinção entre homotopia e simplicidade; o capítulo 31 inicia a generalização aritmética das órbitas de multiplicadores em ordens ímpares. Os documentos de fundamentals/ e fundamentos/ permanecem como corpus técnico, não como substitutos dos capítulos.

- [Publicação científica](https://gabihenri.github.io/teoria-dos-nos/) — versão pública; cada capítulo sintetiza os registros técnicos e explicita limites.
- [Capítulo 30 — Colagem integral e fronteira externa em C15](docs/pesquisa/30-colagem-integral-fronteira-c15.md).
- [Capítulo 31 — Órbitas aritméticas dos multiplicadores em ordens ímpares](docs/pesquisa/31-orbitas-aritmeticas-multiplicadores-ordem-impar.md).
- [Capítulo 32 — Torção de Whitehead das autoequivalências de L(21,1)](docs/pesquisa/32-torcao-whitehead-autoequivalencias-lens-c21.md).
- [Índice-mestre](indice-mestre.md) — sumário técnico global e mapa dos registros.
- [Caderno narrativo](diario_de_pesquisa/caderno-narrativo-da-investigacao-teoria-dos-nos-2026-12-17.md) — memória histórica e metodológica, sem substituir demonstrações.

**Estado técnico auditado (31/12/2026):** AH.7.432 prova que a classe residual de F₃^(4) para o representante a=4 é não trivial e de ordem infinita em Wh(C₁₅); AH.7.433 determina o posto 4. AH.7.443-C15 fixa a base integral das unidades reais (ξ₂,ξ₄,u₅), e AH.7.444-C15 determina a imagem externa e a fronteira de Milnor. AH.7.446-C15 constrói uma base integral (V₁,V₂,V₃,V₄) de Wh(C₁₅) e dá [F₃^(4)]=(0,2,0,−3), [F₃^(4)]⁻¹=(0,−2,0,3). AH.7.447-C15 compara os quatro multiplicadores admissíveis: τ₁=τ₁₄=0 e τ₄=τ₁₁=(0,−2,0,3). AH.7.448-C15 interpreta o resultado: {1,14} contém homeomorfismos e é simples; {4,11} não contém homeomorfismos e suas equivalências são não simples. A análise é específica das autoaplicações de grau +1 de L(15,1); não há alegação de originalidade ou prioridade.


**Nota histórica C15 — AH.7.442:** a conclusão ali era parcial. Foi superada pelas AH.7.444 (imagem externa completa e fronteira), AH.7.446 (base integral de Wh(C₁₅)) e AH.7.447–448 (comparação e interpretação topológica das torções).


**Nota histórica AH.7.445-C15:** a classificação inicial do subreticulado par foi completada pela AH.7.445-C15 (reticulado completo na base real corrigida, índice 16); a base global de Whitehead foi então concluída na AH.7.446-C15.


**Atualização AH.7.447-C15 (31/12/2026):** comparação das quatro autoaplicações de grau +1 de L(15,1): τ₁=τ₁₄=0 e τ₄=τ₁₁=(0,−2,0,3) na base integral de Wh(C₁₅). As órbitas {1,14} e {4,11} têm torções distintas. [Registro AH.7.447-C15](diario_de_pesquisa/etapa-583cz3ah7-447-c15-comparacao-torcoes-multiplicadores-2026-12-31.md).


**Atualização AH.7.448-C15 (31/12/2026):** as quatro classes homotópicas de autoequivalências de grau +1 de L(15;1,1) se agrupam em {1,14} e {4,11}. A classificação por representações permite homeomorfismos somente para a=±1. Assim, a primeira órbita tem torção zero e contém homeomorfismos; a segunda tem torção (0,−2,0,3), é não simples e não contém representante homeomorfismo. Ver [AH.7.448-C15](diario_de_pesquisa/etapa-583cz3ah7-448-c15-significado-topologico-torcao-homotopia-simplicidade-2026-12-31.md).


**Atualização AH.7.449 (31/12/2026):** para todo n ímpar maior que 1, a congruência a²≡1 (mod n) tem 2^ω(n) soluções e 2^(ω(n)−1) órbitas sob a↔−a. Trata-se de um teorema aritmético; não implica que as órbitas sejam distinguidas por torção de Whitehead. O próximo caso composto proposto para análise topológica é n=21. Exposição: [capítulo 31](docs/pesquisa/31-orbitas-aritmeticas-multiplicadores-ordem-impar.md) e [registro AH.7.449](diario_de_pesquisa/etapa-583cz3ah7-449-orbitas-aritmeticas-multiplicadores-ordem-impar-2026-12-31.md).


**Atualização AH.7.450-C21 (31/12/2026):** no caso L(21,1), as órbitas de multiplicadores {1,20} e {8,13} têm torções distintas. A primeira tem torção zero; a segunda tem torção [F₃]⁻¹, não nula e de ordem infinita em Wh(C₂₁), com F₃=(1+t+…+t⁷)²−3N. Foi construído inverso integral explícito e verificado det(M_F₃)=1. Ainda não há base integral de Wh(C₂₁). Ver [capítulo 32](docs/pesquisa/32-torcao-whitehead-autoequivalencias-lens-c21.md) e [registro AH.7.450](diario_de_pesquisa/etapa-583cz3ah7-450-c21-comparacao-torcoes-2026-12-31.md).
**AH.7.455-C15 (31/12/2026):** as três variedades planas compactas são orientáveis, têm números de Betti (1,2,2,2,1) e característica de Euler zero. A homologia integral foi determinada por dualidade de Poincaré e UCT; os produtos cup ainda não foram calculados. Verificador: verificadores/ah7455_c15_flat_manifold_topology.py.

**AH.7.456-C15 (31/12/2026):** o anel de cohomologia racional das três variedades planas é Λ_Q(x,y) ⊗ Q[z]/(z²), com graus 1,1,2. Os três anéis racionais são isomorfos; o anel integral completo permanece em aberto. Verificador: verificadores/ah7456_c15_rational_cohomology_ring.py.

**AH.7.457-C15 (31/12/2026):** as três variedades foram descritas como quocientes livres de T⁴ por involuções afins; a página E2 de Cartan–Leray foi calculada exatamente. Diferenciais e anel integral permanecem em aberto. Verificador: verificadores/ah7457_c15_cartan_leray_e2.py.

**AH.7.458-C15 (31/12/2026):** o diferencial \(d_2^{0,1}\) da sequência de Cartan–Leray foi calculado pelo emparelhamento dos covetores invariantes com o vetor de extensão \(a_i\) módulo 2. É sobrejetivo nos três exemplos; \(E_3^{2,0}=0\) e \(E_3^{0,1}\cong\mathbb Z^2\), com núcleo de índice dois. Os demais diferenciais e o anel integral permanecem em aberto. Verificador: verificadores/ah7458_c15_transgressao_grau1.py.

**AH.7.459-C15 (31/12/2026):** \(H^3(C_2;\mathbb Z)=0\), portanto o diferencial \(d_2^{1,1}\) da sequência de Cartan–Leray é nulo nos três casos e \(E_3^{1,1}=E_2^{1,1}\). O diferencial \(d_2^{0,2}\) e o anel integral permanecem em aberto. Verificador: verificadores/ah7459_c15_d2_11_zero.py.

**AH.7.460-C15 (31/12/2026):** o diferencial \(d_2^{0,2}\) foi calculado por contração com a classe de extensão afim. Sua imagem é \(\mathbb Z/2\) em \(M_1\), com núcleo de índice dois, e é nulo em \(M_2,M_3\). Diferenciais restantes e o anel integral permanecem em aberto. Verificador: verificadores/ah7460_c15_d2_02_contraction.py.

**AH.7.461-C15 (31/12/2026):** a multiplicatividade dá \(d_2^{2,1}\) sobrejetivo nas três variedades. A auditoria integral encontra \(E_2^{3,1}\cong(\mathbb Z/2)^2\) em \(M_1\) e \(\mathbb Z/2\) em \(M_2,M_3\); portanto \(d_2^{1,2}\) continua em aberto. Verificador: verificadores/ah7461_c15_d2_21_d12.py.

**AH.7.462-C15 (31/12/2026):** \(d_2^{1,2}\) foi calculado por produto cup com a classe de extensão e contração equivariante. É sobrejetivo nas três variedades, logo \(E_3^{3,1}=0\). Verificador: verificadores/ah7462_c15_d2_12_contraction.py.

**AH.7.463-C15 (31/12/2026):** \(d_2^{0,3}\) tem imagem \(\mathbb Z/2\) em \(M_1\), com núcleo de índice dois, e é nulo em \(M_2,M_3\). A AH.7.468 calcula também a saída \(d_2^{2,2}\), concluindo \(E_3^{2,2}=0\) nos três modelos. Verificador: verificadores/ah7463_c15_d2_03_contraction.py.

**AH.7.464-C15 (31/12/2026):** o diferencial \(d_2^{1,3}\) é injetivo nos três modelos e \(E_3^{1,3}=0\). A auditoria AH.7.467 corrigiu o termo de destino: \(E_3^{3,2}=0\) nos três modelos após considerar também \(d_2^{3,2}\). Verificador: verificadores/ah7464_c15_d2_13_contraction.py.

**AH.7.465-C15 (31/12/2026):** \(d_2^{0,4}\) tem imagem \(\mathbb Z/2\) nos três modelos e núcleo \(2\mathbb Z\), logo \(E_3^{0,4}\cong\mathbb Z\). A AH.7.468 calcula a saída \(d_2^{2,3}\) e conclui \(E_3^{2,3}=0\) nos três modelos. Verificador: verificadores/ah7465_c15_d2_04_contraction.py.

**AH.7.466-C15 (31/12/2026):** \(d_3^{0,2}=d_3^{0,3}=0\) nos três modelos, pois \(E_3^{3,0}=E_3^{3,1}=0\). O diferencial \(d_3^{0,4}\) permanece em aberto. Verificador: verificadores/ah7466_c15_d3_zero_targets.py.


**AH.7.467-C15 (31/12/2026):** por periodicidade, \(d_2^{3,2}\) é sobrejetivo; a igualdade entre o núcleo e a imagem entrante, provada por ordens e por \(d_2^2=0\), dá \(E_3^{3,2}=0\) e \(d_3^{0,4}=0\). A etapa corrige a leitura anterior do cokernel de \(d_2^{1,3}\) como se fosse \(E_3^{3,2}\). Verificador: verificadores/ah7467_c15_d2_32_periodicity.py.


**AH.7.468-C15 (31/12/2026):** foram calculados exatamente \(d_2^{0,2}\), \(d_2^{2,2}\) e \(d_2^{2,3}\), com verificação das relações integrais. A página \(E_3\) foi compilada até grau total quatro. Em particular, \(E_3^{2,2}=E_3^{2,3}=0\) nos três modelos, pois imagem entrante e núcleo de saída coincidem. A cohomologia integral final ainda depende de diferenciais posteriores e extensões. Verificador: verificadores/ah7468_c15_e3_total_degree_le4.py.

**AH.7.469-C15 (31/12/2026):** \(E_3^{4,1}=0\) por periodicidade e igualdade entre núcleo de saída e imagem entrante. Os diferenciais \(d_3,d_4,d_5\) que poderiam sair de \(E_3^{0,4}\) têm alvos nulos; não há diferenciais posteriores possíveis. Logo \(E_\infty^{0,4}=2\mathbb Z\cong\mathbb Z\) e \(H^4(M_i;\mathbb Z)\cong\mathbb Z\) nos três modelos. Verificador: verificadores/ah7469_c15_top_degree_h4.py.

**AH.7.470-C15 (31/12/2026):** a sequência de Cartan–Leray determina os grupos abelianos integrais: \(H^1=\mathbb Z^2\), \(H^2=H^3=\mathbb Z^2\oplus T_i\) e \(H^4=\mathbb Z\), com \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\); \(H^0=\mathbb Z\). As extensões aditivas se cindem porque o quociente é livre. O anel de cohomologia integral permanece em aberto. Verificador: verificadores/ah7470_c15_additive_cohomology.py.

**AH.7.471-C15 (31/12/2026; corrigida em AH.568):** usando a imagem da norma \((I+H^T)\mathbb Z^4\) no alvo de \(d_2^{0,2}\), as projeções de \(x_1\smile x_2\) são \((1,6)\), \((-2,6)\), \((2,-6)\) em \(M_1,M_2,M_3\). A projeção é primitiva apenas em M1; em M2/M3 é duas vezes uma classe primitiva. Verificador: verificadores/ah7471_c15_cup_h1_h1.py.

**AH.7.472-C15 (31/12/2026):** todos os quadrados de classes de \(H^1(M_i;\mathbb Z)\) são nulos. A prova usa \(Sq^1\), a redução módulo dois e o fato de \(H^2=\mathbb Z^2\oplus T_i\) não possuir 4-torção. A componente torsional de \(x_1\smile x_2\) continua em aberto. Verificador: verificadores/ah7472_c15_h1_squares_zero.py.

**AH.7.473-C15 (31/12/2026):** pelo teorema dos coeficientes universais, \(\dim H^1,H^2,H^3(-;\mathbb F_2)\) são \((4,6,4)\) em M1 e \((3,4,3)\) em M2/M3. As imagens dos Bocksteins identificam os subgrupos \(T_i\) de 2-torção. O produto módulo dois ainda precisa ser calculado para determinar a componente torsional de \(x_1\smile x_2\). Verificador: verificadores/ah7473_c15_bockstein_mod2_dimensions.py.

**AH.7.474-C15 (31/12/2026; coordenadas livres corrigidas em AH.568):** o mapa \(H^1\otimes H^1\to H^2\) tem imagem cíclica infinita e o mesmo núcleo; a divisibilidade livre do gerador é 1, 2 e 2 em M1, M2 e M3. A componente torsional foi determinada em AH.502. Verificador: verificadores/ah7474_c15_cup_map_structure.py.

**AH.7.475-C15 (31/12/2026):** representantes explícitos de \(x_1\smile x_2\) como cociclos de grupo \(c(u,v)=\varphi(u)\psi(v)\), com \(\varphi(g)=x_1(a)/2\), \(\psi(g)=x_2(a)/2\). A redução do cociclo a coordenadas integrais de \(H^2\), necessária para obter a componente torsional, permanece aberta.

**AH.7.476-C15 (31/12/2026):** a fórmula \(c(g,h)=\varphi(g)\psi(h)\) é explicitada na forma normal do grupo cristalográfico e satisfaz a identidade de 2-cociclo em todos os pares; verificador audita 74.088 triplas por modelo. A redução da classe a coordenadas integrais e torsionais continua aberta.

**AH.7.477-C15 (31/12/2026):** a restrição do cociclo cup ao subgrupo de translações recupera \(x\wedge y\), isto é, a parcela livre, mas não detecta a torção porque \(H^2(T^4;\mathbb Z)\) é livre. A componente torsional exige resolução integral que retenha \(g^2=T(a_i)\). Verificador: verificadores/ah7477_c15_translation_restriction.py.

**AH.7.478-C15 (31/12/2026):** a filtração de Cartan–Leray fornece \(0\to T_i\to H^2(M_i;\mathbb Z)\to\mathbb Z^2\to0\). A sequência cinde abstratamente, mas não canonicamente; a projeção livre do produto cup não determina sua parcela torsional. Verificador: verificadores/ah7478_c15_cl_filtration_degree2.py.

**AH.7.479-C15 (31/12/2026):** a restrição do produto cup ao subgrupo afim \(\langle g\rangle\cong\mathbb Z\) é zero nos três modelos; a relação \(g^2=T(a_i)\), isoladamente, não detecta a componente torsional global.

**AH.7.480-C15 (31/12/2026):** o produto cup restringe-se a subgrupos abelianos de posto dois com avaliações M1 \(1\), M2 \(-2\), M3 \(2\). A etapa também corrige \(q=-1\) no modelo M3 da AH.479.

**AH.7.481-C15 (31/12/2026):** na rede integral completa de vetores fixos, o funcional de restrição do cup tem coordenadas (0,1), (0,−2), (0,2) em M1, M2, M3. As imagens são \(\mathbb Z,2\mathbb Z,2\mathbb Z\); a componente torsional global permanece aberta.

**AH.7.482-C15 (31/12/2026):** o funcional de restrição tem núcleo \(\mathbb Za_i\) nos três modelos e conúcleos \(0,\mathbb Z/2,\mathbb Z/2\). Esses conúcleos são invariantes da restrição, não automaticamente a torção global de \(H^2\).

**AH.7.483-C15 (31/12/2026):** toda restrição de \(H^2(M_i;\mathbb Z)\) a subgrupos \(\mathbb Z^2\) tem alvo livre \(\mathbb Z\) e anula a torção. Os ideais \(\mathbb Z,2\mathbb Z,2\mathbb Z\) não determinam a componente torsional global.

**AH.7.484-C15

**Correção de auditoria:** Versão corrigida: AH.484 avalia o cociclo em seis ciclos bar genuínos de comutadores por modelo. As avaliações M3 foram corrigidas; faltam relações de 3-cadeias para obter coordenadas em (H^2).

**AH.7.485-C15 (31/12/2026):** os coinvariantes \(H_0(C_2;H_2(T^4;\mathbb Z))\) são \(\mathbb Z^2\oplus(\mathbb Z/2)^4\) em M1 e \(\mathbb Z^2\oplus(\mathbb Z/2)^2\) em M2/M3. Não confundir esse termo \(E^2_{0,2}\) com o \(H_2\) total do quociente.

**AH.7.486-C15 (31/12/2026):** \(E^2_{2,1}=H_2(C_2;\mathbb Z^4)\) é \((\mathbb Z/2)^2\) em M1 e \(\mathbb Z/2\) em M2/M3. A diferencial \(d_2\) para os coinvariantes de \(H_2(T^4)\) ainda está em aberto.

**AH.7.487-C15 (31/12/2026):** a classe da extensão afim é não nula e tem ordem exatamente dois nos três modelos. Os grupos \(H^2(C_2;\mathbb Z^4)\) são \((\mathbb Z/2)^2,\mathbb Z/2,\mathbb Z/2\). A diferencial homológica \(d_2\) ainda não foi calculada.

**AH.7.488-C15 (31/12/2026):** a diferencial homológica \(d_2\) é calculada por cap com a classe afim, \([u]\mapsto[a_i\wedge u]\). O cokernel tem tipo \(\mathbb Z^2\oplus(\mathbb Z/2)^2\) em M1 e \(\mathbb Z^2\oplus\mathbb Z/2\) em M2/M3. A possível \(d_3:E^3_{3,0}\to E^3_{0,2}\) ainda precisa ser verificada.

**AH.7.489-C15 (31/12/2026):** a identificação de (d_2:E^2_{3,0}\to E^2_{1,1}) com a classe afim é condicional e não está homologada.

**AH.7.490-C15 (31/12/2026):** dualidade integral e UCT exigem torção ((\mathbb Z/2)^2) em M1 e (mathbb Z/2) em M2/M3 para (H_2). A comparação restringe os diferenciais, mas não os calcula.


**AH.7.491-C15 (31/12/2026):** abelianização independente da apresentação cristalográfica: (H_1(M_1)=\mathbb Z^2\oplus(\mathbb Z/2)^2) e (H_1(M_2)=H_1(M_3)=\mathbb Z^2\oplus\mathbb Z/2). Verificador: `verificadores/ah7491_c15_affine_abelianization.py`.


**AH.7.493-C15 (31/12/2026):** as classes de extensões sob \(\operatorname{Aut}(A)\) dividem-se em três órbitas: acoplamento à parte livre, acoplamento apenas à torção e extensão cindida. Os tamanhos são \(6,1,1\) para \(r=1\) e \(12,3,1\) para \(r=2\). A CI 53048711636 foi aprovada. A classe geométrica efetiva continua em aberto.


**AH.7.494-C15 (31/12/2026):** ação matricial explícita \((x,e)\mapsto(Px,Qe+Cx)\) de \(GL_2(\mathbb F_2)\), \(GL_r(\mathbb F_2)\) e \(M_{r\times2}(\mathbb F_2)\) sobre as classes de extensão. Enumeração das órbitas confirmará os tamanhos AH.493; classe geométrica efetiva ainda aberta.


**AH.7.495-C15 (31/12/2026):** na órbita livre-acoplada, a inclusão da rede livre inicial na rede livre total tem forma normal de Smith (1,2), índice dois; a torção é preservada. Verificador: verificadores/ah7495_c15_index_two_overlattice.py.


**AH.7.496-C15 (31/12/2026):** o cociclo de fator f(h,h)=a e o cap-produto da sequência LHS identificam d2:H3(C2;Z)→H1(C2;L) com o envio do gerador a [a]≠0. Assim E3(3,0)=0.

**AH.7.497-C15 (31/12/2026):** reconstrução da homologia integral em grau dois: H2(M1)=Z²⊕(Z/2)² e H2(M2)=H2(M3)=Z²⊕Z/2. Em M1, Poincaré/UCT força a extensão livre-acoplada. Verificadores: verificadores/ah7496_c15_chain_level_d2.py e verificadores/ah7497_c15_reconstruct_h2.py.


**AH.7.498-C15 (31/12/2026):** UCT dá dim H²(M1;F₂)=6 e dim H²(M2;F₂)=dim H²(M3;F₂)=4. A redução módulo dois é injetiva na 2-torção integral de H²; o produto cup módulo dois ainda é necessário para identificar a componente torsional de x₁ cup x₂. Verificador: verificadores/ah7498_c15_mod2_torsion_detection.py.


**AH.7.499-C15 (31/12/2026):** as seis avaliações bar genuínas do produto cup são pares em M1, M2 e M3; pela fórmula de Cartan e pelos quadrados nulos de H¹, Sq¹(ρx∪ρy)=0. Isso não determina a componente torsional global. Verificador: verificadores/ah7499_c15_cup_mod2_parity.py.


**AH.7.500-C15 (31/12/2026):** UCT homológica decompõe H₂(M;F₂) em imagem da redução integral e contribuição Tor(H₁,F₂): dimensões 4+2=6 em M1 e 3+1=4 em M2/M3. Os seis ciclos bar integrais não cobrem a contribuição Tor; são necessários representantes adicionais para avaliar o produto cup global. Verificador: verificadores/ah7500_c15_uct_homology_mod2.py.


**AH.7.501-C15 (31/12/2026):** cadeias bar explícitas representam a contribuição Tor de H₂(M;F₂), com fronteira 2z. Avaliações do cociclo cup: M1 (0,3), M2 (0), M3 (-24), todas pares. A componente torsional integral de x₁∪x₂ é nula nos três modelos; a projeção livre permanece a de AH.471. Verificador: verificadores/ah7501_c15_tor_bar_cup.py.


**AH.7.501-C15 (31/12/2026):** cadeias bar explícitas representam a contribuição Tor de H₂(M;F₂), com fronteira 2z. Avaliações do cociclo cup: M1 (0,3), M2 (0), M3 (-24), com paridades (0,1), (0), (0). A componente torsional integral de x₁∪x₂ é não nula em M1 e nula em M2/M3. A primeira CI detectou uma asserção de paridade incorreta; o verificador e a conclusão foram corrigidos. Verificador: verificadores/ah7501_c15_tor_bar_cup.py.


**AH.7.502-C15 (31/12/2026):** mapa cup integral completo em grau (1,1). Para u=ax₁+bx₂ e v=cx₁+dx₂, u∪v=(ad−bc)x₁∪x₂. A imagem é Z; núcleo gerado por x₁⊗x₁, x₁⊗x₂+x₂⊗x₁ e x₂⊗x₂. A classe x₁∪x₂ tem componente torsional (0,1) em M1 e zero em M2/M3, além das projeções livres previamente calculadas. Verificador: verificadores/ah7502_c15_complete_h1_cup_map.py.


**AH.7.503-C15 (31/12/2026):** foram estabelecidas as restrições estruturais de H¹×H²→H³. Produtos com a torção de H² são torsionais em H³ e têm expoente divisor de dois; as matrizes concretas seguem em aberto até haver cociclos de grau dois e avaliações em cadeias de grau três. Verificador: verificadores/ah7503_c15_h1_h2_structural_constraints.py.


**AH.7.504-C15 (31/12/2026):** para z=x₁∪x₂, associatividade e x₁²=x₂²=0 dão x₁∪z=x₂∪z=0 nos três modelos. Isso não determina produtos com o outro gerador livre ou com os geradores torsionais independentes. Verificador: verificadores/ah7504_c15_h1_cup_z_vanish.py.


**AH.7.505-C15 (31/12/2026):** dualidade de Poincaré e a classe primitiva isotrópica z̄ implicam que a forma de interseção livre é equivalente a [[0,1],[1,m_i]], unimodular, assinatura (1,1). A paridade de m_i permanece em aberto. Verificador: verificadores/ah7505_c15_intersection_form_constraints.py.


**AH.7.506-C15 (31/12/2026):** levantamento explícito da holonomia para Spin(4) nos três modelos; w₂=0. As formas de interseção são pares e, por unimodularidade indefinida de posto dois, hiperbólicas. Número de estruturas spin: M1=16; M2=M3=8. Verificador: verificadores/ah7506_c15_spin_lifts.py.


**AH.7.507-C15 (31/12/2026):** as estruturas spin formam torsor sob H¹(M;F₂), com dimensões 4,3,3 e contagens 16,8,8. Caracteres λ(a)=1 constroem levantamentos; diferenças entre levantamentos são caracteres μ(a)=0. Invariantes quadráticos adicionais permanecem abertos. Verificador: verificadores/ah7507_c15_spin_torsor.py.


**AH.7.508-C15 (31/12/2026):** Sq¹=ρ₂β. Postos de Sq¹ em H¹→H² e H²→H³ são 2 em M1 e 1 em M2/M3. Núcleos: dimensões 2 em H¹ nos três modelos; 4,3,3 em H². Matrizes explícitas e Sq² continuam em aberto. Verificador: verificadores/ah7508_c15_sq1_bockstein.py.


**AH.7.509-C15 (31/12/2026):** a fórmula de Wu e v₂=w₂+w₁²=0 implicam Sq²=0 em todos os graus nos três modelos spin de dimensão quatro. Isso não determina o anel cup completo módulo dois. Verificador: verificadores/ah7509_c15_sq2_wu.py.


**AH.7.510-C15 (31/12/2026):** relações de Adem dão Sq¹Sq¹=0 e Sq¹Sq²=Sq³. Como Sq²=0, Sq³=0; por instabilidade/dimensão, Sqᵏ=0 para k≥2. Apenas Sq¹ pode ser não nula, com postos determinados em AH.508. O anel cup módulo dois ainda não está completo. Verificador: verificadores/ah7510_c15_adem_relations.py.


**AH.7.511-C15 (31/12/2026; corrigida em AH.568):** a redução módulo dois de \(x_1\smile x_2\) é não nula apenas em M1, onde tem coordenadas livres \((1,0)\) e torsionais \((0,1)\); em M2/M3 é zero, pois as projeções livres corrigidas são pares e a componente torsional é nula. Verificador: verificadores/ah7511_c15_reduce_integral_cup_mod2.py.


**AH.7.512-C15 (31/12/2026):** o mapa [u]↦u²=Sq¹(u) é injetivo em H¹(F₂)/imagem da redução integral: dimensão/posto 2 em M1 e 1 em M2/M3. Produtos mistos entre classes adicionais seguem em aberto. Verificador: verificadores/ah7512_c15_extra_h1_squares.py.


**AH.7.513-C15 (31/12/2026; produto calculado em AH.569):** a única combinação adicional não trivial em M1 é (u_1\smile u_2=[c_{01}]\ne0); a tabela completa para os representantes escolhidos foi homologada em AH.569. O produto não desce automaticamente ao quociente de classes adicionais como operação canônica.


## Correção de escopo — AH.7.513 (31/12/2026)

O quociente \(W_i=H^1(F_2)/\operatorname{im}H^1(\mathbb Z)\) é útil para contar direções adicionais e para o mapa de quadrados, mas o produto cup **não desce automaticamente** a um mapa \(W_i\otimes W_i\to H^2(F_2)\): trocar um representante \(u\) por \(u+\alpha\), com \(\alpha\) integral reduzida, altera o produto com \(v\) pelo termo \(\alpha v\), ainda não calculado. Portanto, a afirmação “um único produto misto independente em M1” deve ser lida apenas para um par fixado de representantes complementares, não como um invariante canônico do quociente. Os produtos entre classes adicionais e classes integrais reduzidas também permanecem em aberto. As identidades de simetria, polarização e Cartan continuam válidas para representantes escolhidos. O verificador testa somente essas restrições formais e a contagem dos pares, não avalia um cociclo cup real.


**AH.7.514-C15 (31/12/2026):** bases explícitas de H¹(Mᵢ;F₂) construídas por caracteres da extensão afim; cada par fornece cociclo cup normalizado c(g,h)=χ(g)ψ(h). Avaliações em H₂(F₂) e tabela completa de multiplicação permanecem pendentes. Verificador: verificadores/ah7514_c15_explicit_mod2_cocycles.py.


**AH.7.515-C15 (31/12/2026):** certificados inteiros Bᵢc=2z para dois geradores de 2-torção em H₁(M1) e um em M2/M3. A realização das meias-relações em complexo celular/bar do espaço e a avaliação cup permanecem pendentes. Verificador: verificadores/ah7515_c15_half_relator_torsion.py.


**AH.7.516-C15 (31/12/2026):** construção explícita no bar normalizado de ciclos módulo dois para a contribuição Tor de H₂(F₂), a partir de cadeias com fronteira 2z; avaliação dos cociclos cup da AH.514 nesses ciclos. A geração global e a tabela completa ainda requerem combinar com ciclos integrais e verificar independência. Verificador: verificadores/ah7516_c15_bar_tor_cycles.py.


**Complemento AH.516:** as avaliações dos cociclos nos ciclos Tor produzem matrizes simétricas: M1 possui duas matrizes \(4\times4\), M2 e M3 uma matriz \(3\times3\) cada. Isso detecta produtos não nulos na parcela Tor, sem ainda completar o anel global.


**AH.7.517-C15 (31/12/2026):** o posto conjunto das avaliações cup de grau um nos ciclos bar e Tor é 5 em M1 e 2 em M2/M3, abaixo das dimensões UCT 6, 4 e 4. O emparelhamento \(H^1\smile H^1\) não detecta toda a homologia de grau dois; a tabela global permanece aberta.


**AH.7.518-C15 (31/12/2026):** foram calculadas matrizes explícitas de obstrução de Bockstein para os cinco reladores afins, na base de caracteres de AH.514. São dados no 2-esqueleto da apresentação; não substituem a identificação global de \(Sq^1\).


**AH.7.519-C15 (31/12/2026):** os três quocientes afins são \(K(\Gamma_i,1)\) por sua estrutura de Bieberbach. O complexo bar normalizado calcula a cohomologia global e o produto cup; ainda falta uma base certificada de \(H_2(M_i;\mathbb F_2)\).


**AH.7.520-C15 (31/12/2026):** auditoria independente recompõe os ciclos Tor da AH.501 e confirma as 50 entradas das matrizes de avaliação cup da AH.516. A geração total de \(H_2(F_2)\) permanece em aberto.


**AH.7.521-C15 (31/12/2026):** as avaliações dos quadrados \(\chi^2=Sq^1(\chi)\) nos ciclos Tor da UCT têm matrizes de postos 2, 1 e 1 em M1, M2 e M3. Esses postos coincidem com os postos globais de \(Sq^1\) (AH.508); como \(\ker Sq^1\subseteq\ker E_i\), os núcleos coincidem. Assim, os ciclos Tor detectam injetivamente a imagem de \(Sq^1\), sem certificar a geração de todo \(H_2(M_i;\mathbb F_2)\). Verificador: `verificadores/ah7521_c15_frobenius_tor_detection.py`.


**AH.7.522-C15 (31/12/2026):** a auditoria do pareamento dos produtos (H^1\smile H^1) nos seis ciclos de comutadores e nos ciclos Tor produziu postos 5, 2 e 2 para M1, M2 e M3, abaixo das dimensões UCT 6, 4 e 4. O cálculo não identifica, por si só, classes globais adicionais; a construção de cociclos independentes de grau dois continua em aberto. [Etapa AH.522](diario_de_pesquisa/etapa-583cz3ah7-522-c15-uct-pairing-rank-audit-2026-12-31.md).


**AH.7.523-C15 (31/12/2026):** a redução exata das matrizes restritas de avaliação cup deu núcleos à esquerda de dimensões 3, 5 e 5 e núcleos à direita de dimensões 11, 7 e 7, para M1, M2 e M3. As linhas nulas foram localizadas, mas esses núcleos não são identificados com grupos globais sem teorema de geração dos ciclos. [Etapa AH.523](diario_de_pesquisa/etapa-583cz3ah7-523-c15-cup-pairing-kernels-2026-12-31.md).


**AH.7.524-C15 (31/12/2026):** foram construídos cociclos inteiros globais de Bockstein \(b_\\chi(g,h)=(\\tilde\\chi(g)+\\tilde\\chi(h)-\\tilde\\chi(gh))/2\), cuja redução módulo dois coincide com \(\\chi\\smile\\chi=Sq^1(\\chi)\). As avaliações nos ciclos UCT-Tor reproduzem AH.521. São representantes explícitos da imagem de \(Sq^1\), não novos geradores que completem \(H^2\). [Etapa AH.524](diario_de_pesquisa/etapa-583cz3ah7-524-c15-integral-bockstein-bar-cocycles-2026-12-31.md).


**AH.7.525-C15 (31/12/2026):** certificou-se a identidade cochain-level \(2b_\\chi=\\delta\\tilde\\chi\) e a não trivialidade/independência das reduções módulo dois detectadas nos ciclos UCT-Tor: posto 2 em M1 e posto 1 em M2/M3. Isso não prova geração de todo \(H^2(\\Gamma;\\mathbb F_2)\). [Etapa AH.525](diario_de_pesquisa/etapa-583cz3ah7-525-c15-bockstein-class-independence-2026-12-31.md).


**AH.7.526-C15 (31/12/2026):** a UCT cohomológica mostra que a imagem de Bockstein certificada em AH.525 satura o termo \(\\operatorname{Ext}(H_1,\\mathbb F_2)\), de dimensões 2, 1 e 1. O quociente restante tem dimensões 4, 3 e 3 e é identificado pela UCT com \(\\operatorname{Hom}(H_2,\\mathbb F_2)\). Ainda faltam representantes explícitos de cociclos para esse quociente. [Etapa AH.526](diario_de_pesquisa/etapa-583cz3ah7-526-c15-cohomology-uct-bockstein-exact-sequence-2026-12-31.md).


**AH.7.527-C15 (31/12/2026):** calculado o subespaço de funcionais detectado por produtos cup ordenados de caracteres sobre os ciclos bar explícitos. O posto é um diagnóstico restrito a esses ciclos e caracteres; não se interpreta como geração de todo o termo Hom da UCT. [Etapa AH.527](diario_de_pesquisa/etapa-583cz3ah7-527-c15-explicit-cup-product-subspace-2026-12-31.md).


**AH.7.528-C15 (31/12/2026; escopo parcial superado em AH.568–569):** os postos 5/2/2 eram os da família inicial de ciclos; a complementação bar elevou o posto de M1 a 6 e permitiu calcular a tabela completa em AH.569.


**AH.7.529-C15 (31/12/2026):** formulado um ansatz de levantamentos centrais de classe dois com 11 parâmetros sobre F2. As restrições de conjugação dupla e preservação da forma de comutadores têm postos 3/4/4, deixando espaços de soluções de dimensões 8/7/7. Esses espaços ainda não foram quocientados por mudanças de levantamento e não são identificados com H². [Etapa AH.529](diario_de_pesquisa/etapa-583cz3ah7-529-c15-class2-central-lift-constraints-2026-12-31.md).


**AH.7.530-C15 (31/12/2026):** no ansatz central de classe dois, a ação das mudanças de levantamento tem postos 1, 2 e 2 em M1, M2 e M3. Os quocientes do espaço linear restrito têm dimensões 7, 5 e 5. Esses valores classificam somente o ansatz e não são dimensões de H². [Etapa AH.530](diario_de_pesquisa/etapa-583cz3ah7-530-c15-central-lift-gauge-quotient-2026-12-31.md).


**AH.7.531-C15 (31/12/2026):** auditoria exaustiva da lei de grupo de classe dois sobre as 2.048 tuplas binárias por modelo, verificando preservação dos comutadores, conjugação dupla e \(\varphi(t^a)=t^a\). Sobreviveram 16 tuplas em M1 e 8 em M2/M3. São apresentações do ansatz que passam nas relações implementadas, não classes de H². [Etapa AH.531](diario_de_pesquisa/etapa-583cz3ah7-531-c15-full-class2-relation-audit-2026-12-31.md).


**AH.7.532-C15 (31/12/2026):** as tuplas válidas da auditoria AH.531 foram particionadas pelas mudanças de levantamento: M1 tem 8 órbitas de tamanho 2; M2 e M3 têm 2 órbitas de tamanho 4 cada. São órbitas no ansatz auditado, não classes de H² nem classificação completa de extensões. [Etapa AH.532](diario_de_pesquisa/etapa-583cz3ah7-532-c15-survivor-gauge-orbits-2026-12-31.md).


**Correção AH.7.533-C15 (31/12/2026):** a lei de grupo de classe dois foi corrigida e as restrições completas foram extraídas diretamente das relações. Resultados substitutos: M1 128 tuplas válidas; M2 e M3 64 cada. As órbitas AH.532 recalculadas são 64, 16 e 16. Os valores anteriores de AH.529–532 ficam substituídos; estes resultados permanecem restritos ao ansatz. [Relatório AH.533](diario_de_pesquisa/etapa-583cz3ah7-533-c15-exact-affine-relation-system-2026-12-31.md).


**AH.7.534-C15 (31/12/2026):** foram extraídos representantes lexicográficos canônicos das órbitas corrigidas e verificada a identidade órbita-estabilizador. M1: 64 representantes, órbitas de tamanho 2 e estabilizadores de ordem 8; M2/M3: 16 representantes cada, órbitas de tamanho 4 e estabilizadores de ordem 4. [Relatório AH.534](diario_de_pesquisa/etapa-583cz3ah7-534-c15-canonical-orbit-representatives-2026-12-31.md).

**Atualização AH.7.536-C15 (31/12/2026):** foi isolado o lema estrutural: sob as condições de compatibilidade da ação \(\varphi\), da relação \(s^2=z^qt^a\) e da forma normal, a associatividade da extensão implica a identidade de 2-cociclo do fator de seção. A conclusão é condicional; não homologa a enumeração de AH.535 nem determina a classe de Whitehead em C15.

**Atualização AH.7.537-C15 (31/12/2026):** verificada a unimodularidade de \(H\), a identidade \(H^2=I\), a invariância de \(a\) e a preservação dos seis comutadores para todos os parâmetros binários do ansatz. Isso estabelece o automorfismo \(\varphi\) de \(N_c\), mas não conclui por si só a compatibilidade da relação de quadrado de \(s\), a classificação de \(H^2\) ou a classe de Whitehead.

**Atualização AH.7.538-C15 (31/12/2026):** auditadas a ação quadrada \(\varphi^2=\operatorname{Inn}(t^a)\) e a invariância de \(z^qt^a\) para os parâmetros que satisfazem o predicado relacional completo de AH.531. A auditoria anterior AH.537 foi corrigida para não incluir parâmetros incompatíveis.

**Atualização AH.7.539-C15 (31/12/2026):** formulada a construção da extensão por \(C_2\) com fator normalizado \(\alpha(1,1)=u=z^qt^a\). A associatividade para elementos arbitrários decorre das identidades \(\varphi^2=\operatorname{Inn}(u)\) e \(\varphi(u)=u\), verificadas nos parâmetros admissíveis do ansatz.

**Atualização AH.7.540-C15 (31/12/2026):** derivada a transformação não abeliana por mudança de seção: \(u'=x\varphi(x)u\) e \(\varphi'=\operatorname{Inn}(x)\circ\varphi\). O núcleo \(N_c\) é não abeliano; portanto, as órbitas de mudanças de levantamento não são automaticamente classes de \(H^2\) ordinário.

**Atualização AH.7.541-C15 (31/12/2026):** o estabilizador da seção que preserva simultaneamente a ação \(\varphi\) e o fator \(u\) é \(\{x\in Z(N_c):x\varphi(x)=1\}\). Ele não deve ser confundido com a ação de mudanças de levantamento de geradores de AH.530.

**Atualização AH.7.542-C15 (31/12/2026):** foram calculadas bases inteiras completas de ker(I+H): M1 = <(-1,0,1,0),(0,-1,0,3)>; M2 = <(2,0,-3,0),(0,-1,0,1)>; M3 = <(-2,0,3,0),(-1,-3,0,3)>. A condição central restante ainda precisa ser imposta.

**Atualização AH.7.543-C15 (31/12/2026):** o estabilizador da seção foi reduzido, dentro do ansatz de classe dois, a quatro resíduos (m,n) módulo 2 em cada rede integral de AH.542. A classificação fora do ansatz permanece em aberto.

**Atualização AH.7.544-C15 (31/12/2026):** o estabilizador da seção é um subgrupo do centro de N_c; sua projeção sobre a rede reduzida é um subgrupo de F2². A comparação com mudanças de levantamento de AH.530 deve considerar o transporte entre apresentações, não presumir identidade das órbitas.

**Atualização AH.7.545-C15 (31/12/2026):** sob t'_i=z^{r_i}t_i, a identificação interna é F_r(v,k)=(v,k+<r,v>) módulo 2. O estabilizador é transportado por F_r^{-1}; sua projeção vetorial permanece inalterada. A mudança externa s'=z^e s é trivial nos dados (phi,u).

**Atualização AH.7.546-C15 (31/12/2026):** as 16 mudanças centrais de levantamento atuam por F_r(v,k)=(v,k+<r,v>). Como cada resíduo vetorial aceito no estabilizador contém ambas as coordenadas k, cada estabilizador é preservado como conjunto; representantes individuais podem ser permutados. Resultado restrito ao ansatz auditado.

**Atualização AH.7.547-C15 (31/12/2026):** o espaço F2² possui cinco subgrupos: o trivial, três subgrupos de ordem dois e o grupo inteiro. Foi criado um verificador para determinar quais aparecem nos estabilizadores dos modelos M1–M3, sem extrapolar os resultados para extensões fora do ansatz.

**Atualização AH.7.548-C15 (31/12/2026):** a enumeração local reproduzida para o ansatz de classe dois encontrou os cinco subgrupos de F2² em cada modelo: M1 (128 tuplas), M2 (64) e M3 (64). As frequências foram 88/24/12/4 por tamanho de subgrupo em M1 e 24/12/4 em M2 e M3, com os três subgrupos de ordem dois tendo frequência 12 em todos. Isso não classifica extensões gerais nem resolve a classe de Whitehead.

**Atualização AH.7.549-C15 (31/12/2026):** foi preparado um teste de invariância dos estabilizadores sob as seis classes de mudanças de base unimodulares módulo 2 do reticulado ker_Z(I+H). O tipo abstrato e a cardinalidade devem permanecer invariantes; os rótulos das três linhas de ordem dois podem ser permutados.

**Atualização AH.7.550-C15 (31/12/2026):** iniciada a comparação integral dos pares (H,a) dos modelos M1–M3, com polinômios característicos, formas de Smith e busca por intertwiners unimodulares. Uma busca limitada sem testemunha será tratada como inconclusiva, nunca como prova de não-isomorfismo.

**Atualização AH.7.551-C15 (31/12/2026):** a redução módulo 2 fornece uma obstrução necessária para equivalência integral dos pares (H,a). Os testes indicam ausência de intertwiner invertível módulo 2 para M1–M2 e M1–M3, o que impede equivalência integral nesses pares; M2–M3 permanece inconclusivo, pois há testemunha módulo 2 que ainda precisa ser levantada a GL(4,Z).

**Atualização AH.7.552-C15 (31/12/2026):** foi encontrada uma matriz unimodular explícita de determinante -1 que conjuga (H_M2,a_M2) a (H_M3,a_M3). Isso demonstra equivalência dos pares distinguidos, mas não ainda dos dados completos das extensões centrais. O verificador de AH.550 também foi corrigido: sua busca anterior omitia uma solução particular do sistema afim.

**AH.7.553-C15 (31/12/2026):** iniciado o transporte dos parâmetros centrais \((c,b,q)\) entre M2 e M3 pela matriz unimodular de AH.552. A etapa permanece em verificação até a conclusão da CI; não se antecipa equivalência das extensões completas.

**AH.7.554-C15 (31/12/2026):** registrada a naturalidade algébrica das mudanças de seção sob a isomorfia M2–M3, condicionada à isomorfia de grupos e ao transporte de AH.553. CI ainda pendente; não se amplia o resultado para além do ansatz de classe dois.

**AH.7.555-C15 (31/12/2026):** deduzida a transformação dos levantamentos centrais sob a conjugação M2–M3: \(r_2=P^Tr_3\pmod2\). A fórmula é estrutural; a execução computacional específica permanece pendente.

**Correção AH.7.556-C15 (31/12/2026):** a base anterior de \(\ker_{\mathbb Z}(I+H_{M3})\) tinha índice 3 e não era saturada. Foi substituída por \((2,0,-3,0),(1,-1,-2,1)\), obtida pelo transporte unimodular da base de M2. As tabelas e verificações de estabilizadores precisam ser reexecutadas com essa correção.

**AH.7.557-C15 (31/12/2026):** iniciado o recálculo dos estabilizadores de M3 com a base integral saturada corrigida em AH.556. As frequências anteriores não são assumidas; os novos resultados dependem da CI específica.

**AH.7.558-C15 (31/12/2026):** verificação da covariância dos estabilizadores M2–M3 sob a conjugação unimodular de AH.552, usando a base saturada corrigida. Homologação condicionada à CI AH.558.

**AH.7.559-C15 (31/12/2026):** auditoria integrada para reexecutar AH.553–558 sobre o código atual. A falha histórica de AH.554 ocorreu em SHA anterior à correção de AH.553; nova CI integrada necessária antes da homologação.

**AH.7.560-C15 (31/12/2026):** auditoria independente do transporte integral bidirecional M2–M3 e da base saturada. A validação dos parâmetros centrais permanece em AH.553–559.

**AH.7.561-C15 (31/12/2026):** regressão consolidada das etapas AH.553–555 e AH.560, para revalidar o transporte M2–M3 e a naturalidade após a correção da base saturada. Homologação condicionada à CI.

**AH.7.562-C15 (31/12/2026):** corrigida a computação do termo central no transporte M2–M3: a imagem de uma palavra ordenada deve ser calculada como produto ordenado das imagens dos geradores, incluindo os termos de comutação. CI de regressão pendente.

**AH.7.563-C15 (31/12/2026):** recomputação dos padrões detalhados de estabilizadores de AH.547–548 usando a base saturada corrigida, sem impor previamente a realização dos cinco subgrupos abstratos. CI pendente.

**AH.7.563-C15:** homologada computacionalmente (CI `53062568293`): cinco padrões de estabilizadores em M1, M2 e M3; 4096 verificações de invariância sob mudanças centrais; transporte M2–M3 aprovado no ansatz finito. **AH.7.564-C15:** homologada computacionalmente no escopo finito (CI `53062857853`): a regressão de órbitas, estabilizadores e transporte foi aprovada. Isso não classifica todas as extensões centrais nem resolve `Wh(C15)`.

**AH.7.565-C15 (31/12/2026):** a ação de mudança de levantamento tem núcleo de dimensão 3 em M1 e dimensão 2 em M2/M3; pelo teorema órbita-estabilizador, isso explica as 64, 16 e 16 órbitas já enumeradas no ansatz finito. A prova estrutural e o verificador exato foram registrados; homologada computacionalmente no escopo finito (CI `53063154828`). Isso não identifica as órbitas com classes de \(H^2\), não prova completude do ansatz e não resolve \(\operatorname{Wh}(C_{15})\).

**AH.7.566-C15 (31/12/2026):** demonstra-se estruturalmente que o ansatz de onze parâmetros cobre todas as extensões centrais de cada \(\Gamma_i\) por \(C_2\), e que as órbitas de mudança de levantamento correspondem exatamente a \(H^2(\Gamma_i;\mathbb F_2)\). As dimensões independentes de AH.473 dão 64, 16 e 16 classes, coincidindo com as órbitas de AH.565. Homologada (CI \`53063565681\`). Isso não classifica extensões com outros núcleos e não resolve \(\operatorname{Wh}(C_{15})\).

**AH.7.567-C15 (31/12/2026):** obtidas equações lineares exatas para as tuplas válidas e bases explícitas do quociente por gauge: seis classes em M1 e quatro em M2/M3. Uma escolha de bases é registrada em termos de \((c_{01},c_{02},c_{03},c_{12},c_{13},c_{23},b_0,b_1,b_2,b_3,q)\). A identificação dessas classes com \(H^2\) usa a bijeção demonstrada em AH.566. homologada computacionalmente (CI `53063813698`); as coordenadas UCT/Bockstein foram explicitadas em AH.568.

**AH.7.568-C15 (01/01/2027):** o pareamento entre a base de \(H^2\) por extensões centrais e ciclos bar globais tem posto completo 6/4/4. As coordenadas de \(x_1\smile x_2\) são \([b_3]+[b_1]\) em M1 e zero em M2/M3; \(Sq^1\) das classes adicionais de \(H^1(\mathbb F_2)\) identifica as reduções das classes torsionais de \(H^2(\mathbb Z)\). Corrige a imagem da norma no cálculo de AH.471. Homologada por CI `53065195684`.

**AH.7.569-C15 (01/01/2027):** tabela completa de \(H^1(M_i;\mathbb F_2)\otimes H^1(M_i;\mathbb F_2)\to H^2(M_i;\mathbb F_2)\). Em M1, o produto das duas classes adicionais é \(u_1u_2=[c_{01}]\ne0\), e a imagem cup tem dimensão 6 (todo \(H^2\)); em M2/M3 a imagem tem dimensão 2. homologada por CI `53065582941`.

**AH.7.570-C15 (01/01/2027):** a forma de interseção no reticulado livre é par, unimodular e indefinida; usando a estrutura spin e Wu, a base \((\bar z,w)\) pode ser normalizada para a forma hiperbólica \(U=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\) em M1/M2/M3. homologada por CI `53065902289`.

**AH.7.571-C15 (01/01/2027):** classifica abstratamente o pareamento de ligação torsional perfeito \(\operatorname{Tor}H^2\times\operatorname{Tor}H^3\to\mathbb Q/\mathbb Z\). Como os grupos são \((\mathbb Z/2)^2\), \(\mathbb Z/2\), \(\mathbb Z/2\), o tipo abstrato é o pareamento padrão com matrizes identidade de ordens 2,1,1. As bases duais geométricas em \(H^3\) permanecem abertas. CI pendente.

**AH.7.572-C15 (01/01/2027):** constrói, para cada gerador da base de \(H^2(M_i;\mathbb F_2)\), o cociclo integral global de grau três \(B_f=\delta\widetilde f/2\), representante explícito do Bockstein. A construção fornece 6/4/4 fórmulas; a independência e as combinações não nulas em \(H^3(\mathbb Z)\) ainda dependem de avaliação em ciclos integrais. CI pendente.

**AH.7.573-C15 (01/01/2027):** a sequência exata de coeficientes determina \(\dim\ker\beta_2=4,3,3\) e \(\dim\operatorname{im}\beta_2=2,1,1\) em M1/M2/M3. O núcleo é a imagem da redução integral; suas coordenadas explícitas na base AH.567 ainda não foram calculadas. CI pendente.

**AH.7.574-C15 (01/01/2027):** estabelecida a identidade \(\rho_2\beta_2=Sq^1\) em grau dois e, como \(H^3(\mathbb Z)\) não tem torção de ordem quatro, \(\ker\beta_2=\ker Sq^1\). A matriz de \(Sq^1\) na base AH.567 permanece em aberto; CI pendente.

**AH.7.575-C15 (01/01/2027):** UCT e \(\rho_2\beta_2=Sq^1\) determinam \(\operatorname{rank}Sq^1=2,1,1\) e \(\dim\ker Sq^1=4,3,3\) em M1/M2/M3. A matriz na base AH.567 e uma base explícita do núcleo continuam abertas. CI pendente.

**AH.7.576-C15 (01/01/2027):** auditoria metodológica: os verificadores atuais fornecem cociclos de grau três e ciclos de grau dois, mas não uma base de \(H_3(M;\mathbb F_2)\). Portanto, ainda não determinam as entradas da matriz de \(Sq^1\). AH.577 deverá construir um modelo finito de cadeias até grau quatro com comparação bar certificada. AH.575 está homologada.

**AH.7.577-C15 (01/01/2027):** auditoria independente da dedução dimensional de \(Sq^1\). Confirma, a partir da sequência exata de coeficientes e dos grupos integrais AH.470, postos 2/1/1 e núcleos 4/3/3. É um resultado teórico dimensional, não uma matriz explícita. CI pendente.

**AH.7.578-C15 (01/01/2027):** auditoria estrutural da extensão (1\to\mathbb Z^4\to\Gamma\to C_2\to1) e da página (E_2) de Lyndon–Hochschild–Serre. Delimita os dados necessários para um modelo finito até grau quatro; não afirma ter construído resolução, nem calcula (H_3(\mathbb F_2)) ou a matriz de (Sq^1). CI pendente.

**AH.7.579-C15 (01/01/2027):** verificada uma grade racional finita invariante para a involução afim no toro, com 16 vértices por modelo em (N=2). O refinamento poliédrico comum com sua imagem fornece caminho para uma triangulação simplicial equivariante finita; a etapa ainda não produz as matrizes de fronteira nem o complexo bar comparado. CI pendente.

**AH.7.580-C15 (01/01/2027):** construído um arranjo periódico racional de hiperplanos que contém a família coordenada e sua imagem afim, sendo invariante sob (f(x)=Hx+a/2). O verificador confirma as identidades e a invariância das classes de hiperplanos. Ainda não enumera células nem matrizes de fronteira. CI pendente.

**AH.7.581-C15 (01/01/2027):** enumeração exata do 0-esqueleto do arranjo toroidal invariante. Foram obtidos 192 vértices racionais em M1, 96 em M2 e 128 em M3; a involução afim permuta os vértices. A CI está pendente. A enumeração de arestas e faces ainda não foi realizada.

**AH.7.582-C15 (01/01/2027):** implementada enumeração racional dos estratos unidimensionais no cubo fundamental, por interseções de triplas de hiperplanos e cortes ordenados. A CI está pendente; os segmentos ainda não foram colados no toro.

**AH.7.583-C15 (01/01/2027):** construída codificação dos segmentos no quociente por translações inteiras, preservando extremos módulo \(\mathbb Z^4\) e vetor de deslocamento, e teste de invariância afim. CI pendente.

**AH.7.584-C15 (01/01/2027):** auditoria dos extremos dos segmentos: distingue vértices genuínos do arranjo de cortes artificiais na fronteira do cubo. CI pendente.

**AH.7.585-C15 (01/01/2027):** implementada a identificação exata dos extremos dos segmentos módulo \(\mathbb Z^4\), com testes de cobertura dos vértices, invariância afim e involutividade. CI pendente; a colagem de segmentos ainda não foi feita.

**AH.7.586-C15 (01/01/2027):** construída a relação de incidência entre classes toroidais de extremos e descritores de segmentos, preservando incidências duplas em laços e testando invariância afim. CI pendente.

**AH.7.587-C15 (01/01/2027):** construída a análise exata dos germes tangentes nos extremos toroidais; pares de direções opostas são marcados como candidatos a continuidade, sem concatenação automática. CI pendente.

**AH.7.588-C15 (01/01/2027):** adicionada auditoria das assinaturas de incidência dos extremos, pelo posto racional das normais de hiperplanos ativos; CI pendente.

**AH.7.589-C15 (01/01/2027):** adicionada auditoria local de compatibilidade entre normais incidentes e germes tangentes nos extremos; CI pendente.

**AH.7.590-C15 (01/01/2027):** adicionado teste de alinhamento de germes opostos por translações inteiras exatas; CI pendente.

**AH.7.591-C15 (01/01/2027):** acrescentada auditoria racional dos intervalos unilaterais após alinhamento de germes opostos; CI pendente.

**AH.7.592-C15 (01/01/2027):** adicionada comparação racional de intervalos de germes na mesma direção, com classificação de igualdade e inclusão; CI pendente.

**AH.7.593-C15 (01/01/2027):** adicionada comparação exata de suportes de retas levantadas e intervalos no cubo fundamental; CI pendente.

**AH.7.594-C15 (01/01/2027):** adicionada auditoria pareada de suportes de retas módulo translações inteiras, com comparação racional dos intervalos transladados; CI pendente.

**AH.7.595-C15 (01/01/2027):** adicionada auditoria dos axiomas reflexivo, simétrico e transitivo para a equivalência de suportes transladados no conjunto finito enumerado; CI pendente.

**AH.7.596-C15 (31/12/2026):** adicionada união exata dos intervalos racionais em cada classe de suporte transladado, registrando componentes e lacunas; CI pendente.

**AH.7.597-C15 (31/12/2026):** adicionada auditoria da permutação afim das classes finitas de suportes transladados, usando correspondência exata dos extremos módulo Z⁴; CI pendente.

**AH.7.598-C15 (31/12/2026):** implementado transporte afim explícito das uniões normalizadas de intervalos, com fator de reparametrização e comparação racional dos extremos; CI pendente.

**AH.7.599-C15 (31/12/2026):** adicionada auditoria da involutividade da ação afim nos registros finitos de segmentos, com retorno dos extremos módulo Z⁴ e permutação involutiva; CI pendente.

**AH.7.600-C15 (01/01/2027):** corrigido o caminho de importação quebrado em AH.594 e adicionada auditoria estática da sintaxe e das dependências locais AH.594–599; CI pendente.

**AH.7.601-C15 (01/01/2027):** adicionada auditoria da independência da partição de suportes em quatro ordens determinísticas de enumeração, comparando classes como conjuntos de chaves geométricas canônicas; CI pendente.

**AH.7.602-C15 (01/01/2027):** adicionada auditoria da independência da união normalizada de intervalos em relação à escolha de qualquer segmento da classe como representante; CI pendente.

**AH.7.603-C15 (01/01/2027):** adicionada auditoria da invariância das uniões normalizadas sob mudanças inteiras do levantamento da âncora, com vetores de translação de magnitudes variadas; CI pendente.

**AH.7.604-C15 (01/01/2027):** adicionada auditoria exata da reversão da orientação e da normalização sob translações inteiras dos levantamentos; CI pendente.

**AH.7.605-C15 (01/01/2027):** adicionada auditoria da invariância da equivalência de suportes sob reversão individual ou simultânea das orientações dos segmentos; CI pendente.

**AH.7.606-C15 (01/01/2027):** separados os níveis de classes de suportes, segmentos não orientados (incluindo deslocamento levantado módulo sinal) e componentes de uniões finitas de intervalos; CI pendente.

**AH.7.607-C15 (01/01/2027):** adicionada enumeração de adjacências colineares candidatas entre pedaços incidentes em classes de extremos na fronteira do cubo, preservando slots de incidência e sem concatenar automaticamente; CI pendente.

**AH.7.608-C15 (01/01/2027):** adicionada auditoria da invariância afim dos candidatos de adjacência na fronteira, incluindo correspondência bijetiva de segmentos e transporte dos slots de incidência; CI pendente.


## Atualização editorial e técnica — 01/01/2027 (AH.7.609–AH.7.674-C15)

O estado mais recente desta linha está documentado no [índice-mestre](indice-mestre.md), com links para os registros individuais. A publicação deve refletir os resultados até AH.7.674, e não parar na AH.7.454 ou na seção 30.175.

- **AH.609–638:** auditorias de suportes, intervalos, germes, extremidades, conjugação M2–M3 e descida ao quociente toroidal. O escopo permanece finito; AH.612 não foi homologada (CI falhou), AH.609–610 têm ressalvas de homologação, e AH.619 foi corrigida após contraexemplo.
- **AH.639–659:** comparação de scaffolds, hiperplanos e vértices; auditoria de deduplicação geométrica. Correção essencial: 64/38 registros correspondem a 56/36 hiperplanos distintos; o histograma corrigido de Δ nos 67 vértices comuns é {−3:5, −2:13, −1:23, 0:23, 1:3}. AH.641–649 não devem ser usados como multiplicidades geométricas sem a correção AH.658–659.
- **AH.660–670:** invariância sob isometrias e transformações afins, separando propriedades métricas e projetivas. Resultados restritos aos domínios e objetos transformados em cada registro.
- **AH.671–674:** os grafos bipartidos finitos de incidência são distinguidos por invariantes combinatórios; a família transportada tem componente principal biconexa, enquanto a padrão possui articulação de grau 7 e uma ponte. Os perfis não são invariantes do complemento topológico.

A próxima etapa é **AH.7.675-C15**, com recálculo independente dos invariantes das duas componentes do grafo de adjacência e transporte sob as 384 isometrias. A torção de Whitehead C15 não é declarada resolvida nesta linha: a classe pertinente ainda precisa ser determinada sob as identificações geométricas apropriadas. Não há alegação de originalidade ou prioridade; os resultados são apresentados com os limites e estados de verificação dos registros.

Consulte o [Capítulo 30 atualizado](docs/pesquisa/30-colagem-integral-fronteira-c15.md), o [índice-mestre](indice-mestre.md) e o [registro AH.7.674-C15](diario_de_pesquisa/etapa-583cz3ah7-674-perfis-locais-graus-articulacao-2027-01-01.md).


## Atualização editorial — AH.7.675-C15 (01/01/2027)

A AH.7.675 recalculou os grafos de adjacência das famílias transportada e padrão e suas imagens sob as 384 isometrias assinadas. A auditoria corrigiu dois erros da AH.657: a contagem de arestas e a identificação das faces do cubo. Com a fronteira geométrica correta, os grafos têm respectivamente 48 nós/30 arestas e 31 nós/156 arestas; cada um possui 384 imagens distintas e estabilizador trivial. A convenção antiga é preservada apenas como histórico (48/27 e 28/110 nós/arestas). A CI `53093932108` foi aprovada.

O resultado é estritamente finito e combinatório; não demonstra equivalência ou não-equivalência topológica global nem resolve a classe de Whitehead pertinente a C15. Consulte o [registro AH.7.675-C15](diario_de_pesquisa/etapa-583cz3ah7-675-c15-invariantes-grafo-adjacencia-isometrias-2027-01-01.md), o [capítulo 30, seção 30.181](docs/pesquisa/30-colagem-integral-fronteira-c15.md) e o [índice-mestre](indice-mestre.md).


## Atualização editorial — AH.7.676-C15 (01/01/2027)

A auditoria independente por determinantes racionais de Cramer reproduziu os grafos da AH.675: transportado 48 nós/30 arestas e padrão 31/156, com coincidência integral dos histogramas de graus e das multiplicidades dos testemunhos. A CI `53094927376` foi aprovada. A primeira execução identificou e corrigiu uma conversão inadequada do lado direito duplicado dos hiperplanos; o resultado final passou sem alterar os dados geométricos da etapa anterior.

O certificado é finito e combinatório; não resolve equivalência topológica global nem a classe de Whitehead pertinente a C15. Consulte o [registro AH.7.676-C15](diario_de_pesquisa/etapa-583cz3ah7-676-c15-auditoria-independente-cramer-2027-01-01.md), o [capítulo 30, seção 30.182](docs/pesquisa/30-colagem-integral-fronteira-c15.md) e o [índice-mestre](indice-mestre.md).


## Atualização editorial — AH.7.677-C15 (01/01/2027)

A análise dos grafos de adjacência identificou 34 triângulos na família transportada e 465 na padrão. As transitividades globais são aproximadamente 0,61818 e 0,65740, respectivamente. A CI `53095673426` aprovou as verificações de contagem e incidência. Esses invariantes distinguem os grafos finitos examinados, sem concluir equivalência ou não-equivalência topológica global. Consulte o [registro AH.7.677-C15](diario_de_pesquisa/etapa-583cz3ah7-677-c15-triangulos-mistura-graus-grafos-2027-01-01.md) e a [seção 30.183](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

- AH.7.678-C15: enumeração e certificação da estrutura de cliques maximais dos grafos de adjacência; CI aprovada. Consulte o [registro de pesquisa](diario_de_pesquisa/etapa-583cz3ah7-678-c15-estrutura-cliques-2027-01-01.md) e o [capítulo 30](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.679-C15 (01/01/2027)

A análise cromática exata dos grafos de adjacência encontrou `χ(G_t)=5` para a família transportada e `χ(G_s)=7` para a padrão. Em ambos os casos, o limite inferior dado por uma clique máxima coincide com o limite superior de uma coloração construída; a verificação DSATUR passou na CI [53096680174](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53096680174). Trata-se de uma distinção combinatória dos grafos finitos desta representação, não de uma conclusão topológica global. A classe pertinente de torção de Whitehead em C15 permanece não determinada. Consulte o [registro AH.7.679-C15](diario_de_pesquisa/etapa-583cz3ah7-679-c15-numero-cromatico-exato-2027-01-01.md) e a [seção 30.185](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.680-C15 (01/01/2027)

A programação dinâmica exata sobre componentes conexas certificou `α(G_t)=43` para o grafo transportado e `α(G_s)=15` para o padrão. Cada um possui exatamente um conjunto independente máximo; as testemunhas foram verificadas. A CI [53097100171](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097100171) passou. Os resultados são combinatórios e restritos aos grafos finitos construídos, sem conclusão topológica global. A classe pertinente de torção de Whitehead em C15 permanece não determinada. Consulte o [registro AH.7.680-C15](diario_de_pesquisa/etapa-583cz3ah7-680-c15-numero-independencia-conjuntos-maximos-2027-01-01.md) e a [seção 30.186](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.681-C15 (01/01/2027)

A análise exata de dominação obteve `γ(G_t)=40` para o grafo transportado e `γ(G_s)=10` para o padrão. As componentes não triviais têm número de dominação 2, com 24 e 21 conjuntos dominantes mínimos; os vértices isolados explicam a diferença entre os valores globais. A CI [53097455561](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097455561) passou. São invariantes dos grafos finitos construídos, sem conclusão topológica global; a classe pertinente de torção de Whitehead permanece não determinada. Consulte o [registro AH.7.681-C15](diario_de_pesquisa/etapa-583cz3ah7-681-c15-invariantes-dominacao-grafos-2027-01-01.md) e a [seção 30.187](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.682-C15 (01/01/2027)

A auditoria exata de conectividade por vértices encontrou conectividade 3 nas duas componentes não triviais dos grafos de adjacência, com exatamente um corte mínimo de três vértices em cada. A CI [53097936512](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097936512) passou. O resultado descreve apenas os grafos finitos da construção, sem conclusão sobre conectividade topológica ou equivalência de nós. Consulte o [registro AH.7.682-C15](diario_de_pesquisa/etapa-583cz3ah7-682-c15-conectividade-vertices-grafos-2027-01-01.md) e a [seção 30.188](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

Pesquisa C15 — última etapa homologada: AH.7.683-C15. A estrutura dos separadores mínimos foi certificada em CI (run 53098534025); ver diário e capítulo 30 para resultados e limites interpretativos.

## Atualização editorial — AH.7.684-C15 (01/01/2027)

A conectividade por arestas foi certificada como 3 nas duas componentes não triviais dos grafos de adjacência, com um único corte mínimo em cada. A CI [53098751375](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53098751375) passou. A análise é combinatória e não conclui equivalência ou inequivalência topológica. Consulte o [registro AH.7.684-C15](diario_de_pesquisa/etapa-583cz3ah7-684-c15-conectividade-arestas-2027-01-01.md) e a [seção 30.190](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.685-C15 (01/01/2027)

A CI [53099422558](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53099422558) confirmou que, em cada componente não trivial, o corte mínimo único de três arestas coincide com a estrela de um vértice de grau 3. O resultado é combinatório e não determina equivalência topológica. Consulte o [registro AH.7.685-C15](diario_de_pesquisa/etapa-583cz3ah7-685-c15-vizinhanca-vertice-isolado-2027-01-01.md) e a [seção 30.191](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.686-C15 (01/01/2027)

A CI [53100070476](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53100070476) certificou que, nos dois grafos, o separador mínimo único por vértices é exatamente a vizinhança do vértice isolado pelo corte mínimo por arestas. Resultado estritamente combinatório. Consulte o [registro AH.7.686-C15](diario_de_pesquisa/etapa-583cz3ah7-686-c15-relacao-cortes-vertices-arestas-2027-01-01.md) e a [seção 30.192](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.687-C15 (01/01/2027)

A CI [53100415493](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53100415493) certificou as decomposições residuais 1+6 e 1+19 após a remoção da vizinhança do vértice isolado. O separador induz uma aresta no grafo transportado e um triângulo no padrão. Resultado combinatório, sem conclusão topológica. Consulte o [registro AH.7.687-C15](diario_de_pesquisa/etapa-583cz3ah7-687-c15-decomposicao-vizinhanca-isolado-2027-01-01.md) e a [seção 30.193](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.688-C15 (01/01/2027)

A CI [53101150870](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53101150870) homologou a decomposição dos graus dos vértices do separador: grau total = incidência com a componente maior + grau interno no separador + adjacência ao vértice isolado. Os perfis diferem entre o grafo transportado e o padrão, mantendo o resultado no âmbito combinatório. Consulte o [registro AH.7.688-C15](diario_de_pesquisa/etapa-583cz3ah7-688-c15-perfil-interface-separador-2027-01-01.md) e a [seção 30.194](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.689-C15 (01/01/2027)

A CI [53101959265](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53101959265) homologou as incidências rotuladas do separador com a componente maior: [6,6,6] no grafo transportado e [10,12,16] no padrão. O resultado permanece estritamente combinatório. Consulte o [registro AH.7.689-C15](diario_de_pesquisa/etapa-583cz3ah7-689-c15-incidencia-rotulada-separador-2027-01-01.md) e a [seção 30.195](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.690-C15 (01/01/2027)

A CI [53102843821](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53102843821) certificou a sobreposição das vizinhanças: no grafo transportado, os três conjuntos de seis vizinhos são idênticos; no padrão, as interseções são 4, 10 e 9, com união de 19 vértices. Resultado combinatório, sem inferência topológica. Consulte o [registro AH.7.690-C15](diario_de_pesquisa/etapa-583cz3ah7-690-c15-sobreposicao-vizinhancas-separador-2027-01-01.md) e a [seção 30.196](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.691-C15 (01/01/2027)

A CI [53103177338](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53103177338) certificou os perfis de multiplicidade [0,0,0,6] no grafo transportado e [0,4,11,4] no padrão, considerando quantos vértices do separador alcançam cada vértice da componente maior. A interseção tripla tem tamanhos 6 e 4. Resultado estritamente combinatório. Consulte o [registro AH.7.691-C15](diario_de_pesquisa/etapa-583cz3ah7-691-c15-multiplicidade-incidencia-separador-2027-01-01.md) e a [seção 30.197](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.692-C15 (01/01/2027)

A CI [53103507727](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53103507727) certificou que ambos os grafos bipartidos de incidência são conexos. O transportado não possui pontes; o padrão possui quatro. A diferença é combinatória e não determina equivalência topológica. Consulte o [registro AH.7.692-C15](diario_de_pesquisa/etapa-583cz3ah7-692-c15-grafo-bipartido-incidencia-2027-01-01.md) e a [seção 30.198](docs/pesquisa/30-colagem-integral-fronteira-c15.md).

## Atualização editorial — AH.7.693-C15 (01/01/2027)

A CI [53103810808](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53103810808) classificou as quatro pontes do grafo bipartido padrão como arestas pendentes, com componentes residuais [1,1,1,1,18]. O transportado não possui pontes. Resultado combinatório. Consulte o [registro AH.7.693-C15](diario_de_pesquisa/etapa-583cz3ah7-693-c15-classificacao-pontes-incidencia-2027-01-01.md) e a [seção 30.199](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.694-C15 (01/01/2027)

A CI [53104453207](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53104453207) homologou a análise dos núcleos bipartidos de incidência sem pontes: 9 vértices e 18 arestas no transportado; 18 vértices e 34 arestas no padrão. Ambos não têm pontes e mantêm perfis de graus diferentes. Resultado combinatório, sem conclusão topológica. Consulte o [registro AH.7.694-C15](diario_de_pesquisa/etapa-583cz3ah7-694-c15-nucleo-incidencia-sem-pontes-2027-01-01.md) e a [seção 30.200](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.695-C15 (01/01/2027)

A CI [53104832955](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53104832955) confirmou que os dois núcleos bipartidos de incidência sem pontes são biconexos: nenhum possui ponto de articulação. Resultado combinatório, sem conclusão topológica. Consulte o [registro AH.7.695-C15](diario_de_pesquisa/etapa-583cz3ah7-695-c15-pontos-articulacao-nucleos-incidencia-2027-01-01.md) e a [seção 30.201](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.696-C15 (01/01/2027)

A CI [53105789289](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53105789289) confirmou conectividade por vértices 3 no núcleo transportado e 2 no padrão. No padrão há dois cortes mínimos de tamanho 2. Resultado combinatório, sem conclusão topológica. Consulte o [registro AH.7.696-C15](diario_de_pesquisa/etapa-583cz3ah7-696-c15-conectividade-vertices-nucleos-2027-01-01.md) e a [seção 30.202](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.697-C15 (01/01/2027)

A CI [53106120451](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53106120451) classificou os dois cortes mínimos de tamanho 2 do núcleo padrão: {S0,S2}, com componentes [1,1,1,1,1,1,10], e {S1,S2}, com componentes [1,1,1,1,1,11]. Resultado combinatório. Consulte o [registro AH.7.697-C15](diario_de_pesquisa/etapa-583cz3ah7-697-c15-classificacao-cortes-minimos-vertices-2027-01-01.md) e a [seção 30.203](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.698-C15 (01/01/2027)

A CI [53106444989](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53106444989) homologou os perfis de folhas dos dois cortes mínimos do núcleo padrão: {S0,S2} deixa seis componentes unitárias e um bloco de tamanho 10; {S1,S2} deixa cinco componentes unitárias e um bloco de tamanho 11. Resultado combinatório, sem conclusão topológica. Consulte o [registro AH.7.698-C15](diario_de_pesquisa/etapa-583cz3ah7-698-c15-perfis-folhas-cortes-minimos-2027-01-01.md) e a [seção 30.204](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.699-C15 (01/01/2027)

A CI [53107101645](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53107101645) confirmou que os dois cortes mínimos do núcleo padrão isolam conjuntos disjuntos: seis vértices no corte {S0,S2} e cinco no corte {S1,S2}. A união contém 11 vértices. Resultado combinatório, sem conclusão topológica. Consulte o [registro AH.7.699-C15](diario_de_pesquisa/etapa-583cz3ah7-699-c15-sobreposicao-conjuntos-folhas-cortes-2027-01-01.md) e a [seção 30.205](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.700-C15 (01/01/2027)

A CI [53107865091](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53107865091) confirmou que quatro vértices do lado L não pertencem a nenhum dos conjuntos de folhas dos cortes mínimos. Todos têm grau 3 e vizinhança {S0,S1,S2}. Resultado combinatório, sem conclusão topológica. Consulte o [registro AH.7.700-C15](diario_de_pesquisa/etapa-583cz3ah7-700-c15-complemento-uniao-folhas-2027-01-01.md) e a [seção 30.206](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


## Atualização editorial — AH.7.701-C15 (01/01/2027)

A CI [53108840111](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53108840111) confirmou três classes de gêmeos verdadeiros no lado L, de tamanhos 4, 5 e 6, com vizinhanças {S0,S1,S2}, {S1,S2} e {S0,S2}. Resultado combinatório, sem conclusão topológica. Consulte o [registro AH.7.701-C15](diario_de_pesquisa/etapa-583cz3ah7-701-c15-classes-gemeos-verdadeiros-2027-01-01.md) e a [seção 30.207](docs/pesquisa/30-colagem-integral-fronteira-c15.md).


Pesquisa C15: AH.7.702 homologada por CI — quociente pelas três classes de gêmeos verdadeiros, com 6 vértices, 7 arestas e perfil de graus [2,2,2,2,3,3].


Pesquisa C15: AH.7.703 homologada por CI — grupo de automorfismos bipartição-preservante do quociente de ordem 2, com quatro órbitas de vértices e quatro de arestas.


Pesquisa C15: AH.7.704 homologada por CI — o quociente possui exatamente 15 árvores geradoras, pelo cofator laplaciano calculado com Bareiss.


Pesquisa C15: AH.7.705 homologada por CI — as 15 árvores geradoras formam 9 órbitas sob o grupo de automorfismos: 3 fixas e 6 pares.


Pesquisa C15: AH.7.706 homologada por CI — na família das 15 árvores geradoras, C0-S2 ocorre em 9 árvores e cada uma das demais seis arestas em 11.


Pesquisa C15: AH.7.707 homologada por CI — classificação dos perfis de graus das 15 árvores geradoras em três perfis globais, com multiplicidades 8, 6 e 1.


Pesquisa C15: AH.7.708 homologada por CI — distribuição dos diâmetros das árvores geradoras: 1 árvore com diâmetro 3, 6 com diâmetro 4 e 8 com diâmetro 5.

Pesquisa C15: AH.7.709 homologada por CI — distribuição das distâncias entre os 15 pares de vértices em cada uma das 15 árvores geradoras: histograma agregado (75, 68, 52, 22, 8) para distâncias 1 a 5; três perfis de árvore.

Pesquisa C15: AH.7.710 homologada por CI — os 15 pares de vértices das árvores geradoras agrupam-se em nove órbitas sob a involução, e cada órbita apresenta perfil de distância uniforme.

Pesquisa C15: AH.7.711 homologada por CI — índices de Wiener das árvores geradoras: 29 (uma), 31 (seis) e 35 (oito), com média 33.

Pesquisa C15: AH.7.712 homologada por CI — perfis de transmissão dos vértices nas 15 árvores geradoras, compatíveis com a involução de AH.703.

Pesquisa C15: AH.7.713 homologada por CI — perfis de excentricidade, raios e centros das 15 árvores geradoras, compatíveis com a involução.

Pesquisa C15: AH.7.714 homologada por CI — todos os 225 pares-árvore têm exatamente um caminho geodésico.

Pesquisa C15: AH.7.715 homologada por CI — cargas geodésicas das arestas nas 15 árvores geradoras, soma global 495.

Pesquisa C15: AH.7.716 homologada por CI — perfis de carga geodésica dos vértices nas 15 árvores geradoras, soma global 270.

Pesquisa C15: AH.7.717 homologada por CI — em cada árvore, soma das cargas das arestas menos soma das cargas dos vértices internos é 15.

Pesquisa C15: AH.7.718 homologada por CI — cargas geodésicas máximas das arestas e suas multiplicidades classificadas nas 15 árvores.

Pesquisa C15: AH.7.719 homologada por CI — cargas geodésicas máximas dos vértices e multiplicidades classificadas nas 15 árvores.

Pesquisa C15: AH.7.720 homologada por CI — incidência entre maximizadores de carga geodésica classificada nas 15 árvores, com exatamente duas incidências por árvore.

Pesquisa C15: AH.7.721 homologada por CI — nove órbitas das 15 árvores geradoras sob a involução, com três estabilizadores de ordem 2 e seis órbitas duplas.

Pesquisa C15: AH.7.722 homologada por CI — subgrafo das arestas máximas é K2 em 9 árvores e P3 em 6, sempre conexo e acíclico.

Pesquisa C15: AH.7.723 homologada por CI — subgrafos maximizadores K2 e P3 têm grupo interno de automorfismos de ordem 2; nove órbitas refinadas.

Pesquisa C15: AH.7.724 homologada por CI — composição das simetrias local e global tem ordens 2, 4 e 6 nas 15 árvores geradoras.


Pesquisa C15: AH.7.725 homologada por CI — componentes não triviais dos grafos de adjacência: (10,30) e (23,156), com postos de ciclo 21 e 134; cada componente tem 384 imagens distintas sob as isometrias assinadas do cubo e estabilizador trivial. Resultado combinatório finito, sem conclusão sobre equivalência topológica ou torção de Whitehead.


Pesquisa C15: AH.7.726 — conjugação afim integral explícita entre os modelos de Bieberbach M2 e M3, por P em GL(4,Z), com PH2=H3P e Pa2=a3; verificação aritmética local e CI 53120392596/53120415614 aprovadas.


Pesquisa C15: AH.7.727 — obstrução exata à conjugação linear integral com origem fixa entre os modelos M1 e M2: todo intertwiner inteiro tem determinante par. Não exclui conjugação afim com translação não nula; CI 53120896972 aprovada.


Pesquisa C15: AH.7.728 — obstrução à conjugação afim completa M1–M2: todo intertwiner linear integral tem determinante par, impossibilitando a parte linear em GL(4,Z), independentemente da translação. CI 53121520432 aprovada.




Pesquisa C15: AH.7.729 — obstrução exata à conjugação afim completa M1–M3: todo intertwiner integral tem determinante par, impossibilitando a parte linear em GL(4,Z), independentemente da translação. CI 53122250879 aprovada.




Pesquisa C15: AH.7.730 — não isomorfismo abstrato dos grupos de Bieberbach M1 e M3: a característica do reticulado de translações exigiria intertwiner unimodular, impossível pela obstrução de determinante par de AH.729. CI 53122406063 aprovada.



Pesquisa C15: AH.7.731 — invariantes algébricos dos modelos M1–M3: centros e derivados de posto 2; abelianização M1 = Z² ⊕ C₂ ⊕ C₂ e M2/M3 = Z² ⊕ C₂; M1 distingue-se dos outros por abelianização. CI 53122700068 aprovada.

Pesquisa C15 — AH.7.732: fatores de Smith de D=[Γ,Γ] em Λ: M1 (2,2), M2/M3 (1,2); Z é primitivo; D∩Z=0 e Λ/(D+Z) ≅ C₂ × C₂, índice 4 em cada modelo. CI 53123270413 aprovada; etapa homologada por CI.



Pesquisa C15: AH.7.733 — série central inferior dos modelos M1–M3: \(\gamma_n=2^{n-2}D\) para \(n\ge2\), fatores sucessivos C₂×C₂; grupos metabelianos, não nilpotentes e residualmente nilpotentes. CI run `53123440552` aprovada.


Pesquisa C15 — AH.7.734: quocientes nilpotentes \(Q_k=\Gamma/2^kD\), classe \(k+1\), camadas centrais \(C_2\oplus C_2\) e derivado \(C_{2^k}\oplus C_{2^k}\). CI run `53132800493` aprovada.


Pesquisa C15 — AH.7.735: centros dos quocientes nilpotentes \(Q_k=\Gamma/2^kD\): \(Z(Q_k)\cong\mathbb Z^2\oplus C_2^2\), nos três modelos.


Pesquisa C15 — AH.7.736: fórmulas explícitas para os centralizadores dos elementos dos quocientes nilpotentes M1–M3.


Pesquisa C15 — AH.7.737: classes de conjugação dos elementos dos quocientes nilpotentes M1–M3.


Pesquisa C15 — AH.7.738: classificação dos subgrupos abelianos maximais dos quocientes nilpotentes M1–M3.


Pesquisa C15 — AH.7.739: quociente pelo centro e interseções dos subgrupos abelianos maximais.


Correção AH.738–739: quociente central generalizado diedral; normalidade dos subgrupos de holonomia somente em k=1.


Pesquisa C15 — AH.7.740: órbitas de conjugação dos subgrupos abelianos maximais em M1–M3.


Pesquisa C15 — AH.7.741: normalizadores e estabilizadores dos subgrupos abelianos maximais.


Pesquisa C15 — AH.7.742: ação dos normalizadores e estrutura dos subgrupos derivados centrais.


Pesquisa C15 — AH.7.743: grupo de automorfismos internos dos normalizadores, isomorfo a C2³.


Pesquisa C15 — AH.7.744: subgrupo de torção característico no centro dos normalizadores e restrições para seus automorfismos.

Pesquisa C15 — AH.7.745: auditoria de consistência das correções dos subgrupos abelianos maximais e quocientes centrais.

Pesquisa C15 — AH.7.746: forma bilinear alternada de comutadores dos normalizadores.

**AH.7.753-C15:** módulo de torções centrais `Hom(V,T) ≅ C₂⁶`; ação da imagem `S₄`/`D₈` e classificação das órbitas. CI dedicada `53125665519` aprovada. A extensão integral completa de `Aut(N_v)` permanece em estudo.

**AH.7.754-C15:** núcleo integral dos automorfismos dos modelos auxiliares: `K ≅ C₂⁶ × C₀`, com `C₀ ≅ C₂² × Γ_w` ou `Γ(2)`, conforme o posto das classes livres de quadrados. CI corrigida `53125836411` aprovada. A extensão final por `G` ainda não tem cisão demonstrada.

### AH.7.760-C15 — decomposição da obstrução de cisão

A análise separa a cisão em duas questões: a extensão quociente por H e o levantamento residual através do núcleo abeliano H. A cisão permanece em aberto; ver capítulo 30, seção 30.265, e diário AH.7.760.

### AH.7.762-C15 — ação residual por conjugação

A imagem da ação em C₀/Γ(2) é S₃ nos casos não triviais dos modelos codificados, homologada por CI (run 53127179729). A ação sobre o subgrupo infinito Γ(2) permanece aberta. Ver capítulo 30, seção 30.267.

### AH.7.763-C15 — núcleo V₄ da ação residual

Nos casos não triviais, a ação em C₀/Γ(2) tem núcleo V₄ e imagem S₃, com verificação CI aprovada (run 53127275346). Isso não determina a ação no subgrupo infinito Γ(2). Ver capítulo 30, seção 30.268.

- AH.7.766-C15: centralizador da ação residual de S₃ em GL(R) — resultado trivial homologado pela CI `53127938713`.
- AH.7.767-C15: normalizador da ação residual de S₃ em GL(R) igual à imagem S₃ (ordem 6), CI `53128168444` aprovada.
- AH.7.768-C15: `End_{S3}(R) ≅ F₂ × F₂`; quatro idempotentes e decomposição residual intrínseca, CI `53128336351` aprovada.
- AH.7.769-C15: estabilizador dos fatores residuais igual a S₃ e Aut_{S₃}(R) trivial; CI `53128590367` aprovada após correção.
- AH.7.770-C15: ação residual fatorada por S₄/V₄ ≅ S₃, seis fibras de tamanho quatro, CI `53128818032` aprovada.
- AH.7.771-C15: Hom_{S3}(V4,R) ≅ F2, com apenas mapa nulo e identificação natural, CI `53128966689` aprovada.
- AH.7.772-C15: quatro complementos de V4 em S4, conjugação simplesmente transitiva por V4; CI `53129378325` aprovada.
- AH.7.773-C15: H^n(S3,V_nat)=0 para todo n≥0, CI `53129404788` aprovada.
- AH.7.774-C15: H^n(S3,R) ≅ F2 para todo n≥0, contribuição da reta trivial; CI `53129547762` aprovada.
- AH.7.775-C15: duas classes em H²(S3,F2), split C2×S3 e não split C3 ⋊ C4; CI `53129788297` aprovada.
- AH.7.776-C15: duas classes em H²(S3,R), extensão cindida de ordem 48 e não cindida de ordem 48, CI `53130068484` aprovada.
- AH.7.777-C15: classe não nula detectada em cada C2 de reflexão e nula em C3; CI `53130168252` aprovada.
- AH.7.778-C15: restrição a C2 de reflexão, índice 3, injeta em H²(S3,F2); CI `53130314016` aprovada.
- AH.7.779-C15: cisão da extensão residual equivale à cisão da restrição a qualquer C2 de reflexão; CI `53130443639` aprovada.
- AH.7.780-C15: três Sylow-2 D8 conjugados em S4, índice 3; restrição 2-primária condicional; CI `53130649026` aprovada.
- AH.7.783-C15: ação de S4 sobre V4 tem imagem GL(2,2)≅S3; restrições locais compatíveis; CI `53131275927` aprovada.
- AH.7.784-C15: pré-imagens dos Sylow intersectam em π⁻¹(V4) e geram E; colagem exige anular núcleo do amalgamado; CI `53131378709` aprovada.
- AH.7.786-C15: grafo quociente Bass–Serre é ciclo de seis arestas, Betti₁=1; CI `53131631733` aprovada.
- AH.7.785-C15: ker(D8 *_V4 D8 → S4) ≅ Z; cisão equivale a anular o gerador; CI `53131677995` aprovada.
- AH.7.787-C15: árvore geradora de cinco arestas deixa uma corda, geradora do núcleo cíclico; CI `53131956988` aprovada.
- AH.7.788-C15: gerador explícito do núcleo amalgamado w=(ba)³, CI `53132176981` aprovada.
- AH.7.734-C15: CI `53132800493` aprovada após falha inicial `53123518903`.
- AH.7.760-C15: redução estrutural sem CI própria; não homologada por CI.
- AH.7.789-C15: CI 53135206283 aprovada; levantamentos integrais nos modelos auxiliares e variação amostral por C0; não confundir com a colagem original C15.
- AH.7.790-C15: CI `53135972412` aprovada; seção integral S4→Aut(N_v) nos modelos auxiliares M1 (k=1…8) e M2/M3 (k=2…8). Não identifica a colagem original C15 nem determina Wh(C15).
- AH.7.791-C15: CI 53136421356 aprovada; 512 seções de S4 em 8 órbitas livres sob H nos modelos auxiliares; C0 e Wh(C15) não classificados.
- AH.7.792-C15: CI 53137238678 aprovada; amostra de 144 elementos integrais de C0 por caso de posto um induz imagem V4 nas oito órbitas de H. Resultado amostral; ação integral completa de C0 ainda não classificada.
- AH.7.793-C15: CI 53137462110 aprovada; Gamma(2) age trivialmente nas oito órbitas H; ação residual C0/Gamma(2) tem imagem V4 e núcleo de ordem 2.
- AH.7.794-C15: CI 53137692349 aprovada; V4 tem duas órbitas livres de tamanho 4 nas oito classes H; exatamente duas classes de seções sob conjugação por K nos modelos auxiliares estudados.
- AH.7.795-C15: CI 53138208326 aprovada; nos 21 casos S4, as duas classes de seções sob K permanecem distintas e fixas sob a ação de todo Aut(N). Casos D8 ainda pendentes.
- AH.7.796-C15: CI 53138938435 aprovada; busca limitada em M2/M3, k=1 encontrou 1024 seções D8 e 32 órbitas H de tamanho 32. Ação de Gamma(2) e completude ainda abertas.
- AH.7.796-C15: CI 53139003975 aprovada; busca limitada nos casos D8 M2/M3, k=1, encontrou 1024 seções e 32 órbitas H por modelo. Resultado não exaustivo devido ao limite |Uij|≤2.
- AH.7.797-C15: CI 53139246898 aprovada; geradores de Gamma(2) levam seções para fora da amostra D8 limitada. AH.796 não é exaustiva; a ação integral completa permanece em aberto.
- AH.7.797-C15: CI 53139365441 aprovada; a busca D8 limitada da AH.796 não é invariante por Gamma(2) (gerador superior: 16/32 imagens dentro; inferior: 0/32). A classificação global permanece aberta.
- AH.7.798-C15: CI 53139932105 aprovada; levantamentos individuais D8 parametrizados por cosets integrais U≡[[1,0],[1,1]] mod 2 e τ∈F₂⁶. Classificação de seções completas ainda aberta.
- AH.7.799-C15: CI 53140327813 aprovada; 1024 seções D8 verificadas em cada modelo M2/M3, k=1, dentro da janela |Uij|≤2. Classificação integral global e cisão continuam abertas.
- AH.7.800-C15: CI 53140688176 aprovada; classificação exata das involuções no bloco livre do D8. A relação completa nos blocos finitos/twists ainda não foi resolvida.
- AH.7.801-C15: CI 53141033606 aprovada; nenhum dos 4096 pares de twists resolve SRSR=1 na fibra U_r=U_s=T, em M2/M3, k=1. Outras involuções X permanecem em aberto.
- AH.7.802-C15: CI 53141364070 aprovada; a reflexão explícita admite 512 pares de twists válidos em cada M2/M3 (fibra afim dimensão 9). Classificação global e cisão continuam abertas.
- AH.7.803-C15: CI 53141627443 aprovada; comparação exata das fibras afins M2/M3: 512 pontos cada, direções distintas que geram F₂¹² e interseção de 64 pontos. Resultado restrito à fibra escolhida.
- AH.7.804-C15: CI 53141878404 aprovada; interseção afim M2/M3 explicitada por base de dimensão 6 e seis equações lineares independentes. Escopo restrito à fibra da AH.802.
- AH.7.805-C15: CI 53142206795 aprovada; fibras de twists M2/M3 equivalentes por transformação afim abstrata GL(6,2)×GL(6,2). Não implica equivalência de grupos nem topológica.
- AH.7.806-C15: CI 53142626535 aprovada; a equivalência da AH.805 não é realizada pela ação natural de Isom(β) em Hom(V,T), mesmo escolhendo ações independentes nos dois fatores. Não exclui equivalências integrais mais amplas.
- AH.7.807-C15: CI 53142937358 aprovada; C0 age trivialmente no módulo H=Hom(V,T), fixando todos os 64 twists nos 24 casos M1–M3, k=1…8. A ação sobre seções completas permanece em aberto.
- AH.7.808-C15: CI 53143369645 aprovada; 20 elementos amostrados de Γ(2) preservam as relações D8 em 1024 seções por modelo M2/M3, k=1. Classificação integral completa permanece aberta.
- AH.7.809-C15: CI 53143775514 aprovada; duas assinaturas de traço/determinante (512 seções cada) na amostra D8 M2/M3, k=1. Invariantes necessários, não classificação completa sob Γ(2).
- AH.7.810-C15: CI 53144047382 aprovada; nove invariantes conjuntos refinam a coleção enumerada em três assinaturas (256/256/512) para M2/M3, k=1. Não são invariantes completos sob Γ(2).
- AH.7.811-C15: CI 53144499659 aprovada; tipos espectrais em M2/M3, k=1: 512 pares (elíptica, reflexão) e 512 (reflexão, reflexão). Não é classificação integral de conjugação.
- AH.7.812-C15: CI 53144866335 aprovada; dimensões dos centralizadores racionais simultâneos 2/2/1 nas três assinaturas. Centralizador integral completo nas duas classes de dimensão 2 ainda requer análise diofantina.
- AH.7.813-C15: CI 53145306172 aprovada; centralizadores integrais classificados nas três assinaturas de M2/M3, k=1: {±I,±A} nas duas classes de reflexão e {±I} na terceira. Não classifica órbitas completas sob Γ(2).
- AH.7.814-C15: CI 53145882683 aprovada; estabilizador de cada par de matrizes sob Γ(2) é {±I} nos 2048 casos enumerados. Não classifica órbitas nem estabilizadores das seções completas.
- AH.7.815-C15 (corrigida): CI 53146889088 aprovada; incluída a componente de determinante −1 de Γ(2). Os 16 pares distintos dividem-se em 4 órbitas modulares de tamanho 4 nos módulos 4 e 8; limite inferior de 4 classes integrais na coleção.
- AH.7.816-C15 (corrigida): CI 53146988637 aprovada; com a imagem completa de Γ(2), a partição dos 16 pares em 4 órbitas modulares de tamanho 4 persiste nos módulos 16 e 32. Não prova equivalência integral dos pares no mesmo bloco.


**Errata AH.815–816:** incluída a componente de determinante −1 de Γ(2); contagens corrigidas para 4 órbitas modulares de tamanho 4.
- AH.7.817-C15: CI 53147648524 aprovada; os 16 pares enumerados em M2/M3, k=1, formam exatamente 4 órbitas integrais sob Γ(2), cada uma com 4 pares; conjugadores explícitos foram encontrados na caixa de entradas [-8,8]. Resultado restrito à coleção finita.
- AH.7.818-C15: CI 53148045662 aprovada; 64 conjugações cruzadas explícitas M2–M3, quatro componentes de 4+4 pares. As quatro órbitas enumeradas correspondem uma a uma; não implica equivalência dos grupos completos.
- AH.7.819-C15: CI 53148739876 aprovada; mapas quadráticos M2→M3 verificados em k=1,2,3, produzindo isomorfismos dos grupos finitos de classe dois de ordem 128. Não estabelece isomorfia integral dos grupos completos.
- AH.7.820-C15: CI 53149127162 aprovada; fibras dos levantamentos quadráticos M2→M3 uniformes: k=1, 1 escolha central por isometria; k=2,3, 8 escolhas. Não prova levantamento integral.
- AH.7.821-C15: auditoria da tentativa restrita aos cochains quadráticos canônicos; CI 53150165543 concluída com sucesso. A busca restrita não decide existência de seção. A formulação com correções lineares independentes e a conclusão para os quocientes finitos pertencem à AH.7.822.
- AH.7.822-C15: CI 53151225976 aprovada; seções globais encontradas para os quocientes finitos de classe dois M2/M3, k=1,2,3. A cisão integral continua em aberto.
- AH.7.823-C15: C₀→C₀/Γ(2) cindida explicitamente e homologada (CI 53151906362); a extensão integral total permanece sem decisão.
- AH.7.824-C15: CI 53152377342 aprovada. Auditoria da fibra de reflexão D8: 512 pares satisfazem apenas SRSR=1, mas nenhum levantamento nessa fibra satisfaz R⁴=1 ou S²=1; as 512 soluções não são seções D8. AH.802–AH.806 corrigidas quanto ao escopo.
- AH.7.825-C15: CI 53153103918 aprovada; testemunhas explícitas de seções integrais D8 para M2/M3, k=1. Com AH.790, a extensão integral dos modelos auxiliares M1–M3 cinde em k=1,…,8. A identificação com a colagem C15 e Wh(C15) permanecem em aberto.
- AH.7.826–827-C15: CI aprovadas. Classificadas as seis classes de reflexão de Γ(2); demonstrado que os blocos de reflexão das AH.802 e AH.825 são conjugados por G=[[-3,-2],[2,1]], apesar da falha da fibra AH.802 com U_r fixo.
- AH.7.828-C15: CI 53154462262 aprovada. Seção D8 integral transportada para X_bad com U′r=[[-3,-2],[5,3]], U′s=[[1,0],[-3,-1]]; demonstra que a falha AH.802 é específica de U_r=T.
- Errata AH.7.827–829-C15: na relação D8 o produto de reflexão é X=U_sU_r, não U_sU_r⁻¹. As reflexões AH.802 e AH.825 são de classes distintas sob Γ(2), logo a seção AH.825 não se transporta à AH.802 pelo núcleo residual. A distribuição corrigida das 1024 seções limitadas é 256 em X=I, 256 em X=−I e 256 em cada uma de duas classes de reflexão (CI 53154957771).

**Atualização editorial 014 (01/01/2027):** foi demonstrada uma isotopia ambiente explícita em R³ para um modelo normal-form de Reidemeister III: F_t(x,y,z)=(x,y+t z(z−1)/2,z), cuja inversa também é explícita. A projeção tem as ordens AC–BC–AB e AB–BC–AC em lados opostos de t=0, enquanto os três fios permanecem em alturas distintas. A correspondência exata com o SVG ilustrativo e a versão com suporte compacto/fronteira fixa continuam como obrigações separadas. Ver [Capítulo 33](docs/pesquisa/33-modelo-espacial-explicito-reidemeister-III.md).

**Atualização editorial 015 (01/01/2027):** Reidemeister III ganhou uma realização local por campo suave compacto-suportado, cujo fluxo fixa ponto a ponto a fronteira do bloco K=[−3/2,3/2]×[−2,2]×[−2,2] e executa o modelo normal-form no sub-tangle central. A correspondência exata com TN-V-008 permanece pendente. Ver [Capítulo 33, seção 33.5](docs/pesquisa/33-modelo-espacial-explicito-reidemeister-III.md).

**Atualização editorial 016:** a auditoria do TN-V-008 recalculou as seis interseções dos dois painéis diretamente dos caminhos SVG e corrigiu a coordenada B–C After. O certificado planar não é apresentado como prova de isotopia ambiente da figura. Ver [Capítulo 34](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md).

**Atualização editorial 017:** foi removida do verificador geométrico uma asserção duplicada que ainda referenciava a antiga coordenada de B–C After no TN-V-008. O inventário do Volume I foi sincronizado para 34 capítulos. A revisão permanece limitada à auditoria planar; não declara provada a isotopia direta entre os painéis SVG.

**Atualização editorial 018:** foi corrigida a inconsistência entre as seções 33.5 e 33.7: o Capítulo 33 agora contém integralmente a construção do campo compacto-suportado e a prova de fixação da fronteira, sem alegar que isso já identifica a isotopia com os caminhos específicos do TN-V-008.


**AH.7.830 — TN-V-008:** auditoria racional exata dos extremos e dos cruzamentos; CI dedicada `53189842166` aprovada para os certificados aritméticos. A ordem dos extremos é preservada, mas não há alinhamento afim global nem interpolação poligonal relativa aos extremos demonstrada. A isotopia normal-form do Capítulo 33 continua distinta da identificação com os caminhos SVG. Ver [Capítulo 34, seção 34.7](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md) e [diário AH.7.830](diario_de_pesquisa/etapa-583cz3ah7-830-tn-v-008-auditoria-extremos-interpolacao-poligonal-2027-01-01.md).


**AH.7.831 — TN-V-008:** construída e certificada uma correspondência PL entre discos abstratos com seis extremos marcados, preservando a ordem cíclica. Isso não é ainda uma interpolação das poligonais SVG nem uma isotopia ambiente. Ver [Capítulo 34, seção 34.8](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md) e [diário AH.7.831](diario_de_pesquisa/etapa-583cz3ah7-831-tn-v-008-correspondencia-pl-fronteira-marcada-2027-01-01.md).

**AH.7.832 — TN-V-008:** construídos colares poligonais concretos nos dois painéis e cartas PL para um disco-modelo comum, com seis extremos marcados e contenção exata dos fios. Isso ainda não é uma isotopia entre as poligonais. Ver [Capítulo 34, seção 34.9](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md) e [diário AH.7.832](diario_de_pesquisa/etapa-583cz3ah7-832-tn-v-008-cartas-pl-colares-2027-01-01.md).

**AH.7.833 — TN-V-008:** as seis poligonais foram transportadas exatamente para o mesmo disco-modelo por subdivisão racional dos segmentos e cartas afins por triângulo. Os dados dos dois estados agora podem ser comparados no mesmo domínio; ainda não há isotopia entre eles. Consulte o [Capítulo 34, seção 34.10](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md) e o [diário AH.7.833](diario_de_pesquisa/etapa-583cz3ah7-833-tn-v-008-transporte-pl-disco-comum-2027-01-01.md).

**AH.7.834 — TN-V-008:** formulada uma candidata PL de extremos fixos e reduzida a análise dos cruzamentos a um conjunto finito de polinômios de evento de grau no máximo dois. Ainda não há prova de isotopia. Consulte o [Capítulo 34, seção 34.11](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md) e o [diário AH.7.834](diario_de_pesquisa/etapa-583cz3ah7-834-tn-v-008-reducao-semialgebrica-2027-01-01.md).

**AH.7.835 — TN-V-008:** rotina de isolamento exato das raízes dos eventos da candidata PL adicionada; a classificação das raízes ainda não certifica uma isotopia. Consulte [Capítulo 34, seção 34.12](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md).

**AH.7.836 — TN-V-008:** teste exato das células racionais entre eventos adicionado; instantes algébricos e levantamento espacial continuam pendentes. Consulte [Capítulo 34, seção 34.13](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md).

**AH.7.837 — TN-V-008:** classificador algébrico de eventos de segmentos adicionado; a conclusão sobre isotopia continua em aberto. Consulte [Capítulo 34, seção 34.14](docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md).

**AH.7.838 — TN-V-008:** agrupamento algébrico exato de eventos simultâneos implementado, sem alegação de isotopia concluída.

**AH.7.839 — TN-V-008:** teste algébrico exato de incidência nos segmentos finitos implementado; isotopia continua em aberto.

**AH.7.840 — TN-V-008:** grafo global de incidências finitas implementado; isotopia ainda não certificada.

**AH.7.841 — TN-V-008:** auditoria exata de interseção de segmentos finitos em cada raiz candidata implementada; CI pendente. Nenhuma conclusão de isotopia.

**AH.7.842 — TN-V-008:** deduplicação exata de eventos por par de segmentos e instante algébrico, com auditoria de polinômios identicamente nulos; CI pendente. Isotopia não certificada.

**AH.7.843 — TN-V-008:** análise por projeção e células racionais para pares persistentemente colineares implementada; CI `53193372882` pendente. Isotopia ambiente continua sem certificação.


**AH.7.842 — CI aprovada (`53193236660`):** 394 pares, 214 grupos de eventos, nenhum par com orientação identicamente nula e nenhum contato/interseção de segmentos finitos nos eventos classificados. A AH.843 é uma verificação de contingência para o caso de colinearidade persistente, não uma nova evidência de isotopia.


**AH.7.843 — CI aprovada (`53193372882`):** zero pares persistentemente colineares, zero células projetadas. O resultado fecha apenas a verificação de contingência para os dados atuais; a isotopia ambiente e o levantamento de alturas permanecem abertos.


**AH.7.844 — síntese TN-V-008:** criado verificador que reexecuta e reconcilia os certificados AH.841, AH.836 e AH.843. A síntese é uma auditoria de consistência entre rotinas, não uma prova de isotopia. CI própria pendente de confirmação.


**AH.7.844 — CI aprovada (`53193746538`):** a síntese reexecutou os verificadores de eventos finitos, células racionais e colinearidade persistente, confirmando os invariantes esperados. Isotopia ambiente permanece sem certificação.


**AH.7.845 — reconciliação de eventos TN-V-008:** compara o ledger global de instantes algébricos com o ledger local por par de segmentos. A distinção entre 108 instantes e 214 grupos locais é explicitada; CI própria pendente.


**AH.7.846 — ledger global de eventos simultâneos TN-V-008:** consolida registros de determinantes por instante algébrico e registra os tipos de pares de fios envolvidos. Um instante algébrico compartilhado não é automaticamente uma incidência geométrica. CI pendente.


**AH.7.845 — CI aprovada (`53193945115`):** reconciliação confirmada entre 108 instantes algébricos globais e 214 grupos locais par-segmentos/instante. A exaustividade do inventário e a isotopia continuam em aberto.


**AH.7.846 — CI aprovada (`53194068459`):** os 108 clusters de instantes algébricos envolvem, cada um, apenas um tipo de par de fios. O resultado descreve o ledger de determinantes, não certifica ausência de incidências geométricas globais nem isotopia.


**AH.7.847 — reconciliação global/segmentos finitos TN-V-008:** reexecuta o ledger de instantes globais e a auditoria de interseções finitas. A etapa verifica concordância dos certificados existentes, sem alegar exaustividade ou isotopia. CI pendente.


**AH.7.847 — CI aprovada (`53194250454`):** reconciliação entre 214 registros de determinantes e 214 testes de segmentos finitos sem interseção, em 108 instantes globais e 130 chaves de pares. Não prova exaustividade nem isotopia.

**AH.7.848 — em verificação:** alinhamento PL explícito da fronteira com os seis extremos marcados, por triangulação em leque; a interpolação interior e a isotopia permanecem em aberto.


**AH.7.848 — CI aprovada (`53194447272`):** homeomorfismo PL explícito da fronteira do retângulo, estendido por triangulação em leque, alinhando os seis extremos marcados. O certificado não constrói a isotopia dos fios internos.


**AH.7.849 — CI aprovada (`53194618353`):** auditoria de auto-interseções da candidata PL linear. Foram examinados 169 pares de segmentos não adjacentes, com 34 intervalos de eventos e 67 amostras racionais sem auto-interseção própria. Os instantes algébricos críticos ainda não estão classificados; não é certificado de isotopia.


**AH.7.850 — CI aprovada (`53194804431`):** classificação exata de 59 registros par-evento de auto-interseção. Nenhum padrão de cruzamento próprio foi detectado nos instantes algébricos classificados. O teste de contato de extremos ainda não foi implementado; não é certificado completo de simplicidade nem de isotopia.


**AH.7.851 — CI aprovada (`53194987674`):** classificação exata de incidência nos 59 registros par-evento algébricos da lista atual. Zero cruzamentos próprios, contatos extremo-segmento, candidatos a sobreposição ou segmentos degenerados. A exaustividade da lista de eventos e a isotopia permanecem questões distintas.


**AH.7.852 — CI aprovada (`53195167228`):** auditoria exata de 169 pares de segmentos não adjacentes, 59 raízes isoladas e 283 células temporais abertas. Zero cruzamentos próprios nas células e zero interseções nos diagramas extremos. Em conjunto com AH.851, o inventário atual não apresenta auto-interseções dos fios; isso não prova a exaustividade global nem a isotopia ambiente.


**AH.7.853 — CI aprovada (`53195393518`):** separação algébrica certificada de 59 raízes distintas e cobertura de 228 células temporais abertas para pares de segmentos não adjacentes do mesmo fio. Zero cruzamentos próprios e zero orientações persistentemente nulas. O resultado fortalece a auditoria de auto-interseção individual, sem resolver eventos entre fios nem isotopia ambiente.


**AH.7.854 — em diagnóstico, ainda não homologada:** a primeira auditoria inter-fios encontrou incidências em extremos de segmentos e mudanças de cruzamento por par de segmentos. É necessário agrupar incidências simultâneas e deduplicar os pontos geométricos nos vértices PL antes de concluir se os cruzamentos entre fios são preservados. Nenhuma conclusão de isotopia foi extraída.


**AH.7.855 — censo geométrico nos extremos homologado:** a CI `53196100980` confirmou um ponto geométrico único para cada par de fios nos dois diagramas extremos. A contagem inicial A–C precisa considerar um cruzamento situado em vértice PL, representado por dois pares de segmentos adjacentes. A auditoria intermediária AH.854 continua em aberto; não há prova de isotopia ambiente.


**AH.7.856 — agrupamento algébrico homologado:** a CI `53196252523` agrupou os eventos de 394 pares de segmentos em 108 instantes algébricos globais. Cinco instantes apresentaram contatos finitos, com 10 incidências segmentares reduzidas a 5 pontos geométricos únicos (3 A–C, 2 B–C). Em cada ponto, duas incidências representam a mesma passagem por vértice PL. Isso explica parte das mudanças segmentares da AH.854, mas não certifica a preservação do diagrama em todo o intervalo.


**AH.7.857 — censo das células abertas:** CI `53196507539` aprovada. As 108 raízes globais delimitam 109 células; em uma amostra racional de cada célula, os três pares de fios têm exatamente um ponto geométrico de cruzamento, com uma incidência segmentar por par. A conclusão é restrita às amostras exatas, não à constância em toda a célula, à informação over/under ou à isotopia ambiente.


**AH.7.858 — levantamento espacial homologado:** CI `53196742957` (success). A execução revalidou a ausência de auto-interseções nos pares não adjacentes e classificou os eventos algébricos de auto-incidência; auditou ainda 32 pares adjacentes e 28 instantes de colinearidade, sem retorno, sobreposição ou degeneração. Com alturas constantes `z_A=2`, `z_B=1`, `z_C=0`, a ordem A>B>C é estrita em todo o parâmetro. A candidata PL levantada é uma família de embeddings do tangle com extremos fixos e admite extensão ambiente relativa aos extremos. A conclusão limita-se à candidata explicitamente construída.


**AH.7.859 — ponte combinatória Capítulo 33 / TN-V-008:** CI `53196999467` aprovada. O painel Before do SVG corresponde à forma normal em `t=+1/4`, e o painel After em `t=-1/4`, com a mesma ordem de cruzamentos por fio e a mesma relação over/under A>B>C. A sequência temporal do SVG é inversa à convenção do parâmetro no Capítulo 33. A correspondência é combinatória, não uma conjugação ambiente ponto a ponto.


**Resultado CI AH.7.860:** execução `53197323811` concluída com sucesso. Nos painéis Before e After, os três cruzamentos rotulados AB, AC e BC têm sistemas locais de rotação cíclica compatíveis com os do modelo normal-form do Capítulo 33, por comparação exata das quatro semirretas incidentes. A comparação preserva a orientação do plano (admite apenas rotação cíclica, não reversão). Isso confirma a equivalência combinatória local das vizinhanças de cruzamento, em complemento à ordem dos cruzamentos e aos dados over/under certificados em AH.859.

**Limite:** a verificação local não constrói um homeomorfismo PL global do disco que identifique simultaneamente os seis caminhos, nem uma isotopia relativa à fronteira. Portanto, a correspondência geométrica global entre o SVG e a forma normal continua pendente.

- **AH.7.861 — homologada como obstrução planar:** CI `53197578479` (success). Nos dois painéis há 9 vértices e 9 arestas; os sistemas locais de rotação e a ordem dos seis extremos coincidem, mas a incidência rotulada dos nove trechos muda. Não existe homeomorfismo planar que preserve simultaneamente os fios A/B/C e as identidades dos cruzamentos AB/AC/BC. Isso é esperado: Reidemeister III é um movimento em 3D, não uma isotopia planar dos grafos projetados rotulados. Próxima direção: ponte tridimensional direta, não equivalência planar rotulada.

- **AH.7.862 — homologada:** CI `53197831267` (success). No modelo normal-form, (x_{AB}=0), (x_{AC}=t), (x_{BC}=t/2); os três cruzamentos projetados coincidem em (t=0), mas os pontos espaciais têm alturas 1, 0 e −1 e permanecem distintos. A transformação ambiente explícita tem jacobiano 1 e leva (C_0) a (C_t). O evento triplo é apenas da projeção. Não há identificação ponto a ponto com as poligonais SVG.

- **AH.7.863 — homologada:** CI `53198033894` (success). Foram obtidas seis reparametrizações PL estritamente crescentes, pareando os extremos marcados e os dois cruzamentos rotulados de cada fio nos painéis Before/After com a forma normal do Capítulo 33. O resultado é uma correspondência paramétrica individual dos arcos; não é equivalência planar global nem conjugação ambiente ponto a ponto.

- **AH.7.864 — homologada:** CI `53198252575` (success). Os seis eventos de cruzamento dos painéis Before/After foram verificados no modelo normal-form: os dois ramos de cada par chegam à mesma coordenada projetada, mantendo alturas distintas e ordem A>B>C. Certifica compatibilidade tridimensional do esqueleto de eventos, não um mapa dos arcos completos nem conjugação ambiente global.

- **AH.7.865 — homologada:** CI `53198455288` (success). As reparametrizações da AH.863 foram estendidas a todos os vértices das seis poligonais transportadas (76 vértices). Cada mapa individual é PL, estritamente crescente, preserva os extremos marcados e os dois cruzamentos rotulados. Isso fornece homeomorfismos PL individuais dos arcos para os arcos da forma normal; não um mapa comum do disco nem uma conjugação ambiente.

- **AH.7.866 — homologada como auditoria/retificação:** CI `53198725567` (success). A transformação (F_t) da forma normal fixa os extremos de A e B, mas desloca os dois extremos compactos de C por ((0,t,0)). Logo, AH.862 prova isotopia ambiente da configuração não marcada, não relativa aos seis extremos. A isotopia relativa à fronteira da AH.858 é uma construção separada.

- **AH.7.867 — homologada:** CI `53199263544` (success). A correção (\widetilde F_t(x,y,z)=(x,y+t(1-4x^2)z(z-1)/2,z)) fixa os seis extremos marcados, tem jacobiano 1 e inversa explícita. A imagem de C é (C_t(x)=(x,-x+t(1-4x^2),-1)). Para (t=\pm1/4), os três cruzamentos projetados são distintos e os dois eventos AC/BC são interiores. É uma família ambiente relativa aos seis extremos para o novo modelo corrigido; não está identificada com o SVG TN-V-008.

- **AH.7.868 — homologada:** CI `53199919302` (success). Para todo (t\in[-1/4,1/4]), os pares AC e BC têm exatamente um cruzamento projetado no intervalo aberto, e AB tem um em (x=0). A ordem é (x_{AC}<x_{BC}<0) para (t<0), (0<x_{BC}<x_{AC}) para (t>0), e os três coincidem em (t=0). A monotonicidade estrita e os limites nos extremos provam a unicidade para todo parâmetro; as inclinações certificam transversalidade. Os níveis (z=1,0,-1) mantêm os fios separados em 3D.

- **AH.7.869 — homologada:** CI `53200252729` (success). Para ambos os painéis, os sinais orientados (operatorname{sgn}\det(v_a,v_b)) coincidem entre SVG e forma normal: AB (+1), AC (-1), BC (-1). A hierarquia de alturas é A>B>C. Com AH.859 e AH.868, isso confirma concordância combinatória orientada dos diagramas (ordem dos cruzamentos, sinais e over/under), mas não uma conjugação ambiente ponto a ponto.

- **AH.7.870 — homologada:** CI `53200482435` (success). Consolida a assinatura orientada dos dois diagramas extremos TN-V-008 e da forma normal corrigida: ordem de Gauss rotulada coincide em cada painel; sinais orientados AB (+1), AC (-1), BC (-1); hierarquia over/under A>B>C. A ordem dos eventos se inverte em cada fio entre Before e After. É certificado dos dados combinatórios dos diagramas extremos, não uma conjugação ambiente ponto a ponto. A isotopia ambiente da candidata PL explícita permanece o resultado separado AH.858.

- **AH.7.871 — homologada:** CI `53200695244` (success). Para cada painel e cada fio A/B/C, foi construída uma aplicação PL crescente do intervalo de parâmetros que leva os quatro marcos ordenados (extremo inicial, dois cruzamentos rotulados, extremo final) da poligonal transportada do SVG aos marcos correspondentes da poligonal-alvo corrigida. As três inclinações de cada mapa são estritamente positivas. Isso dá equivalências PL individuais dos arcos, preservando orientação, extremos e cruzamentos rotulados. **Não** prova extensão conjunta a um homeomorfismo ambiente da 3-bola.

- **AH.7.872 — homologada:** CI `53200945349` (success). Os seis extremos marcados mantêm seus rótulos e pareamentos entre os painéis, mas suas coordenadas na carta do SVG transportado diferem das coordenadas normalizadas da forma normal corrigida. Logo, a identidade da carta não pode ser usada como mapa de fronteira. Isso não é obstrução a um homeomorfismo: exige incorporar uma aplicação PL explícita de fronteira marcada. AH.831 fornece um mapa abstrato de discos, cuja compatibilidade com os caminhos e com a realização 3D ainda precisa ser demonstrada.

- **AH.7.873 — homologada:** CI `53201235076` (success). Foi construído um mapa PL entre discos usando os seis extremos reais do SVG, na ordem (R_B,R_A,R_C,L_B,L_A,L_C), e os seis pontos normalizados da forma normal. Os polígonos são fracamente convexos; no Before há um trio consecutivo colinear, tratado explicitamente. Os seis triângulos de cada leque são não degenerados e têm orientação consistente; todas as razões de determinantes afins são positivas. O mapa leva os seis extremos aos correspondentes e preserva orientação. Ainda não mapeia necessariamente os caminhos completos dos três fios nem fornece extensão ambiente 3D.

- **AH.7.874 — homologada:** CI `53201644220` (success). A compatibilidade dos seis extremos foi verificada na carta do disco comum usada por AH.871. O mapa PL em leque nessa carta tem seis determinantes estritamente negativos e razões afins positivas; A, B e C têm correspondências exatas (L_A\to R_A), (L_B\to R_B), (L_C\to R_C) nos dois painéis. A primeira execução revelou que a carta do SVG bruto (AH.873) não pode ser confundida com a carta transportada ao disco comum (AH.871); a transição entre elas ainda precisa ser composta explicitamente. O teste não certifica compatibilidade dos traços interiores nem extensão ambiente 3D.

- **AH.7.875 — homologada:** CI `53201799320` (success). Foi construída a transição PL da carta de fronteira do SVG bruto (AH.873) para a carta do disco comum (AH.874), nos painéis Before e After. Os seis vértices marcados mantêm a ordem (R_B,R_A,R_C,L_B,L_A,L_C); os polígonos são fracamente convexos, os doze triângulos de leque são não degenerados e todas as razões de determinantes afins são positivas. Isso fornece um homeomorfismo PL de discos que preserva orientação e rótulos. Não certifica ainda o transporte dos traços interiores completos nem uma extensão ambiente 3D.

- **AH.7.876 — homologada como resultado negativo específico:** CI `53202330164` (success). O mapa PL em leque construído apenas com os seis extremos não transporta os traços completos do SVG aos caminhos AH.871. No Before, as falhas de inclusão imagem/referência são A (3/15), B (5/9), C (7/10). No After, os traços A/B/C saem do hexágono de seis extremos em ((920,370)), ((920,190)), ((920,430)), respectivamente; o mapa nem está definido nesses pontos. Conclusão: a construção de seis pontos não é compatível com os fios completos. Não é obstrução à existência de outro mapa de discos ou de isotopia ambiente.

- **AH.7.877 — homologada:** CI `53202654133` aprovada. Envoltórias convexas exatas dos traços completos do SVG, calculadas com todos os vértices: Before, 13 vértices de fios e hull com 5 vértices; After, 12 vértices de fios e hull com 4 vértices. Os seis extremos marcados estão na fronteira de cada envoltória, e todos os segmentos completos estão contidos. Isso fornece domínios convexos que cobrem os fios, mas ainda não uma correspondência PL comum nem isotopia. Verificador: `verificadores/tn_v_008_full_trace_convex_enclosure.py`.

- **AH.7.878 — homologada:** CI `53202953739` (success). Extração exata dos grafos planares dos traços completos: Before e After têm 15 vértices geométricos, 15 arestas subdivididas nos cruzamentos, sequência de graus (1^6,2^6,4^3), grafo conexo e (F=2), satisfazendo Euler. Cruzamentos Before: AB ((230,250)), AC ((450,250)), BC ((22800/67,20760/67)); After: AB ((450,370)), AC ((230,370)), BC ((22760/67,20780/67)). Mesmo perfil abstrato, mas isomorfismo marcado, correspondência dos fios e isotopia 3D permanecem por demonstrar.


## AH.7.879 — isomorfismo combinatório marcado dos grafos TN-V-008

- **Homologada como certificado negativo específico:** CI `53212325699` (success). As palavras dos vértices marcados, do extremo L ao R, são Before: A (L_A<AB<AC<R_A), B (L_B<AB<BC<R_B), C (L_C<BC<AC<R_C); After: A (L_A<AC<AB<R_A), B (L_B<BC<AB<R_B), C (L_C<AC<BC<R_C). A ordem dos dois cruzamentos inverte-se em cada fio, e as nove arestas marcadas mudam. Portanto, não existe isomorfismo que preserve simultaneamente os extremos nomeados, os rótulos dos fios, os cruzamentos AB/AC/BC e a orientação L→R. É uma obstrução planar marcada, não uma obstrução à isotopia ambiente 3D.

**Ressalvas consolidadas do TN-V-008:** AH.854 continua não homologada (CI `53195876104` falhou); AH.855 corrigiu apenas o censo geométrico nos extremos. AH.856 teve uma supercontagem inicial (cinco pontos/dez incidências) causada pelo predicado escalar insuficiente; após a correção coordenada, CI `53231667434` validou 108 instantes algébricos, 4 instantes com incidência finita, 8 registros e 4 pontos geométricos únicos. A constância global de cruzamentos/over-under não decorre apenas desse agrupamento. AH.876 refuta o mapa em leque específico de seis extremos como ponte para os fios completos, mas não prova inexistência de outro homeomorfismo. Até AH.879, não há correspondência PL global entre os traços completos do TN-V-008 e a forma normal, nem isotopia relativa à fronteira para o próprio TN-V-008. AH.858 refere-se a uma candidata PL separada, ainda não identificada com o SVG.


## Volume I — auditoria editorial do Capítulo 30

A auditoria estrutural do Capítulo 30 foi registrada em [docs/livro-volume-I/audit-capitulo-30-pt.md](docs/livro-volume-I/audit-capitulo-30-pt.md). O cabeçalho do capítulo técnico e a notação da seção 30.336 foram reconciliados com o estado até AH.829. O capítulo continua em desenvolvimento: modelos auxiliares e enumerações finitas não identificam a colagem original C15, e \\(\\mathrm{Wh}(C15)\\) permanece em aberto.


### Capítulo 30 — síntese algébrica em revisão

Foi criado o [rascunho de síntese algébrica](docs/livro-volume-I/capitulo-30-sintese-algebrica-rascunho.md), separando a fronteira externa em (K_0), a classe residual do representante em (operatorname{Wh}(C_{15})), os levantamentos integrais parciais e a lacuna topológica da colagem original. É material para revisão matemática, não texto liberado para submissão.


### Capítulo 30 — segunda síntese editorial

Foi criado o [rascunho de síntese de Cartan–Leray e cohomologia](docs/livro-volume-I/capitulo-30-sintese-cartan-leray-cohomologia-rascunho.md), cobrindo as seções 30.27–30.104. O texto separa resultados aditivos, produtos cup, Bockstein/UCT, ciclos bar, estruturas spin e extensões centrais, mantendo explícitos os limites dos modelos (M_i) e a lacuna de identificação da colagem original C15.


### Capítulo 30 — extensões centrais e estabilizadores

Novo [rascunho de síntese das seções 30.105–30.134](docs/livro-volume-I/capitulo-30-sintese-extensoes-centrais-estabilizadores-rascunho.md), cobrindo sistemas de fatores, mudanças de seção, estabilizadores, transporte entre M2 e M3 e classificação por (H^2(-;\mathbb F_2)) no escopo de extensões centrais por (C_2) com ação trivial.


### Capítulo 30 — pareamentos, Bockstein e modelo finito

Novo [rascunho de síntese das seções 30.135–30.175](docs/livro-volume-I/capitulo-30-sintese-pareamentos-bockstein-modelo-finito-rascunho.md), com separação explícita entre resultados homologados, conclusões dimensionais, CI pendentes e verificações geométricas finitas.


### AH.7.880 — obstrução não marcada com extremos fixos

CI inicial `53214440129` e verificação corrigida `53215334528` aprovadas. A verificação corrigida suprime os vértices de grau 2, que não são intrínsecos ao grafo topológico: o núcleo tem 9 vértices e 9 arestas, com seis extremos fixos e três vértices de grau 4. As seis permutações possíveis foram testadas; nenhuma preserva as arestas. Resultado: **zero isomorfismos topológicos endpoint-fixos**, mesmo esquecendo rótulos de fios e cruzamentos. Também não há compatibilidade de sistemas de rotação em qualquer orientação. Isso é uma obstrução a um homeomorfismo planar entre esses grafos fixos, não à isotopia ambiente 3D. Diário: [AH.7.880](diario_de_pesquisa/etapa-583cz3ah7-880-tn-v-008-isomorfismo-nao-marcado-extremos-fixos-2027-01-01.md). As ressalvas AH.854–858, AH.876 e a questão aberta Wh(C15) permanecem.


### AH.7.881 — separação espacial uniforme

CI `53215873163` aprovada. Reexecutando os certificados AH.851/AH.853/AH.858, o novo verificador confirmou seis extremos fixos, 38 trajetórias de vértices, contenção em `[-100,100]^2`, níveis espaciais `2,1,0` e separação vertical mínima 1 entre fios distintos. Com a regularidade e ausência de auto-interseções já verificadas, obtém-se uma isotopia PL de três intervalos embutidos, relativa aos seis extremos; pelo teorema PL de extensão, ela admite extensão ambiente em `R^3` que fixa esses seis pontos. Não se afirma fixação da fronteira inteira do disco de projeção nem conjugação ponto a ponto com a forma normal do Capítulo 33. Verificador: [tn_v_008_uniform_spatial_separation.py](verificadores/tn_v_008_uniform_spatial_separation.py); CI: [53215873163](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53215873163); diário: [AH.7.881](diario_de_pesquisa/etapa-583cz3ah7-881-tn-v-008-separacao-espacial-uniforme-2027-01-01.md).


### AH.7.882 — ponte PL aos diagramas extremos da forma normal

CI `53217136637` aprovada. Foi construído um mapa PL comum entre o disco retangular da forma normal e o disco comum do SVG, com 18 triângulos de leque não degenerados e seis extremos marcados correspondidos exatamente. Em cada painel, os arcos SVG e os arcos-alvo são arcos próprios com os mesmos extremos; o teorema PL de isotopia de arcos fornece isotopias de disco relativas à fronteira. Como os fios estão em três níveis de altura distintos, as isotopias se estendem em faixas disjuntas e compõem uma isotopia ambiente do tangle relativa à fronteira do cilindro. Não há um único mapa planar comum aos três fios, portanto a obstrução AH.861 permanece. Verificador: [AH.882](verificadores/tn_v_008_normal_form_endpoint_bridge.py); diário: [AH.7.882](diario_de_pesquisa/etapa-583cz3ah7-882-ponte-pl-alturas-separadas-forma-normal-2027-01-01.md).


### AH.7.883 — fatoração pela forma normal corrigida

CI `53217136631` aprovada. A AH.883 compõe a ponte AH.882 com a isotopia ambiente explícita da forma normal corrigida AH.867. O jacobiano é 1, a inversa é explícita e os seis extremos permanecem fixos. O representante PL e a curva C analítica corrigida têm os mesmos extremos e marcos algébricos; a isotopia de arcos no disco relaciona-os, e as três isotopias são estendidas em faixas de altura disjuntas. A composição relaciona SVG Before e SVG After por isotopia ambiente relativa aos seis extremos, através da forma normal corrigida. Não é uma conjugação ponto a ponto nem uma fórmula única explícita para a isotopia composta. Verificador: [AH.883](verificadores/tn_v_008_composite_normal_form_isotopy.py); diário: [AH.7.883](diario_de_pesquisa/etapa-583cz3ah7-883-composicao-isotopia-forma-normal-2027-01-01.md).


### AH.7.884 — isotopia explícita por gráficos

A AH.884 substitui, na passagem entre o representante PL da forma normal e o arco analítico corrigido, a invocação abstrata de isotopia de arcos por `f_s=(1-s)g+s f`, com `g` a interpolação PL nos quatro nós (extremos e cruzamentos) e `f(x)=-x+t(1-4x²)`. A monotonicidade estrita dos gráficos e de suas diferenças com A/B garante exatamente um cruzamento AC e um BC, ambos fixos, sem novos cruzamentos; AB permanece no ponto original. Os arcos intermediários não são em geral PL, portanto o resultado é uma isotopia explícita por gráficos. CI final: `53218298563`. Verificador: [AH.884](verificadores/tn_v_008_explicit_graph_arc_isotopy.py); diário: [AH.7.884](diario_de_pesquisa/etapa-583cz3ah7-884-isotopia-explicita-grafos-corrigidos-2027-01-01.md).


## Nova prioridade editorial — LaTeX do Volume I (01/01/2027)

A fonte LaTeX começou em latex/volume-I/: documento mestre, preâmbulo matemático, pacote edutnbook.sty, BibTeX auditado, registro de alt text e conversão integral de trabalho do capítulo 4. A classe padrão book foi escolhida como base neutra; não se afirma que Springer ou AMS exijam esta configuração. O PDF de prova depende da confirmação da CI. Detalhes: [estado público da fonte LaTeX](docs/livro-volume-I/latex-source.md) e [etapa editorial 020](diario_de_pesquisa/etapa-editorial-livro-volume-I-020-estrutura-latex-volume-I-2027-01-01.md).


## Atualização editorial — auditoria LaTeX (01/01/2027)

A estrutura de autor LaTeX existente em `latex/volume-I/` foi auditada. A primeira CI de prova (`53221586747`) falhou por diretório de trabalho incorreto, antes da compilação do capítulo. O workflow foi corrigido para usar `root_file: latex/volume-I/main.tex` com `latexmk -cd`; ainda não há CI nova nem PDF de prova confirmados. Ver [estado da fonte LaTeX](docs/livro-volume-I/latex-source.md) e [Etapa editorial 021](diario_de_pesquisa/etapa-editorial-livro-volume-I-021-auditoria-compilacao-latex-2027-01-01.md). AH.885 permanece não homologada, apesar das CIs original e corretiva bem-sucedidas, até concluir auditoria geométrica e da extensão 3D.


## Livro Volume I — primeira prova LaTeX inspecionada (02/01/2027)

A CI 53226147676 gerou e validou um PDF de prova de 16 páginas para o capítulo 4, com fontes incorporadas, bibliografia e índice gerados; o artefato pode ser obtido na [execução LaTeX](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53226147676/artifacts/18436600873). A inspeção visual não encontrou cortes ou sobreposições evidentes. O PDF ainda não tem marcação semântica (Tagged: no), portanto acessibilidade PDF/UA permanece pendente. A amostra inglesa é tradução de trabalho, não liberada para submissão. As CIs posteriores testam correções de estilos PT/EN e caminho do smoke test. Consulte [estado da fonte LaTeX](docs/livro-volume-I/latex-source.md) e [Etapa editorial 022](diario_de_pesquisa/etapa-editorial-livro-volume-I-022-primeiro-pdf-prova-e-auditoria-workflows-2027-01-02.md).


Atualização 02/01/2027: a CI 53226441201 (run 32) também passou com os estilos PT/EN corrigidos e smoke test compilado. O artefato 18436442438 confirma o PDF de prova de 16 páginas com fontes incorporadas. A CI 53226457543 identificou apenas um erro de caminho do smoke test, corrigido no workflow; nova execução 53226753380 está em andamento. A auditoria AH.885 segue sem conclusão.


## AH.7.885 — homologada (02/01/2027)

A CI 53226088409 passou após auditoria adicional de simplicidade e orientação. Os seis arcos físicos/alvos são simples e se encontram apenas nos extremos; as seis lentes foram trianguladas exatamente (69 triângulos). Em cada lente, a orientação dos mapas PL é uniforme: quatro são reversores e duas preservadores, todos homeomorfismos. As isotopias PL relativas aos extremos, combinadas com as alturas disjuntas de AH.858 e a ponte AH.882, dão isotopia ambiente do tangle TN-V-008 relativa à fronteira do cilindro. Ver [relatório AH.7.885](diario_de_pesquisa/etapa-583cz3ah7-885-tn-v-008-isotopia-pl-arcos-explicita-2027-01-02.md).


Atualização final do pipeline LaTeX (CI 53226753380, run 36): documento mestre e smoke test PT/EN passaram; artefato 18436806711 contém os dois PDFs, logs e manifesto alt text. PDF principal de 16 páginas, smoke test de 2 páginas, fontes incorporadas, bibliografia e índice gerados. PDF/UA ainda pendente.


Publicação editorial: o workflow GitHub Pages 53227076375 concluiu com sucesso após a inclusão do registro AH.7.885. A URL pública foi novamente solicitada para inspeção direta, mas não ficou acessível pelo navegador desta sessão; portanto, o sucesso do deploy não é apresentado como verificação visual do conteúdo servido.
