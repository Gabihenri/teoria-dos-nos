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

A publicação acompanha o repositório científico e organiza uma possível obra em capítulos numerados e encadeados. Os capítulos 1–29 constituem a sequência editorial inicial; o capítulo 30 inicia a exposição da colagem integral de Z[C15] e da fronteira externa. Os documentos de fundamentals/ e fundamentos/ permanecem como corpus técnico, não como substitutos dos capítulos.

- [Publicação científica](https://gabihenri.github.io/teoria-dos-nos/) — versão pública; cada capítulo sintetiza os registros técnicos e explicita limites.
- [Capítulo 30 — Colagem integral e fronteira externa em C15](docs/pesquisa/30-colagem-integral-fronteira-c15.md).
- [Índice-mestre](indice-mestre.md) — sumário técnico global e mapa dos registros.
- [Caderno narrativo](diario_de_pesquisa/caderno-narrativo-da-investigacao-teoria-dos-nos-2026-12-17.md) — memória histórica e metodológica, sem substituir demonstrações.

**Estado técnico auditado (31/12/2026):** AH.7.432 prova que a classe residual de F3^(4) para o representante a=4 é não trivial e de ordem infinita em Wh(C15); AH.7.433 determina o posto 4. AH.7.435 certifica por aritmética intervalar que (η₂,η₄,u₅) é uma base integral de E(K⁺)/{±1}, usando a relação exata da AH.7.434 e o índice de Sinnott 1. A ordem exata da fronteira externa (1 ou 2) segue sob auditoria: a inclusão inferior de ordem 80 está demonstrada, mas a inclusão superior requer completar as reduções dos geradores de Sinnott. A classe [P_(1,1-x)]-[R] é condicional até essa conclusão. AH.7.436 identifica exatamente F₃^(4)=t³(η₄−N) em Z[C₁₅], de modo que a torção é [η₄−N]⁻¹ em Wh(C₁₅); trata-se de representante normalizado, não de coordenada em base. A base integral de Wh(C15) e as coordenadas completas da torção continuam em aberto. A publicação diferencia resultados demonstrados, verificações computacionais e pendências; não há alegação de originalidade ou prioridade.


**Atualização C15 (31/12/2026):** AH.7.441-C15 classifica os ajustes por raízes da unidade para combinações mistas de η₂, η₄ e u₅. Foram examinados exatamente 115200 alvos; o reticulado ajustado é gerado por (1,0,6), (0,1,0), (0,0,8), com índice 8. Quatro levantamentos canônicos e seus inversos foram verificados em Z[C₁₅]. A imagem completa de K₁, as colagens internas e as coordenadas da torção em Wh(C₁₅) permanecem em aberto. Verificador: verificadores/ah7441_c15_root_twisted_mixed_lattice.py.
