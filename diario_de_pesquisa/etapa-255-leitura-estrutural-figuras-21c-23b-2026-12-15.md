# Etapa 255 — Leitura estrutural das Figuras 2.1(c) e 2.3(b) — 15/12/2026

## 1. Evidência visual reexaminada

Foi feita nova inspeção das páginas renderizadas do PDF primário de Ibarra, Mathews e Purcell:
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

- Página impressa 4: Figura 2.1(c), “Labelled triangulated truncated octahedron”, junto da Tabela 2.2.
- Página impressa 5: Figura 2.3(b), “Labeled and triangulated knot strand cusp neighborhood”.

A extração textual confirma que o complemento dos Borromeanos é decomposto em dois octaedros ideais e que cada octaedro é subdividido em quatro tetraedros (p. 3–4); a Tabela 2.2 fornece os face pairings; as três cúspides herdam a triangulação da Figura 2.3 (p. 4).

## 2. Figura 2.1(c): o que o desenho efetivamente acrescenta

A Figura 2.1(c) mostra um octaedro truncado triangulado, com uma rede de arestas coloridas e rótulos geométricos r, r′, x, y e p distribuídos ao longo das arestas/regiões da figura. Ela não é uma tabela de incidência: não fornece, em forma textual, a lista dos vértices locais de cada tetraedro numerado nem os mapas entre cada ocorrência colorida e a notação Regina.

O ponto importante é que a Figura 2.1(c) fornece contexto espacial para a construção do cusp neighborhood, mas não determina diretamente as classes C₀,…,C₇ obtidas pelo quociente dos mapas de face. A leitura anterior que tratava essa figura como se pudesse fornecer sozinha a correspondência combinatória completa deve ser mantida como expectativa de trabalho, não como resultado.

## 3. Figura 2.3(b): estrutura visível

A imagem da página 5 permite registrar com maior precisão:
- uma faixa retangular com quatro posições de coluna e duas faixas horizontais principais;
- vértices vermelhos na borda superior e nos extremos/inserções da borda inferior;
- pontos azuis em posições internas da faixa;
- linhas horizontais e verticais da malha, além de diagonais internas;
- rótulos superiores r, x, r′, x, r;
- rótulos intermediários y, p, y, p, y;
- direções periféricas μ (vertical) e λ (horizontal);
- 24 regiões triangulares rotuladas por Δᵢʲ, com três ocorrências gráficas para cada um dos oito rótulos de tetraedro após a normalização editorial Δ₄²↔t=7.

A figura representa portanto mais informação do que uma faixa retangular com duas fileiras de triângulos: as diagonais e os pontos internos participam da subdivisão e precisam ser incluídos em qualquer transcrição.

## 4. Separação entre observação e inferência

**Observado diretamente:** posição dos rótulos, pontos coloridos, segmentos horizontais/verticais/diagonais, orientação visual das setas e distribuição dos 24 rótulos triangulares.

**Não determinado apenas pela imagem:** qual ocorrência gráfica corresponde a v=1,2,3; quais pontos ou arestas da figura se identificam no quociente; a ordem orientada dos três cantos de cada triângulo; edge-paths concretos de μ e λ.

A repetição de um rótulo geométrico em posições diferentes é evidência visual de que há ocorrências com o mesmo nome, mas não substitui o mapa de identificação.

## 5. Consequência para a reconstrução combinatória

A Etapa 251 permanece como a descrição combinatória verificável do link derivado dos face pairings: 24 triângulos (t,v), três cantos por triângulo e oito classes globais C₀,…,C₇. A Etapa 255 não altera esses dados nem introduz novas identificações.

Para produzir um isomorfismo marcado, a próxima entrada deve ser uma transcrição gráfica com:
1. identificadores distintos para cada ponto desenhado antes do quociente;
2. lista de segmentos/arestas desenhados, incluindo diagonais;
3. lista dos 24 triângulos como triplas de pontos;
4. tabela explícita de quais ocorrências são identificadas;
5. orientação de cada triângulo.

Só depois essa estrutura poderá ser comparada algoritmicamente com a tabela (t,v) da Etapa 251.

## 6. Classificação

- **Resultado:** leitura estrutural mais precisa das duas figuras; confirmação de que a Figura 2.3(b) contém diagonais e pontos internos que não podem ser omitidos.
- **Não realizado:** transcrição gráfica integral, correspondência entre pontos gráficos e Cₖ, identificação de μ e λ como edge-paths, cálculo de μ·λ.
- **Sem alegação de novidade:** análise de uma triangulação publicada.
- **Sem alteração de dados combinatórios anteriores:** os face pairings e a tabela de 24 triângulos permanecem inalterados.

A próxima etapa deve construir o inventário de ocorrências gráficas e adjacências, sem atribuir equivalências por inspeção informal.
