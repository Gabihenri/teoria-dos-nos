# Etapa 583-CL — graus de incidência no sistema esparso original

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49714230655; certificado conferido.

## 1. Pergunta

A interseção tripla de 7.829 IDs (Etapa 583-CK) inclui 4.350 colunas de grau zero no padrão original de incidência. Esta etapa mede os graus das demais coordenadas comuns e compara-os com as coordenadas livres exclusivas de cada heurística.

## 2. Método

O script percorre as 1.629.156 linhas do arquivo esparso original e conta, para cada uma das 791.676 colunas, quantas equações possuem coeficiente não nulo naquela coluna. Em seguida calcula histogramas para:
- interseção tripla;
- interseção tripla sem as colunas isoladas;
- coordenadas livres exclusivas de cada uma das três heurísticas;
- colunas isoladas.

Os hashes do arquivo de equações e das três listas de coordenadas são verificados antes da análise.

## 3. Limites

O grau é uma propriedade do grafo bipartido de incidência do sistema original. Não é o posto linear, nem prova independência ou dependência de colunas. Grau zero identifica variáveis não restringidas pelas equações exportadas; grau positivo, por si só, não identifica uma direção canônica do núcleo.

O estudo não calcula ainda posto estrutural por emparelhamento máximo e não conclui conjugação não linear.

## 4. Resultado homologado

A CI `49714230655` foi aprovada; artefato `16961042851` conferido. Foram contadas exatamente 2.984.225 incidências não nulas nas 1.629.156 linhas e 791.676 colunas.

As 4.350 colunas de grau zero coincidem com as colunas isoladas já identificadas na interseção tripla. Excluindo-as, os 3.479 IDs comuns às três cartas têm graus originais entre 1 e 34, soma dos graus 38.302 e grau médio aproximado 11,0095.

Histograma dos 3.479 IDs não isolados comuns:

| Grau | Quantidade | Grau | Quantidade |
|---:|---:|---:|---:|
| 1 | 273 | 18 | 89 |
| 3 | 183 | 19 | 70 |
| 4 | 605 | 20 | 93 |
| 5 | 68 | 21 | 73 |
| 6 | 97 | 22 | 17 |
| 7 | 244 | 23 | 8 |
| 8 | 129 | 24 | 7 |
| 9 | 238 | 25 | 46 |
| 10 | 68 | 26 | 9 |
| 11 | 225 | 27 | 8 |
| 12 | 168 | 29 | 4 |
| 13 | 134 | 30 | 143 |
| 14 | 78 | 31 | 2 |
| 15 | 103 | 32 | 74 |
| 16 | 110 | 33 | 23 |
| 17 | 80 | 34 | 10 |

## 5. Interpretação

A estabilidade dos 3.479 IDs não isolados não é explicada por grau zero no grafo de incidência original. Entretanto, há 273 colunas de grau 1 entre eles, e graus positivos em geral não garantem independência nem uma direção canônica do núcleo. A lista continua sendo uma interseção empírica de três cartas de coordenadas.

O certificado está em `certificados/borromean_stage583cl_graus_incidencia_colunas_f5.json`. Não foi calculado emparelhamento máximo nem posto estrutural.
