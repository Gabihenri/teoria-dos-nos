# Etapa 240 — Valências do link e restrição das identificações geométricas — 15/12/2026

## 1. Objetivo

Avançar na comparação entre o link combinatório reconstruído na Etapa 239 e a Figura 2.3(b), sem presumir uma correspondência geométrica não verificada.

## 2. Construção e contagens

A partir dos 24 triângulos (t,v) e dos 36 lados emparelhados, cada lado do link foi registrado como uma aresta entre duas classes de arestas ideais. A contagem de incidências fornece as valências dos oito vértices do link:

| Classe | Valência |
|---:|---:|
| 0 | 12 |
| 1 | 12 |
| 2 | 32 |
| 3 | 16 |
| 4 | 32 |
| 5 | 16 |
| 6 | 12 |
| 7 | 12 |

Perfil ordenado: (12,12,12,12,16,16,32,32). A soma das valências é 144, igual a duas vezes as 72 incidências orientadas de lados.

## 3. Comparação com a Figura 2.3(b)

A figura mostra oito vértices no toro após as identificações das bordas do retângulo fundamental. Os rótulos aparecem com multiplicidades geométricas: um r, um r′, dois x, dois p e dois y no quociente (as ocorrências nas bordas esquerda/direita representam o mesmo vértice).

O perfil separa três grupos: classes 2 e 4 têm valência 32; classes 3 e 5 têm valência 16; classes 0,1,6,7 têm valência 12. Essa separação é um invariante útil, mas não certifica, isoladamente, que os grupos correspondam respectivamente a p, x e {r,r′,y,y}. Não atribuímos esses rótulos sem comparar também as incidências dos triângulos.

## 4. Ambiguidade residual

Se a hipótese sugerida pelo desenho — dois vértices p, dois x, um r, um r′ e dois y — for imposta, as valências restringem a correspondência a duas classes de valência 32 para p, duas de valência 16 para x e quatro de valência 12 para r,r′ e os dois y.

Antes de usar adjacências e rótulos dos triângulos para reduzir as possibilidades, há 2!·2!·4! = 96 atribuições compatíveis apenas com essas multiplicidades e valências. Esse número é uma contagem de candidatos sob a hipótese indicada, não o número de isomorfismos efetivamente realizados.

## 5. Verificação computacional

O script scripts/borromean_strand_cusp_link.py foi ampliado para calcular as valências a partir dos 24 triângulos, exigir o perfil calculado e imprimir as valências por classe. A verificação depende da mesma transcrição da Tabela 2.2 usada na Etapa 239; não é uma verificação independente da transcrição da fonte.

Não foram calculados caminhos periféricos μ e λ, nem a interseção algébrica entre eles.

## 6. Próxima etapa

Na Etapa 241, usar a incidência dos triângulos rotulados Δᵢʲ na Figura 2.3(b), não apenas as valências, para filtrar as 96 atribuições candidatas. O critério será preservar simultaneamente os rótulos dos tetraedros, a adjacência dos lados e as identificações do retângulo fundamental. Se a extração gráfica não fixar uma única atribuição, registrar a ambiguidade residual e não escolher uma arbitrariamente.