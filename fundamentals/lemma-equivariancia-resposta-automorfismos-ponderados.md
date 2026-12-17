# Lema de equivariância das respostas sob automorfismos ponderados

**Frente:** Teoria dos Nós  
**Escopo:** grafo finito, simples, conexo e ponderado; funcional primário e funcional secundário usados nas etapas AH.7.425–AH.7.458.

## Enunciado

Seja \\(G=(V,E,w)) um grafo finito conexo com pesos positivos. Para uma árvore geradora (T\subseteq E), defina
[
C_w(T)=\sum_{e\in T}w(e)
\\]
e
[
Q_w(T)=\sum_{\{u,v\}\in E\setminus T}
\left(w(\{u,v\})+d_{T,w}(u,v)\right),
\\]
onde \\(d_{T,w}(u,v)\\) é a soma dos pesos no único caminho de \\(u\\) a \\(v\\) em \\(T\\).

Considere a resposta lexicográfica em dois níveis: primeiro minimizam-se \\(C_w(T)\\); entre as árvores de custo primário mínimo, minimiza-se \\(Q_w(T)\\). A resposta numérica é a quádrupla formada pelo custo primário mínimo, número de árvores primariamente mínimas, mínimo secundário e número de minimizadores secundários.

Se \(\varphi:V\to V\) é um automorfismo ponderado, isto é, uma bijeção que preserva adjacência e pesos, então, para toda aresta (e\in E) e todo inteiro \(\delta\) tal que \(w(e)+\delta>0\), as respostas numéricas das perturbações isoladas \((e,\delta)\) e \((\varphi(e),\delta)\) são iguais.

Consequentemente, cada órbita da ação do grupo de automorfismos ponderados sobre as arestas está contida em uma única classe de resposta numérica, desde que a assinatura compare o mesmo domínio de perturbações.

## Demonstração

Fixe \(e\in E\) e \(\delta\) admissível. Denote por \(w_{e,\delta}\) o peso obtido ao substituir apenas \(w(e)\) por \(w(e)+\delta\). Como \(\varphi\) preserva pesos, \(w(e)=w(\varphi(e))\). Logo, a aplicação \(\varphi\) identifica o grafo ponderado perturbado \((G,w_{e,\delta})\) com \((G,w_{\varphi(e),\delta})\).

A aplicação induzida
[
T\longmapsto \varphi(T)=\{\varphi(f):f\in T\}
\\]
é uma bijeção entre as árvores geradoras dos dois grafos perturbados. Para cada árvore (T), a preservação dos pesos implica
[
C_{w_{e,\delta}}(T)
=C_{w_{\varphi(e),\delta}}(\varphi(T)).
\\]
Assim, a bijeção preserva o custo primário e leva o conjunto completo de árvores primariamente mínimas de um problema ao do outro, preservando sua cardinalidade.

Além disso, \(\varphi\) leva o caminho único de \\(u\\) a \\(v\\) em (T) ao caminho único de \(\varphi(u)\) a \(\varphi(v)\) em \(\varphi(T)\), com os mesmos pesos aresta a aresta. Portanto,
[
d_{T,w_{e,\delta}}(u,v)
=d_{\varphi(T),w_{\varphi(e),\delta}}
(\varphi(u),\varphi(v)).
\\]
A soma que define (Q), tomada sobre as arestas fora da árvore, também é preservada termo a termo pela bijeção. Logo, os escores secundários correspondentes são iguais; seus mínimos e multiplicidades também coincidem. Isso prova a igualdade das quatro componentes da resposta numérica.

Finalmente, como \(w(e)=w(\varphi(e))\), a condição de admissibilidade \(w(e)+\delta>0\) é idêntica para as duas arestas. A igualdade vale para cada \(\delta\) do domínio comum e, portanto, para a assinatura completa do perfil numérico. Aplicando o argumento a cada elemento do grupo, toda órbita fica contida em uma classe numérica. \(\square\)

## Consequências e limites

1. O resultado é um teorema de equivariância para o funcional definido acima; não depende de experimento numérico.
2. A recíproca é falsa em geral: arestas com a mesma assinatura de resposta não precisam pertencer à mesma órbita de automorfismos.
3. Classes que incluem conjuntos de arestas selecionadas com rótulos literais podem subdividir uma órbita, pois a bijeção transporta rótulos em vez de mantê-los fixos.
4. O lema refere-se ao grafo ponderado auxiliar e aos funcionais (C) e (Q). Não afirma equivalência de nós ou enlaces, nem produz por si só um invariante topológico.
5. A aplicação à instância de oito vértices e dezoito arestas depende da verificação computacional correta do grupo de automorfismos e das classes de resposta; isso é o objeto da AH.7.458.

## Estado epistemológico

**Demonstrado:** o lema abstrato, sob as hipóteses e definições explícitas acima.  
**A verificar computacionalmente:** ordens do grupo, órbitas e sua correspondência com as classes numéricas na instância concreta.  
**Não demonstrado:** qualquer interpretação topológica dessas órbitas ou classes.
