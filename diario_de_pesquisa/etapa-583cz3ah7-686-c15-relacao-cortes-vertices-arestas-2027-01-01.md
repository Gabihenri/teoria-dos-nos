# AH.7.686-C15 — relação entre cortes mínimos de vértices e arestas

**Data:** 01/01/2027  
**CI:** [53100070476](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53100070476) — sucesso.

## Resultado

Nos dois componentes não triviais, a conectividade mínima por vértices e por arestas é 3, e ambos os cortes mínimos são únicos. O vértice isolado pelo corte de arestas **não** pertence ao separador mínimo por vértices. Em contrapartida, o separador mínimo por vértices coincide exatamente com a vizinhança aberta (N(v)) desse vértice.

- **Transportado:** (v=((0,1,0,2),0)). O separador é formado pelas três chaves de vizinhos (((0,0,1,0),1)), (((1,0,0,0),1)) e (((1,0,1/3,0),0)).
- **Padrão:** (v=((1,-1/3,2/3,-2/3),-2)). O separador é formado pelas três chaves (((0,0,1,-2),-4)), (((1,-1/3,2/3,0),-2/3)) e (((1,0,0,1),2)).

Em ambos, a interseção entre o separador mínimo e (N(v)) tem cardinalidade 3, e ambos os conjuntos têm cardinalidade 3; logo, são iguais.

## Interpretação e limites

O resultado mostra que a estrela do vértice isolado e o separador mínimo de vértices se articulam como estruturas duais locais: o vértice não está no separador, mas todos os seus vizinhos estão. A afirmação vale para os dois grafos finitos reconstruídos e auditados. Não demonstra equivalência ou inequivalência topológica, nem determina a classe de Whitehead de C15.

**Estado:** homologada computacionalmente.
