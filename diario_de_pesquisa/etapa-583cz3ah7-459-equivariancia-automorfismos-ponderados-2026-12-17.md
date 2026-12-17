# Etapa 583-CZ.3-AH.7.459 — lema de equivariância sob automorfismos ponderados

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## Pergunta

É possível justificar matematicamente, sem depender do censo computacional, por que arestas na mesma órbita de automorfismos ponderados devem possuir a mesma assinatura numérica de resposta para perturbações isoladas correspondentes?

## Resultado demonstrado

Foi formalizado o lema de equivariância para um grafo finito ponderado e os funcionais
\[
C_w(T)=\sum_{e\in T}w(e),\qquad
Q_w(T)=\sum_{\{u,v\}\in E\setminus T}
\left(w(\{u,v\})+d_{T,w}(u,v)\right).
\]

Se \(\varphi\) é automorfismo ponderado, a aplicação \(T\mapsto\varphi(T)\) é uma bijeção entre as árvores geradoras do grafo com perturbação isolada em \(e\) e as árvores do grafo com perturbação correspondente em \(\varphi(e)\). A bijeção preserva custo primário, caminhos ponderados, escore secundário e multiplicidades dos minimizadores. Como os pesos de \(e\) e \(\varphi(e)\) são iguais, os domínios de perturbações admissíveis também coincidem.

**Conclusão:** cada órbita de arestas do grupo de automorfismos ponderados está contida em uma única classe de resposta numérica, quando as assinaturas usam o mesmo domínio de perturbações.

## Arquivo

- Demonstração completa: \`fundamentals/lemma-equivariancia-resposta-automorfismos-ponderados.md\`.

## Limites lógicos

- O lema demonstra a implicação órbita de automorfismo \(\Rightarrow\) mesma assinatura numérica.
- Não demonstra a recíproca: igualdade de assinaturas não implica, em geral, mesma órbita.
- Classes completas que comparam rótulos literais de árvores selecionadas podem subdividir uma órbita, pois o automorfismo transporta os rótulos.
- O resultado concerne ao grafo ponderado auxiliar e aos funcionais definidos; não estabelece equivalência de nós/enlaces nem um invariante topológico.
- A instância concreta de oito vértices e dezoito arestas continua dependendo da execução e dos testes AH.7.458.

## Estado epistemológico

**Demonstrado por argumento matemático:** lema abstrato sob as hipóteses declaradas.  
**Pendente de certificação computacional:** ordem do grupo, órbitas e correspondência efetiva com as classes numéricas da instância.  
**Em aberto:** qualquer interpretação topológica dessas classes.

## Homologação

Esta etapa registra um resultado analítico; não declara homologação de CI. A revisão formal e a auditoria da aplicação concreta permanecem separadas.
