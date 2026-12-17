# Etapa 583-CZ.3-AH.7.455 — comparação dos perfis isolados das arestas (0,1) e (2,3)

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Motivação e pergunta

A AH.454 localizou a divergência entre resíduos -6 e +2 no perfil isolado da aresta perturbada: 127 para (0,1) e 119 para (2,3), no cenário assinado (-1,+1) da correspondência com companheira (1,3). Esta etapa verifica se a assimetria aparece apenas em -1 ou persiste em outros incrementos.

## Método

- Reutilizar o enumerador exato de árvores geradoras de AH.425.
- Reconstruir o grafo-base e conferir custo MST 15, duas MSTs, mínimo secundário 124 e multiplicidade secundária 1.
- Calcular somente os oito perfis isolados: arestas (0,1) e (2,3), com deltas -2, -1, +1 e +2.
- Comparar assinatura completa: custo MST, multiplicidade das MSTs, mínimo secundário, multiplicidade dos minimizadores secundários e árvores selecionadas.
- Enumerar exaustivamente as árvores geradoras em cada caso; não reduzir o resultado ao escalar secundário.

## Resultado computacional

Grafo ponderado com 8 vértices e 18 arestas. O caso-base foi reproduzido exatamente.

| Delta | Perfil da aresta (0,1): custo MST / nº MST / mínimo secundário | Perfil da aresta (2,3): custo MST / nº MST / mínimo secundário | Assinaturas completas iguais? |
|---:|---:|---:|:---:|
| -2 | 13 / 1 / 122 | 13 / 1 / 114 | Não |
| -1 | 14 / 1 / 127 | 14 / 1 / 119 | Não |
| +1 | 15 / 1 / 125 | 15 / 1 / 133 | Não |
| +2 | 15 / 1 / 126 | 15 / 1 / 134 | Não |

Em todos os quatro deltas:
- os custos MST coincidem entre as duas perturbações;
- as multiplicidades MST coincidem (uma em cada caso);
- as multiplicidades dos minimizadores secundários coincidem (uma em cada caso);
- os mínimos secundários diferem;
- as árvores selecionadas diferem.

Portanto, **0/4 assinaturas completas coincidem e 4/4 diferem**. A diferença do escalar secundário (valor de (0,1) menos valor de (2,3)) é +8 em delta -2, +8 em -1, -8 em +1 e -8 em +2. O sinal muda entre decrementos e incrementos; a magnitude observada é 8 nos quatro casos.

As árvores selecionadas:
- delta -2 e -1: a perturbação de (0,1) seleciona a árvore contendo (0,1), enquanto a perturbação de (2,3) seleciona a árvore contendo (2,3);
- delta +1 e +2: ocorre a seleção inversa.

## Interpretação e limites

A assimetria não está localizada apenas no incremento -1: ela persiste nos quatro níveis discretos testados. Nesta instância finita, as duas arestas apresentam respostas secundárias diferentes e árvores selecionadas distintas, embora custos e multiplicidades primárias coincidam. A inversão do sinal da diferença entre mínimos secundários quando se passa de decrementos para incrementos é um padrão descritivo do grafo examinado.

Isso não demonstra causa, equivalência ou não equivalência topológica de arestas, invariância topológica, nem generalização a outros grafos ou pesos. O resultado refere-se exclusivamente ao grafo ponderado reconstruído a partir dos dados AH.411/AH.414 e ao critério lexicográfico AH.419–AH.421. A enumeração exaustiva certifica os oito casos discretos; não fornece raio de robustez contínua.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_455_isolated_edge_response_asymmetry.py`
- Testes: `scripts/tests/test_stage583cz3ah7_455_isolated_edge_response_asymmetry.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-455.yml`

## Homologação computacional

- CI: [50101800648](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50101800648) — sucesso.
- Commit validado: `b001b8f57dfec2f3a952cd65b3c1545903737c14`.
- O cálculo integral foi concluído com sucesso e os dois testes unitários passaram.
- A versão otimizada calcula apenas os oito perfis solicitados, reutilizando o enumerador de AH.425; não repete desnecessariamente toda a enumeração de AH.425/AH.426.

**Estado:** homologada computacionalmente. A homologação cobre o cálculo finito e os testes indicados; não transforma as observações em teorema universal ou afirmação topológica.
