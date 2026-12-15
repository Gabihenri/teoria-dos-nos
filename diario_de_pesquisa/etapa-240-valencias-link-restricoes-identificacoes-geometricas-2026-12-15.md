# Etapa 240 — Valências do link e restrição das identificações geométricas — 15/12/2026

## 1. Objetivo

Avançar na comparação entre o link combinatório reconstruído na Etapa 239 e a Figura 2.3(b), sem presumir uma correspondência geométrica não verificada.

## 2. Construção e contagens

A partir dos 24 triângulos (t,v) e dos 36 lados emparelhados, cada lado do link foi registrado como uma aresta entre duas classes de arestas ideais. A contagem de incidências fornece os graus dos oito vértices no grafo 1-esquelético do link:

| Classe | Valência |
|---:|---:|
| 0 | 6 |
| 1 | 6 |
| 2 | 16 |
| 3 | 8 |
| 4 | 16 |
| 5 | 8 |
| 6 | 6 |
| 7 | 6 |

Perfil ordenado: (6,6,6,6,8,8,16,16). A soma dos graus é 72 = 2×36, como esperado para um grafo com 36 arestas contando multiplicidades. Cada aresta do quociente aparece duas vezes entre os 72 lados de triângulos; dividimos essa multiplicidade por dois antes de obter os graus.

## 3. Comparação com a Figura 2.3(b)

A figura mostra oito vértices no toro após as identificações das bordas do retângulo fundamental. Os rótulos aparecem com multiplicidades geométricas: um r, um r′, dois x, dois p e dois y no quociente (as ocorrências nas bordas esquerda/direita representam o mesmo vértice).

O perfil separa três grupos: classes 2 e 4 têm grau 16; classes 3 e 5 têm grau 8; classes 0,1,6,7 têm grau 6. Essa separação é um invariante útil, mas não certifica, isoladamente, que os grupos correspondam respectivamente a p, x e {r,r′,y,y}. Não atribuímos esses rótulos sem comparar também as incidências dos triângulos.

## 4. Ambiguidade residual

Se a hipótese sugerida pelo desenho — dois vértices p, dois x, um r, um r′ e dois y — for imposta, as valências restringem a correspondência a duas classes de grau 16 para p, duas de grau 8 para x e quatro de grau 6 para r,r′ e os dois y.

Antes de usar adjacências e rótulos dos triângulos para reduzir as possibilidades, há 2!·2!·4! = 96 atribuições compatíveis apenas com essas multiplicidades e valências. Esse número é uma contagem de candidatos sob a hipótese indicada, não o número de isomorfismos efetivamente realizados.

## 5. Verificação computacional

O script scripts/borromean_strand_cusp_link.py foi ampliado para calcular os graus após emparelhar os 72 lados em 36 arestas, exigir o perfil calculado e imprimir as valências por classe. A verificação depende da mesma transcrição da Tabela 2.2 usada na Etapa 239; não é uma verificação independente da transcrição da fonte.

Não foram calculados caminhos periféricos μ e λ, nem a interseção algébrica entre eles.

## 6. Próxima etapa

Na Etapa 241, usar a incidência dos triângulos rotulados Δᵢʲ na Figura 2.3(b), não apenas as valências, para filtrar as 96 atribuições candidatas. O critério será preservar simultaneamente os rótulos dos tetraedros, a adjacência dos lados e as identificações do retângulo fundamental. Se a extração gráfica não fixar uma única atribuição, registrar a ambiguidade residual e não escolher uma arbitrariamente.