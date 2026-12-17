# Etapa 583-CZ.3-AH.7.461 — lema de resposta aditiva para aresta fora de todas as MSTs

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** \`main\`

## Resultado matemático

Foi demonstrado um lema abstrato: se a família completa de árvores geradoras de custo primário mínimo permanece inalterada sob a perturbação isolada de uma aresta \(e\), e \(e\) não pertence a nenhuma dessas árvores, então todos os escores secundários dessas árvores são deslocados pela mesma quantidade \(\delta\). O mínimo secundário desloca-se por \(\delta\), enquanto o conjunto e a multiplicidade dos minimizadores secundários permanecem inalterados.

A demonstração usa diretamente a definição do funcional: como \(e\) é uma corda fora da árvore, seu peso explícito aparece uma vez na soma secundária; como não pertence à árvore, nenhum caminho ponderado da árvore muda.

## Arquivo formal

\`fundamentals/lemma-resposta-aditiva-aresta-fora-das-msts.md\`.

## Hipóteses que não podem ser omitidas

- A família completa de MSTs precisa permanecer a mesma em cada perturbação considerada.
- A aresta perturbada precisa estar ausente de todas as MSTs dessa família.
- A conclusão é válida somente no domínio de perturbações em que essas hipóteses forem verificadas.

A ausência da aresta nas MSTs do caso-base, isoladamente, não garante estabilidade para incrementos arbitrários.

## Aplicação à classe excepcional

A AH.460 foi criada para testar as hipóteses do lema nas quatro arestas \((1,5),(1,6),(4,6),(5,6)\), para \(\delta\in\{-3,-2,-1,+1,+2,+3\}\). Até a conclusão da CI, a aplicação à instância concreta permanece uma hipótese em verificação.

## Limites

O lema é combinatório e refere-se ao grafo ponderado auxiliar. Não implica equivalência de nós/enlaces, nem produz um invariante topológico.
