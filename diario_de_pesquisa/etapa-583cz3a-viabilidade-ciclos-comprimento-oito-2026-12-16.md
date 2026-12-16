# Etapa 583-CZ.3-A — viabilidade da enumeração de ciclos de comprimento oito

**Data:** 16/12/2026  
**Estado:** diagnóstico combinatório em CI; não homologado até aprovação.

## Pergunta

Antes de afirmar qualquer contagem de ciclos simples de comprimento oito, avaliar se a estratégia direta de enumerar pares de caminhos simples de comprimento quatro é computacionalmente adequada.

## Redução

Todo ciclo simples de comprimento oito num grafo bipartido contém dois vértices opostos de uma das partes ligados por dois caminhos simples de comprimento quatro, internamente disjuntos. A enumeração ingênua materializaria bilhões de caminhos e depois compararia pares com mesmos extremos e interiores disjuntos.

## Contagem de viabilidade

Para cada centro v e cada par ordenado de vizinhos distintos x,y, o número de pares de extremos candidatos é (deg(x)-1)(deg(y)-1) - |(N(x)\\{v}) intersect (N(y)\\{v})|. A interseção subtrai casos em que os dois extremos coincidem, garantindo que o caminho de comprimento quatro seja simples. A soma sobre todos os centros dá o número de caminhos orientados; cada caminho não orientado é contado nas duas orientações.

## Resultado local preliminar

Reconstruindo a fonte auditada 583-CC:
- vértices-equação: 1.629.156;
- vértices-incógnita: 791.676;
- arestas: 2.984.225;
- maior grau do lado das equações: 56;
- maior grau do lado das incógnitas: 40;
- caminhos simples orientados de comprimento quatro, pelo lado das equações: **4.773.931.382**;
- caminhos simples orientados de comprimento quatro, pelo lado das incógnitas: **4.773.931.382**;
- caminhos não orientados por lado: **2.386.965.691**.

O máximo de caminhos orientados com centro fixo foi 927.680 no lado das equações; o certificado CI registrará também o máximo do lado das incógnitas.

## Consequência metodológica

A materialização de todos os caminhos não é a estratégia adequada: são mais de 4,7 bilhões por lado, antes de agrupar extremos e procurar pares internamente disjuntos. A etapa não conta ciclos de comprimento oito. Ela justifica rejeitar a enumeração ingênua e orientar a próxima investigação para técnicas de contagem por interseções, ordenação por degenerescência ou decomposição por componentes.

## Arquivos

- `scripts/borromean_stage583cz3a_length4_path_feasibility.cpp`
- `.github/workflows/verify-stage583cz3a.yml`

## Ressalvas

- Caminhos simples de comprimento quatro são apenas candidatos estruturais; não equivalem a ciclos simples de comprimento oito.
- Nenhum total de ciclos de comprimento oito é afirmado nesta etapa.
- A fonte é o grafo de incidência sem rótulos dos coeficientes; não é nulidade da matriz sobre F5 nem invariante de nó/enlace.
- A homologação depende da CI reproduzir os totais dos dois lados e do certificado ser auditado.
