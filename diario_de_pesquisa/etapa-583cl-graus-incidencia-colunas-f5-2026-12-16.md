# Etapa 583-CL — graus de incidência no sistema esparso original

**Data:** 16/12/2026  
**Estado:** script e workflow publicados; CI pendente.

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
