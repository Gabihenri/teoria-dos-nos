# Etapa 282 — Apresentação de \(\pi_1\) a partir do 1-esqueleto semissimplicial — 15/12/2026

## Objetivo

Extrair uma apresentação baseada do grupo fundamental do núcleo compacto semissimplicial, sem identificar por suposição seus geradores com meridianos de Wirtinger.

## Construção

O script `scripts/borromean_semisimplicial_pi1.py` usa o quociente de flags de `scripts/borromean_semisimplicial_core.py`. Escolhe uma árvore geradora determinística do 1-esqueleto, colapsa a árvore e associa um gerador a cada aresta fora dela. Cada 2-simplexo fornece um relator pela palavra orientada de sua fronteira, transportada ao ponto-base pela árvore.

Para manter a compatibilidade com os ciclos periféricos, o ponto-base foi fixado na cúspide strand: a ocorrência local correspondente ao vértice global 0 no triângulo \((t,v)=(3,1)\). A escolha da árvore e a ordenação dos geradores são determinísticas.

## Dados verificados

- 128 vértices e 800 arestas no 1-esqueleto.
- Árvore geradora com 127 arestas.
- 673 geradores não-arbóreos.
- 1.248 relatores, um por órbita de 2-simplex.
- Conectividade do 1-esqueleto e consistência das extremidades orientadas das arestas.
- Auditoria de cada ocorrência de face: mesmos três vértices ordenados, mesmas três órbitas de arestas e mesma palavra baseada.

A apresentação é deliberadamente não minimizada. O grande número de geradores e relatores não é confundido com o posto mínimo conhecido do grupo.

## Limite

A apresentação descreve \(\pi_1\) do modelo semissimplicial, mas ainda não fornece palavras de arestas na base \((a,b,c)=(m_2,m_1,m_3)\) de Fox–Wirtinger. A equivalência homotópica abstrata não escolhe o mapa marcado. Não se atribui nenhum gerador \(g_i\) a \(m_1,m_2\) ou \(m_3\).

## Verificação

A execução do GitHub Actions correspondente ao commit de auditoria deve concluir com sucesso antes de considerar a extração auditada. Script: `scripts/borromean_semisimplicial_pi1.py`.

## Próxima etapa

Transportar os ciclos \(\mu_s,\lambda_s\) da cúspide para palavras na mesma base de geradores e, depois, construir o caminho marcado até o diagrama de Wirtinger.
