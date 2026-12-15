# Etapa 268 — Marcação das 24 faces e ciclos periféricos da cúspide strand — 15/12/2026

## 1. Fonte primária

Foi reaberta a versão integral do artigo de Ibarra, Mathews e Purcell, *On Geometric Triangulations of Double Twist Knots*, e inspecionada a Figura 2.3(B), página impressa 5 (PDF, página de índice 4).

Fonte: https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A Tabela 2.2 relaciona os tetraedros (t=0,ldots,7) aos rótulos (Delta_i^j); a Figura 2.3(B) mostra as 24 regiões triangulares, com três ocorrências de cada rótulo, e indica (mu) verticalmente para cima e (lambda) horizontalmente para a direita. A última linha da Tabela 2.2 imprime novamente (Delta_4^1) para (t=7), mas a figura identifica essa região como (Delta_4^2), conforme a correção cruzada já documentada na Etapa 248.

## 2. Verificação da correspondência da Etapa 267

Usamos:
- as faces locais (F_{r,c,k}) e as posições (P_{i,j}), (X_{r,c}) da Etapa 266;
- as classes globais de vértices (V_0,ldots,V_{11}) e os três cantos de cada (T_{t,v}) da Etapa 259;
- a correspondência face-a-face registrada na Etapa 267;
- o multigrafo dual etiquetado da Etapa 261.

Foram refeitas duas verificações independentes da tabela de correspondência:

1. **Cantos:** para cada uma das 24 faces locais, o conjunto de três classes globais coincide exatamente com o conjunto de cantos do triângulo (T_{t,v}) atribuído. Resultado: 24/24 coincidências.
2. **Adjacências internas:** as 30 adjacências entre faces que compartilham arestas no desenvolvimento correspondem a 30 adjacências do grafo dual da Etapa 261. As seis adjacências restantes do grafo dual são precisamente as seis que surgem das colagens de fronteira da Etapa 267.

Essa verificação também confirma a bijeção: os 24 pares ((t,v)) aparecem uma única vez. A igualdade de conjuntos de cantos, isoladamente, não bastaria; a compatibilidade das 30 adjacências fornece a segunda verificação combinatória.

## 3. Marcação dos 24 triângulos por (Delta_i^j)

A correspondência de cada (T_{t,v}) ao tetraedro (t), junto à Tabela 2.2, determina o rótulo (Delta_i^j) da face local:

| Face local | (T_{t,v}) | Rótulo na Figura 2.3(B) |
|---|---|---|
| (F_{0,0,1}) | (T_{0,1}) | (Delta_1^1) |
| (F_{0,0,2}) | (T_{5,1}) | (Delta_2^2) |
| (F_{0,0,3}) | (T_{4,1}) | (Delta_1^2) |
| (F_{0,0,4}) | (T_{1,1}) | (Delta_2^1) |
| (F_{0,1,1}) | (T_{1,3}) | (Delta_2^1) |
| (F_{0,1,2}) | (T_{4,2}) | (Delta_1^2) |
| (F_{0,2,1}) | (T_{1,2}) | (Delta_2^1) |
| (F_{0,2,2}) | (T_{4,3}) | (Delta_1^2) |
| (F_{0,2,3}) | (T_{5,2}) | (Delta_2^2) |
| (F_{0,2,4}) | (T_{0,3}) | (Delta_1^1) |
| (F_{0,3,1}) | (T_{0,2}) | (Delta_1^1) |
| (F_{0,3,2}) | (T_{5,3}) | (Delta_2^2) |
| (F_{1,0,1}) | (T_{7,1}) | (Delta_4^2) |
| (F_{1,0,2}) | (T_{3,1}) | (Delta_4^1) |
| (F_{1,1,1}) | (T_{7,3}) | (Delta_4^2) |
| (F_{1,1,2}) | (T_{3,2}) | (Delta_4^1) |
| (F_{1,1,3}) | (T_{2,1}) | (Delta_3^1) |
| (F_{1,1,4}) | (T_{6,3}) | (Delta_3^2) |
| (F_{1,2,1}) | (T_{6,2}) | (Delta_3^2) |
| (F_{1,2,2}) | (T_{2,2}) | (Delta_3^1) |
| (F_{1,3,1}) | (T_{6,1}) | (Delta_3^2) |
| (F_{1,3,2}) | (T_{2,3}) | (Delta_3^1) |
| (F_{1,3,3}) | (T_{3,3}) | (Delta_4^1) |
| (F_{1,3,4}) | (T_{7,2}) | (Delta_4^2) |

Cada um dos oito rótulos (Delta_i^j) aparece exatamente três vezes, conforme a figura.

## 4. Caminho meridiano (mu)

A seta (mu) percorre a lateral esquerda do retângulo de baixo para cima. Com a identificação dos vértices da Etapa 267:
[
P_{2,0}=V_0,qquad P_{1,0}=V_4,qquad P_{0,0}=V_0.
]

Portanto, o caminho orientado é:
[
oxed{mu:quad V_0\longrightarrow V_4\longrightarrow V_0.}
]

As duas arestas são ocorrências distintas, embora tenham o mesmo par de extremos globais. Em termos de lados dos triângulos do link:
- o segmento (P_{2,0}P_{1,0}) é o lado 3 de (T_{3,1});
- o segmento (P_{1,0}P_{0,0}) é o lado 2 de (T_{1,1}).

Na tabela da Etapa 261, esses lados são pareados, respectivamente, com os lados 1 de (T_{2,3}) e 1 de (T_{0,2}). A direção de percurso permanece a indicada pela seta (mu) na Figura 2.3(B).

## 5. Caminho longitudinal (lambda)

A seta (lambda) percorre a base do retângulo da esquerda para a direita. As classes dos pontos inferiores são:
[
(P_{2,0},P_{2,1},P_{2,2},P_{2,3},P_{2,4})
=(V_0,V_1,V_5,V_3,V_0).
]

Assim:
[
oxed{\lambda:quad V_0\longrightarrow V_1\longrightarrow V_5\longrightarrow V_3\longrightarrow V_0.}
]

Os quatro segmentos correspondem aos seguintes lados de triângulos:
- (P_{2,0}P_{2,1}): lado 2 de (T_{3,1});
- (P_{2,1}P_{2,2}): lado 3 de (T_{2,1});
- (P_{2,2}P_{2,3}): lado 3 de (T_{2,2});
- (P_{2,3}P_{2,4}): lado 2 de (T_{3,3}).

Os vizinhos correspondentes, segundo a Etapa 261, são (T_{0,1}), (T_{1,3}), (T_{1,2}) e (T_{0,2}), respectivamente. Isso especifica os lados no multigrafo dual, sem confundir arestas paralelas com um único par de extremos.

## 6. Interseção e orientação

No desenvolvimento retangular, os representantes de (mu) e (lambda) encontram-se apenas no canto inferior esquerdo. Depois da colagem, esse canto é (V_0). O retângulo é um domínio fundamental do toro, e os dois lados adjacentes representam as direções primitivas vertical e horizontal.

Consequentemente, os ciclos têm número de interseção algébrico de valor absoluto um:
[
|\langle\mu,\lambda\rangle|=1.
]
O sinal depende da convenção de orientação escolhida para a superfície da cúspide. Com a orientação planar usual (horizontal para a direita, vertical para cima), a ordem ((\lambda,\mu)) tem sinal positivo e a ordem ((\mu,\lambda)), negativo.

Isso confirma que os caminhos representam uma base integral de (H_1(T^2;\mathbb Z)), com a convenção de orientação indicada. A etapa ainda não identifica automaticamente esses ciclos com cociclos de Fox; para isso é necessário aplicar a restrição cochain (i^\#) ao modelo semissimplicial e comparar as avaliações.

## 7. Conclusão e pendências

**Resultados desta etapa:**
- correspondência das 24 faces com os rótulos (Delta_i^j);
- confirmação dos 24 cantos e das 30 adjacências internas;
- edge-path meridiano (mu=V_0\to V_4\to V_0);
- edge-path longitudinal (lambda=V_0\to V_1\to V_5\to V_3\to V_0);
- interseção periférica de valor absoluto um.

**Ainda pendente:**
1. registrar os caminhos como cadeias orientadas no complexo semissimplicial, com IDs globais inequívocos das 36 órbitas de arestas;
2. calcular as avaliações das cochains meridianas (u_a,u_b,u_c) nesses ciclos;
3. confrontar a base periférica geométrica com a convenção algébrica das longitudes preferidas e transportar a marcação para os produtos cup/Massey.

Não há alegação de novidade. Trata-se da reconstrução explícita da marcação periférica de uma triangulação publicada.

## 8. Referências

- Ibarra, D.; Mathews, D. V.; Purcell, J. S., *On Geometric Triangulations of Double Twist Knots*, Tabela 2.2 e Figura 2.3(B), pp. 4–5. https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf
- Etapas 259, 261, 266 e 267 deste diário, para os dados combinatórios e as auditorias cruzadas.
