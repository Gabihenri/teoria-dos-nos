# Etapa 259 — Correção dos vértices da cúspide: incidências de extremidades — 15/12/2026

## 1. Descoberta e correção principal

A reconstrução anterior confundia duas noções diferentes:
- classe de uma aresta ideal não orientada da triangulação tridimensional;
- vértice do link de uma cúspide, que é uma incidência de uma extremidade dessa aresta com o vértice ideal da cúspide.

Uma aresta ideal cujas duas extremidades pertencem à mesma cúspide contribui com **dois** vértices distintos para o link da cúspide. Portanto, quocientar diretamente as arestas não orientadas e usar suas classes como vértices do link funde extremidades que precisam permanecer distintas.

A Etapa 251 e versões anteriores do script usaram as oito classes de arestas ideais globais como se fossem os vértices do link. Essa identificação está incorreta. As oito classes continuam sendo classes de arestas da triangulação 3D; não são os vértices da triangulação da cúspide.

## 2. Construção correta por incidências orientadas

Para cada tetraedro (t=0,ldots,7), vértice local da cúspide (vin{1,2,3}) e outro vértice local (w
e v), consideramos a ocorrência
[
(t,v,w).
]
Ela representa a extremidade (v) da aresta local não orientada ({v,w}).

Há (8cdot3cdot3=72) ocorrências de canto. Em cada face pairing, a permutação de vértices transporta a ocorrência ((t,v,w)) para ((u,phi(v),phi(w))). O quociente dessas incidências, e não o quociente das arestas sem orientação, fornece os vértices do link.

A reconstrução independente por union-find produziu **12 classes** de incidências de extremidade.

## 3. Classes de vértices do link

Com IDs canônicos ordenados pelo menor representante, as classes são:

- (V_0): (0,1,0), (0,2,0), (1,1,0), (2,3,0), (3,1,0), (3,3,0)
- (V_1): (0,1,2), (1,3,2), (2,1,2), (3,1,3), (4,2,3), (5,1,3), (6,3,2), (7,1,2)
- (V_2): (0,1,3), (1,1,2), (4,1,3), (5,1,2)
- (V_3): (0,2,1), (1,2,3), (2,2,1), (3,3,1), (4,3,2), (5,3,1), (6,2,3), (7,2,1)
- (V_4): (0,2,3), (1,1,3), (2,3,2), (3,1,2), (4,1,2), (5,3,2), (6,1,2), (7,1,3)
- (V_5): (0,3,0), (1,2,0), (1,3,0), (2,1,0), (2,2,0), (3,2,0)
- (V_6): (0,3,1), (1,2,1), (4,3,1), (5,2,1)
- (V_7): (0,3,2), (1,3,1), (2,2,3), (3,2,1), (4,2,1), (5,2,3), (6,2,1), (7,3,1)
- (V_8): (2,1,3), (3,2,3), (6,3,1), (7,3,2)
- (V_9): (2,3,1), (3,3,2), (6,1,3), (7,2,3)
- (V_{10}): (4,1,0), (4,2,0), (5,1,0), (6,3,0), (7,1,0), (7,3,0)
- (V_{11}): (4,3,0), (5,2,0), (5,3,0), (6,1,0), (6,2,0), (7,2,0)

O perfil das valências, isto é, o número de ocorrências de canto em cada classe, é:
[
(4,4,4,4,6,6,6,6,8,8,8,8).
]
A soma é (72), como deve ocorrer para os 72 cantos dos 24 triângulos.

## 4. Tabela corrigida dos 24 triângulos

Cada linha indica, para a ocorrência triangular ((t,v)), a classe (V_k) do canto oposto ao vértice local (w):

| (t) | (v) | (wmapsto V_k) |
|---:|---:|---|
| 0 | 1 | 0→V₀, 2→V₁, 3→V₂ |
| 0 | 2 | 0→V₀, 1→V₃, 3→V₄ |
| 0 | 3 | 0→V₅, 1→V₆, 2→V₇ |
| 1 | 1 | 0→V₀, 2→V₂, 3→V₄ |
| 1 | 2 | 0→V₅, 1→V₆, 3→V₃ |
| 1 | 3 | 0→V₅, 1→V₇, 2→V₁ |
| 2 | 1 | 0→V₅, 2→V₁, 3→V₈ |
| 2 | 2 | 0→V₅, 1→V₃, 3→V₇ |
| 2 | 3 | 0→V₀, 1→V₉, 2→V₄ |
| 3 | 1 | 0→V₀, 2→V₄, 3→V₁ |
| 3 | 2 | 0→V₅, 1→V₇, 3→V₈ |
| 3 | 3 | 0→V₀, 1→V₃, 2→V₉ |
| 4 | 1 | 0→V₁₀, 2→V₄, 3→V₂ |
| 4 | 2 | 0→V₁₀, 1→V₇, 3→V₁ |
| 4 | 3 | 0→V₁₁, 1→V₆, 2→V₃ |
| 5 | 1 | 0→V₁₀, 2→V₂, 3→V₁ |
| 5 | 2 | 0→V₁₁, 1→V₆, 3→V₇ |
| 5 | 3 | 0→V₁₁, 1→V₃, 2→V₄ |
| 6 | 1 | 0→V₁₁, 2→V₄, 3→V₉ |
| 6 | 2 | 0→V₁₁, 1→V₇, 3→V₃ |
| 6 | 3 | 0→V₁₀, 1→V₈, 2→V₁ |
| 7 | 1 | 0→V₁₀, 2→V₁, 3→V₄ |
| 7 | 2 | 0→V₁₁, 1→V₃, 3→V₉ |
| 7 | 3 | 0→V₁₀, 1→V₇, 2→V₈ |

## 5. Auditoria das arestas e da característica de Euler

Os 72 lados orientados dos 24 triângulos são emparelhados reciprocamente pelos 32 face pairings da Tabela 2.2, formando 36 órbitas de arestas do link. É importante contar órbitas de lados, não pares distintos de extremos: o link é um complexo com incidências e arestas paralelas podem ter os mesmos extremos.

Assim:
[
V=12,qquad E=36,qquad F=24,
]
e
[
chi=V-E+F=12-36+24=0.
]

A auditoria local adicional constrói o link de cada vértice do link:
- cada um dos 12 links locais é conexo;
- cada vértice desses grafos locais tem grau 2;
- portanto cada link local é um ciclo.

O 1-esqueleto do link é conexo. Isso confirma que o quociente é uma superfície triangulada fechada e conexa; com a orientabilidade herdada do complemento orientável dos Borromeanos e (chi=0), a superfície é um toro.

## 6. Correções de conclusões anteriores

Devem ser corrigidas as afirmações anteriores de que:
- o link da cúspide da strand teria oito vértices;
- o perfil (6,6,6,6,8,8,16,16) seria o perfil de valências dos vértices do link;
- a característica de Euler do link seria calculada usando oito vértices.

As oito classes anteriores são as classes de arestas ideais não orientadas da triangulação 3D. O link tem 12 vértices, que são classes de incidências de extremidade.

A tabela de 24 triângulos da Etapa 251 deve ser substituída pela tabela da seção 4 quando o assunto forem vértices do link. Os dados de face pairings e a contagem de 24 triângulos permanecem.

## 7. Código e reprodutibilidade

O script `scripts/borromean_strand_cusp_link.py` foi corrigido para manter separadas as classes de arestas 3D e as classes de incidências de extremidade no link. A lógica foi verificada por uma recomputação independente em Python: 12 classes de canto, 24 triângulos, 36 órbitas de lados, reciprocidade dos emparelhamentos, conectividade e ciclos nos 12 links locais.

**Ressalva:** o arquivo atualizado no GitHub ainda precisa ser executado no ambiente de execução do projeto para confirmar a saída do próprio script; esta etapa não declara CI nem execução remota do script.

## 8. Classificação

**Resultado matemático/combinatório:** correção da construção dos vértices do link e obtenção de uma triangulação de toro com contagens (12,36,24).

**Correção de erro:** substituição da interpretação anterior de oito classes de arestas globais como oito vértices do link.

**Não realizado:** correspondência entre (V_0,ldots,V_{11}) e os pontos geométricos (r,r',x,y,p) da Figura 2.3(b), nem edge-paths de (mu) e (lambda).

Não há alegação de novidade: trata-se de reconstrução e auditoria da triangulação publicada.
