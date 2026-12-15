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

**Status:** aguardando execução do verificador.
