# Etapa 583-CZ.3-AH.7.324 — classificação dos posets de seis rótulos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** lema de comparabilidade AH.7.317 e limite AH.7.320; busca negativa limitada AH.7.323.

## 1. Pergunta

A condição necessária herdada da conectividade da componente — o grafo de comparabilidade dos rótulos distintos é conexo — exclui alguma configuração de seis rótulos dentre os sete subconjuntos não vazios de (B=\{1,2,3\})?

## 2. Classificação exata

Há exatamente sete subconjuntos de cardinalidade seis do conjunto
\[
\mathcal P^*(B)=\{\{1\},\{2\},\{3\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}\}.
\]

**Caso A — omissão do rótulo máximo.** Se retiramos (\{1,2,3\}), os seis rótulos restantes formam o ciclo bipartido
\[
\{1\}-\{1,2\}-\{2\}-\{2,3\}-\{3\}-\{1,3\}-\{1\}.
\]
Logo o grafo é (C_6), com seis arestas e todos os graus iguais a dois.

**Caso B — omissão de um rótulo próprio.** Se retiramos qualquer um dos outros seis rótulos, (\{1,2,3\}) permanece. O conjunto máximo contém todos os outros rótulos e, portanto, é adjacente a cada um deles. É um vértice universal; o grafo é conexo, com nove arestas.

Assim, as sete configurações de seis rótulos satisfazem a condição de conectividade. A classificação não depende de amostragem: é uma enumeração completa dos sete casos.

## 3. Consequência lógica

A conectividade do grafo de comparabilidade, embora necessária pela AH.7.317, **não é suficiente para excluir seis rótulos**. Portanto, não se pode deduzir ( |\mathcal M(C)|\leq5 ) apenas desse lema.

A classificação também não prova realizabilidade geométrico-combinatória de nenhuma das sete configurações. Ela trata somente do poset abstrato dos rótulos.

## 4. Verificação reproduzível

O script `scripts/verify_stage583cz3ah7_324_six_label_posets.py` enumera os sete subconjuntos de seis rótulos, constrói cada grafo de comparabilidade, calcula arestas e graus, e verifica conectividade. Os testes cobrem os dois casos estruturais e a enumeração completa.

## 5. Próxima pergunta

A próxima investigação deve incorporar informação que o poset abstrato ignora: quais arestas de comparabilidade podem ser induzidas por pares de coberturas essenciais adjacentes, dadas as relações exatas entre fibras, geradores e fatias externas? O alvo é encontrar uma obstrução adicional ou construir uma testemunha de seis rótulos. Até lá:
\[
5\leq \max |\mathcal M(C)|\leq7.
\]

**Estado:** classificação abstrata demonstrada; realizabilidade de seis ou sete rótulos permanece em aberto.

## 6. CI

A execução GitHub Actions [50033560148](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50033560148) concluiu com sucesso. O passo de classificação exata e o passo de testes terminaram sem falhas; o job `exact-classification` ficou com conclusão `success`. A execução cobre o script e os testes desta etapa no commit que adicionou o workflow e o diário. As atualizações posteriores dos índices são documentais.
