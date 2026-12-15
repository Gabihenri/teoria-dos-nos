# Etapa 242 — Leitura geométrica da Figura 2.3(b) e distinção entre direções e ciclos — 15/12/2026

## 1. Fonte primária

Foi inspecionada a página 5 do artigo de D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, Figura 2.3. A fonte apresenta a vizinhança da cúspide da strand como uma faixa retangular triangulada, com rótulos de tetraedros e marcas geométricas.

PDF: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

## 2. Dados que a figura efetivamente fornece

A Figura 2.3(b) mostra:
- uma faixa retangular subdividida em triângulos;
- rótulos triangulares do tipo Δ_i^j, que identificam o tetraedro de origem;
- vértices geométricos rotulados por r, r′, x, y e p;
- uma seta μ apontando na direção vertical e uma seta λ apontando na direção horizontal.

A tabela 2.2 associa os oito tetraedros aos índices usados na figura: os quatro tetraedros do primeiro octaedro e os quatro do segundo. Cada tetraedro contribui com três triângulos para a cúspide da strand, totalizando 24 ocorrências. A figura permite reconhecer a cor/etiqueta de tetraedro de cada ocorrência, mas a associação de cada ocorrência com o índice local v=1,2,3 ainda exige comparar sua incidência com os mapas de faces da Tabela 2.2.

## 3. Correção conceitual importante: setas não são edge-paths

As setas μ e λ da figura indicam direções da marcação periférica no retângulo. Elas não desenham, por si mesmas, uma sequência de arestas do 1-esqueleto do toro. Em particular, não autorizam escrever uma cadeia de arestas para μ ou λ, nem determinar seus representantes celulares no link reconstruído.

Para obter os ciclos como edge-paths, precisamos:
1. reconstruir as identificações entre os lados opostos do retângulo;
2. transcrever a triangulação e as incidências de cada aresta;
3. escolher caminhos fechados que realizem as duas direções fundamentais;
4. verificar que os caminhos são ciclos e que sua interseção algébrica é ±1, conforme a convenção de orientação adotada.

A última verificação é um teste de consistência da base periférica: dois ciclos meridiano-longitudinais de um toro devem formar uma base de H₁(T²;Z), com interseção algébrica unitária em valor absoluto.

## 4. O que não foi concluído

Não foi transcrita uma lista ordenada e completa dos 24 triângulos com seus três vértices geométricos. Não foram identificadas todas as 36 arestas da figura, nem produzidos caminhos explícitos para μ e λ. Portanto, não há ainda um mapa marcado entre o toro da figura e o link semissimplicial por flags.

Não se afirma que a correspondência dos índices locais v=1,2,3 esteja resolvida.

## 5. Próximo procedimento

A próxima etapa deve fazer a transcrição combinatória assistida pela figura:
- numerar os vértices e as arestas da faixa antes do quociente;
- registrar para cada triângulo o rótulo Δ_i^j e os três vértices;
- aplicar as identificações das bordas para obter o toro;
- comparar a triangulação obtida com os 24 triângulos (t,v) reconstruídos da Tabela 2.2;
- só então extrair μ e λ como edge-paths e verificar a matriz de interseção.

Se a figura não permitir determinar unicamente a incidência de algum vértice ou aresta, a ambiguidade deve ser mantida explícita.

## 6. Estado

- Confirmado pela fonte: rótulos Δ_i^j, vértices r,r′,x,y,p e direções μ,λ.
- Confirmado pela Tabela 2.2: oito tetraedros e seus face-pairings.
- Pendente: tabela combinatória completa dos 24 triângulos da figura.
- Pendente: correspondência de cada triângulo com (t,v).
- Pendente: edge-paths periféricos μ e λ e verificação da interseção algébrica ±1.

Esta etapa é uma auditoria de leitura da fonte, não um novo teorema nem uma alegação de originalidade.
