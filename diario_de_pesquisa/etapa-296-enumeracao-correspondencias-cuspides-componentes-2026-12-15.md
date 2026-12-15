# Etapa 296 — Enumeração das correspondências não marcadas entre cúspides e componentes — 15/12/2026

## Objetivo
Quantificar exatamente a liberdade de identificação entre a cúspide knot-strand da triangulação de Ibarra–Mathews–Purcell e os componentes rotulados m1,m2,m3 no diagrama de Meilhan, sem declarar uma isotopia marcada inexistente.

## Fonte geométrica da triangulação
A leitura da fonte primária foi aprofundada na página impressa 4:
- Ibarra–Mathews–Purcell, §2.1, Figura 2.1(A) mostra os dois crossing circles com discos sombreados e a knot strand no plano de projeção;
- a Tabela 2.2 fornece os emparelhamentos dos oito tetraedros;
- o texto afirma que cada crossing-circle cusp pode ser removido retirando quatro tetraedros;
- a Figura 2.3(B) identifica o bairro da knot-strand cusp;
- a análise celular já certificada nas Etapas 284 e anteriores dá as classes de 4, 4 e 24 triângulos.
A fonte distingue geometricamente os papéis, mas não fornece uma função para os rótulos m1,m2,m3 de Meilhan.

## Dados do diagrama de Meilhan
A Figura do Exemplo 3.6 nomeia três componentes e os arcos m_i,n_i. A nota de rodapé 2 fixa o meridiano positivo baseado do lado do leitor. Os dados de incidência e Gauss das Etapas 287–288 e a simetria C3 da Etapa 285/295 mostram que a permutação cíclica dos três rótulos preserva os dados codificados.

## Enumeração
O novo script scripts/borromean_unmarked_cusp_component_bijections.py:
1. importa a decomposição de cúspides derivada das colagens e verifica os tamanhos (4,4,24);
2. verifica a ação cíclica C3 na tabela de cruzamentos e nas palavras de Gauss;
3. enumera as bijeções entre os três papéis geométricos (knot-strand, crossing-circle A, crossing-circle B) e os três componentes nomeados de Meilhan.

Há exatamente 3! = 6 bijeções não marcadas. Para cada escolha de rótulo do knot-strand cusp há duas atribuições possíveis dos dois crossing-circle cusps aos rótulos restantes. A órbita C3 mostra diretamente que cada um dos três rótulos m1,m2,m3 pode ocupar o papel knot-strand sem alterar a informação combinatória atual.

## Resultado
**Demonstrado:** os dados atuais não escolhem um rótulo único para a knot-strand cusp. A lista de possibilidades é {m1,m2,m3}; a enumeração não marcada contém seis bijeções de papéis para rótulos.

**Não demonstrado:** que todas as seis bijeções sejam realizadas por isotopias ambiente que preservam orientação, basepoints, meridianos positivos e longitudes. A enumeração é de candidatas combinatórias, não de homeomorfismos marcados.

**Dado necessário para avançar:** um mapa efetivo entre a Figura 2.1(A)/Tabela 2.2 de Ibarra–Mathews–Purcell e o diagrama de Meilhan, com correspondência dos componentes e dos caminhos periféricos. A posição no desenho não basta.

## Classificação
- **Certificado:** classes de cúspides (4,4,24), simetria C3 dos dados de Meilhan e enumeração de seis bijeções não marcadas.
- **Conclusão:** não há identificação única de m_i a partir dos dados atuais.
- **Em aberto:** correspondência geométrica marcada e compatibilidade periférica.
- **Não alegado:** realização topológica de todas as seis bijeções, writhe, novidade.

## Próxima etapa
Tentar construir mapas candidatos explicitamente usando os vértices ideais e as quatro colagens dos crossing-circle cusps. Primeiro, obter automorfismos do complexo semissimplicial que preservem a cúspide de 24 triângulos e permutem as duas cúspides de quatro triângulos; depois testar se a ação induzida na apresentação periférica é compatível com as permutações do diagrama. Não assumir que a simetria existe apenas porque os links cusp têm a mesma contagem celular.

## Referências
- D. Ibarra, D. V. Mathews e J. S. Purcell, *On Geometric Triangulations of Double Twist Knots*, §2.1, Tabela 2.2, Figuras 2.1 e 2.3. https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf
- J.-B. Meilhan, *Linking number and Milnor invariants*, Exemplo 3.6 e nota 2. https://arxiv.org/abs/1812.03319
- Certificados e scripts das Etapas 284–295.
