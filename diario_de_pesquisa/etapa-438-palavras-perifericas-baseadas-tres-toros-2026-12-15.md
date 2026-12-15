# Etapa 438 — palavras periféricas baseadas dos três toros — 15/12/2026

## Objetivo

Levantar os seis ciclos integrais das bases periféricas Stage 434 a palavras baseadas no grupo fundamental do núcleo compacto, usando um único ponto-base e a mesma árvore geradora da apresentação semissimplicial de \(\pi_1\).

## Construção

Para cada toro, escolhemos deterministicamente um vértice-base no seu grafo 1-dimensional. A árvore geradora da fronteira fornece uma base de ciclos fundamentais, indexada pelas cordas. Cada ciclo Stage 434 é decomposto exatamente nessa base; o script verifica a igualdade integral de cadeias, não apenas a igualdade em homologia.

Cada ciclo fundamental é convertido em um laço baseado no vértice da fronteira. Em seguida, cada aresta orientada é transformada no gerador baseado correspondente da árvore global, e o produto é expresso no sistema comum \(g_1,\ldots,g_{673}\). O ponto-base global é o mesmo empregado em `borromean_semisimplicial_pi1.py`.

Como cada componente de fronteira foi certificado como toro, \(\pi_1(T_i)\cong H_1(T_i;\mathbb Z)\cong\mathbb Z^2\). Portanto, a classe integral do ciclo determina o elemento periférico no grupo do toro; o caminho global escolhido determina a conjugação do subgrupo no grupo do núcleo.

## O que esta etapa acrescenta

Pela primeira vez, os meridianos-lift e geradores longitudinais dos três toros são apresentados como palavras baseadas num mesmo grupo fundamental, em vez de apenas cadeias de homologia ou pares algébricos candidatos.

## Limites

As palavras ainda estão na apresentação com 673 geradores. Não são ainda palavras em \(m_1,m_2,m_3\); isso requer aplicar as 670 eliminações de Tietze e a transformação de Nielsen, verificando a conjugação resultante. Os caminhos usados são os caminhos determinísticos da árvore global; outros caminhos conjugam os pares periféricos. Não afirmamos isotopia ambiente com o diagrama.

**Status:** verificado pela execução 49531419957.


## Execução verificada

- GitHub Actions run [49531419957](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49531419957), job `verify-stage438`: **success**.
- Ponto-base global: vértice-orbita `883`; árvore global com 127 arestas e 673 geradores não arbóreos, exatamente a contagem da apresentação comum.
- Palavras reduzidas obtidas:
  - Fronteira 1 (linha meridiana (m_2)): meridiano-lift comprimento 7; longitude-kernel comprimento 13.
  - Fronteira 2 (linha meridiana (m_1)): meridiano-lift comprimento 13; longitude-kernel comprimento 36.
  - Fronteira 3 (linha meridiana (m_3)): meridiano-lift comprimento 7; longitude-kernel comprimento 13.
- Em cada toro, ambos os ciclos foram verificados fechados e reconstruídos exatamente como combinações integrais dos ciclos fundamentais do grafo de fronteira. As seis palavras foram transportadas ao mesmo ponto-base global usando a árvore da apresentação de (pi_1).

**Conclusão verificada:** agora existem representantes baseados explícitos dos três pares periféricos na apresentação de 673 geradores. Isso fecha a etapa de transporte baseado no núcleo compacto; ainda não identifica os seis elementos em palavras de (m_1,m_2,m_3).

## Próxima redução necessária

A Etapa 439 deve aplicar as 670 eliminações de Tietze do certificado Stage 318 a estas seis palavras, reduzir em (g_{68},g_{665},g_{668}), e então aplicar as três Nielsen marcações Stage 330. A comparação final precisa ser feita por conjugação no grupo apresentado, não apenas por abelianização. O conjugador depende do caminho global escolhido.
