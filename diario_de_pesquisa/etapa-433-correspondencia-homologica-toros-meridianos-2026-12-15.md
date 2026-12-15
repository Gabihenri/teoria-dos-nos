# Etapa 433 — correspondência homológica entre toros de fronteira e meridianos de Wirtinger — 15/12/2026

## Pergunta

As três componentes combinatórias da fronteira, já separadas nas Etapas 422–432, podem ser associadas aos rótulos (m_1,m_2,m_3) da apresentação de Wirtinger sem supor uma correspondência pela ordem dos índices?

## Estratégia

A Etapa 329 fornece o isomorfismo de Nielsen:
[
g_{68}\mapsto m_1m_2^{-1},\qquad
g_{665}\mapsto m_1,\qquad
g_{668}\mapsto m_3^{-1}.
]
A apresentação semissimplicial de (pi_1) registra (g_i) como laços baseados associados às arestas fora da árvore geradora. Reconstruímos as cadeias desses laços usando a árvore, convertemos suas coordenadas para a base integral de (H_1(M;\mathbb Z)) da Etapa 431 e então transportamos a base para os meridianos de Wirtinger:
[
[m_1]=[g_{665}],\quad
[m_2]=[g_{665}]-[g_{68}],\quad
[m_3]=-[g_{668}].
]
A matriz com essas três colunas deve ser unimodular. Finalmente, comparamos cada gerador da imagem (H_1(T_i)\to H_1(M)) da Etapa 431 com as três linhas meridianas.

## Critérios de verificação

- reconstrução dos três laços baseados no mesmo ponto-base certificado;
- conversão integral para a base global de (H_1);
- determinante da matriz meridiana igual a (+1) ou (-1);
- cada imagem de fronteira igual a (+1) ou (-1) vezes exatamente um dos meridianos;
- bijeção entre as três componentes de fronteira e (m_1,m_2,m_3).

## Resultado

A execução automatizada ainda precisa confirmar todos esses critérios. Até lá, nenhuma correspondência de rótulos será afirmada. Mesmo se aprovada, a conclusão será uma correspondência homológica marcada, não a construção de um homeomorfismo ambiente ou isotopia entre o diagrama e a triangulação.

## Arquivos

- Verificador: `scripts/borromean_stage433_boundary_torus_meridian_matching.py`.
- Certificado: `certificados/borromean_stage433_boundary_torus_meridian_matching.json`.
- Workflow: `.github/workflows/borromean-stage433.yml`.

**Classificação inicial:** teste exato de compatibilidade entre marcação de Wirtinger e imagens homológicas da fronteira; execução pendente.
