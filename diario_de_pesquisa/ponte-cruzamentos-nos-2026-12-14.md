# Registro — ponte entre cruzamentos poligonais e diagramas de nós

**Data:** 14/12/2026  
**Autor:** Leandro Sabino dos Santos

## Decisão de pesquisa

Foi iniciada uma linha complementar que aproveita ideias geométricas da pesquisa *Trajetórias Poligonais de Cruzamento Máximo* para formular um problema dentro da Teoria dos Nós.

A proposta é estudar a menor transversalidade angular dos cruzamentos de diagramas poligonais que representam um tipo de nó fixado.

## Definição preliminar registrada

Para um cruzamento \(x\), com vetores direcionais não nulos \(u_x,v_x\), foi definida a qualidade local

\[
q(x;D)=\frac{|\det(u_x,v_x)|}{\|u_x\|\,\|v_x\|}.
\]

Para um diagrama regular com ao menos um cruzamento:

\[
\alpha(D)=\min_{x\in X(D)}q(x;D).
\]

Foi proposto, quando a classe for não vazia,

\[
A(K,n)=\sup_{D\in\mathcal D(K,n)}\alpha(D),
\]

onde \(\mathcal D(K,n)\) reúne diagramas poligonais regulares de uma componente, com exatamente \(n\) arestas, que representam o tipo de nó \(K\).

## Ressalvas registradas

1. \(\alpha(D)\) é uma grandeza geométrica do diagrama, não um invariante topológico.
2. Movimentos de Reidemeister podem alterar os ângulos.
3. A contagem de arestas pode ser afetada por subdivisões; a definição precisa ser testada e talvez comparada com uma formulação que fixe o número de cruzamentos.
4. Diagramas sem cruzamentos foram excluídos inicialmente, pois o mínimo sobre conjunto vazio não foi definido.
5. Nenhum valor de \(A(K,n)\), teorema ou alegação de originalidade foi estabelecido.

## Próximas verificações

- estudar o nó trivial, o trevo e o nó oito;
- testar viabilidade da classe \(\mathcal D(K,n)\);
- construir um verificador de cruzamentos e transversalidade;
- auditar literatura sobre diagramas com restrições geométricas e otimização angular;
- depois investigar a aplicação a linhas de vorticidade e campos magnéticos, sem confundir cruzamentos projetados com interseções físicas.

## Relação com a pesquisa anterior

A pesquisa de trajetórias poligonais permanece independente. Seu funcional angular inspira a nova definição, mas não transfere automaticamente resultados, fórmulas ou demonstrações para o problema de diagramas de nós.
