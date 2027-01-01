# AH.7.581-C15 — enumeração exata dos vértices do arranjo

**Data:** 01/01/2027

## Método

Para cada modelo, tomamos as direções coordenadas e as direções das linhas de \(H\), identificadas a menos de sinal. Para cada direção inteira \(n\), consideramos todos os hiperplanos \(n\cdot x=k/2\) que podem intersectar o cubo fundamental \([0,1]^4\). Como \(|n\cdot x|\leq\sum_i|n_i|\), basta \(k\in[-2\|n\|_1,2\|n\|_1]\).

Todo vértice de um arranjo de hiperplanos em dimensão quatro é interseção de quatro hiperplanos com normais linearmente independentes. O verificador enumera essas escolhas, resolve os sistemas por eliminação de Gauss exata em \(\mathbb Q\), e retém representantes em \([0,1)^4\). Em seguida aplica \(f(x)=Hx+a/2\) módulo \(\mathbb Z^4\) e compara os conjuntos.

## Resultado

| Modelo | Direções não orientadas | Vértices racionais no toro |
|---|---:|---:|
| M1 | 6 | 192 |
| M2 | 6 | 96 |
| M3 | 6 | 128 |

A aplicação afim permuta exatamente os vértices em cada modelo.

## Limite

Esta etapa calcula o 0-esqueleto do arranjo, não o poset completo de faces. Não foram enumeradas arestas, 2-faces, 3-células ou 4-células; não há ainda matrizes de incidência nem complexo de cadeias. A igualdade dos conjuntos de vértices é apenas uma condição necessária da ação combinatória, não prova por si só a invariância de toda a estrutura de faces.

## Próxima etapa

AH.582: enumerar as faces de dimensão um e suas incidências, com representantes racionais e verificação da ação afim. Depois, prosseguir dimensão por dimensão até obter o poset completo.
