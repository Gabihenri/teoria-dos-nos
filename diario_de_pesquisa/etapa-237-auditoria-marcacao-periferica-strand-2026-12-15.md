# Etapa 237 — Auditoria da marcação periférica na cúspide da strand — 15/12/2026

## 1. Objetivo

Converter as curvas meridiana μ e longitudinal λ indicadas na Figura 2.3(B) de Ibarra–Mathews–Purcell em edge-paths explícitos na triangulação do link da cúspide da strand, identificada na Etapa 236 pela classe C_s.

## 2. Evidência primária examinada

Foi examinada a versão PDF dos autores, seção 2.1, especialmente a Figura 2.3(B), página impressa 5 (página PDF de índice 4), além da Tabela 2.2 e do texto que a introduz.

A Figura 2.3(B) mostra a triangulação da vizinhança da cúspide da strand em uma faixa retangular. A direção μ está indicada verticalmente à esquerda e λ horizontalmente na base. Os triângulos estão rotulados pelo tetraedro de origem. O texto da página 4 afirma que as três cúspides herdam as triangulações mostradas na Figura 2.3.

Referência online: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

## 3. O que pode ser concluído

1. A marcação topológica da cúspide da strand distingue as direções meridiana μ e longitudinal λ.
2. A figura fornece uma representação geométrica retangular da triangulação e indica as direções das curvas periféricas.
3. A cúspide da strand é a componente de 24 triângulos identificada na Etapa 236; portanto, a figura deve ser interpretada sobre o link dessa classe.
4. A marcação visual é compatível com uma base periférica (μ,λ) do toro, mas a figura isolada não fornece uma tabela textual de ocorrências orientadas das arestas do link.

## 4. Lacuna combinatória precisa

Para obter edge-paths reprodutíveis precisamos construir uma bijeção entre cada pequeno triângulo desenhado na Figura 2.3(B) e a ocorrência local (t,v), com t o tetraedro e v o vértice ideal local pertencente a C_s. Além disso, cada lado do triângulo precisa ser associado à ocorrência (t,v,w; f) correspondente, com a identificação de face e a orientação induzida.

A Tabela 2.2 fornece os mapas de colagem entre faces de tetraedros, mas não fornece diretamente essa bijeção entre as posições no desenho da Figura 2.3(B) e os vértices locais numéricos 1,2,3. A figura rotula os tetraedros, mas a extração textual do PDF não preserva toda a incidência gráfica necessária para determinar sem ambiguidade qual dos três cantos de cada tetraedro está em cada posição.

Assim, não registramos sequências de arestas para μ ou λ nesta etapa. Também não calculamos a interseção algébrica entre esses caminhos, nem sua primitividade em H_1(T²;Z).

## 5. Procedimento correto para fechar a lacuna

1. Recuperar da Figura 2.1(c) a identificação dos vértices locais do tetraedro truncado com os rótulos geométricos r,r',p,x,y.
2. Construir uma tabela de incidência que associe cada triângulo da Figura 2.3(B) ao par (t,v) da classe C_s.
3. Para cada lado desenhado, registrar a face do tetraedro que o produz e a ocorrência orientada no link.
4. Ler os caminhos μ e λ como sequências de lados, incluindo as identificações nas bordas da faixa retangular.
5. Verificar fechamento por igualdade dos vértices inicial e final no quociente; verificar ∂μ=∂λ=0 no complexo de cadeias; reduzir as classes em H_1(T²;Z); calcular o determinante de interseção, que deve ser ±1 para uma base meridiano-longitude.
6. Só então transportar as cochains correspondentes ao modelo semissimplicial por flags.

Se a documentação gráfica continuar insuficiente, a alternativa é construir uma equivalência marcada entre o complexo do toro cuspídeo e uma apresentação celular padrão de T², usando a triangulação e os mapas de face, sem atribuir coordenadas locais por inspeção informal.

## 6. Resultado e classificação

Resultado: marcação periférica geométrica μ,λ confirmada na fonte primária; edge-paths combinatórios ainda não construídos.

Classificação: evidência bibliográfica direta para a marcação topológica; lacuna de tradução combinatória identificada; nenhum novo cálculo de homologia periférica ou produto cup/Massey realizado.

Não há alegação de originalidade nem de conclusão dos ciclos periféricos.

## 7. Próxima etapa

Etapa 238: construir a tabela de correspondência entre vértices locais dos tetraedros e rótulos geométricos da Figura 2.1(c), e depois entre esses dados e os triângulos da Figura 2.3(B). Se essa correspondência não puder ser determinada univocamente a partir das figuras e da Tabela 2.2, documentar a ambiguidade formalmente e construir uma equivalência marcada com o toro padrão.