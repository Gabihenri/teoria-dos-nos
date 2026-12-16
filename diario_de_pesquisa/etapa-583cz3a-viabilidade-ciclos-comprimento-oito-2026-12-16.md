# Etapa 583-CZ.3-A — viabilidade da enumeração de ciclos de comprimento oito

**Data:** 16/12/2026  
**Estado:** homologada como diagnóstico de viabilidade; CI 49730499800 aprovada; certificado 16967204798 auditado.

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
- caminhos simples orientados de comprimento quatro, pelo lado das equações: **2.528.166.848**;
- caminhos simples orientados de comprimento quatro, pelo lado das incógnitas: **2.245.764.534**;
- caminhos não orientados por lado: **2.386.965.691**.

A soma nos dois lados é 4.773.931.382 caminhos orientados. Em caminhos não orientados, são 1.264.083.424 no lado das equações e 1.122.882.267 no lado das incógnitas. O máximo de caminhos orientados com centro fixo foi 546.812 no lado das equações e 927.680 no lado das incógnitas. Os lados não têm a mesma contagem; não se deve impor uma falsa simetria.

## Consequência metodológica

A materialização de todos os caminhos não é a estratégia adequada: são mais de 4,7 bilhões por lado, antes de agrupar extremos e procurar pares internamente disjuntos. A etapa não conta ciclos de comprimento oito. Ela justifica rejeitar a enumeração ingênua e orientar a próxima investigação para técnicas de contagem por interseções, ordenação por degenerescência ou decomposição por componentes.

## Arquivos

- `scripts/borromean_stage583cz3a_length4_path_feasibility.cpp`
- `.github/workflows/verify-stage583cz3a.yml`

## Ressalvas

- Caminhos simples de comprimento quatro são apenas candidatos estruturais; não equivalem a ciclos simples de comprimento oito.
- Nenhum total de ciclos de comprimento oito é afirmado nesta etapa.
- A fonte é o grafo de incidência sem rótulos dos coeficientes; não é nulidade da matriz sobre F5 nem invariante de nó/enlace.
- A CI reproduziu os totais dos dois lados e o certificado foi baixado, descompactado e teve os hashes recalculados. A homologação cobre apenas este diagnóstico de caminhos, não uma contagem de ciclos 8.

## Homologação e auditoria

- CI [49730499800](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49730499800): conclusão `success`; download da fonte, verificação SHA-256, compilação estrita, execução e validação JSON concluídos.
- Artefato CI: 16967204798, `borromean-stage583cz3a-path-feasibility`.
- SHA-256 do ZIP: `c1810c3104ff8704aadd9377101e6d346c2c13891781133796b1bb581c9efb3f`.
- SHA-256 do JSON extraído: `566b80d8b82967d7e00dcc8045f4c5f32a2cebbfa639c9e367686bbacaae8387`.
- Certificado versionado: `certificados/borromean_stage583cz3a_length4_path_feasibility.json`.
- A auditoria confirmou que as contagens dos dois lados são distintas: 2.528.166.848 no lado das equações e 2.245.764.534 no lado das incógnitas. A soma de ambos os lados é 4.773.931.382 caminhos orientados.

A subetapa 583-CZ.3-A fica homologada como estudo de viabilidade. A contagem dos ciclos simples de comprimento oito permanece em aberto.
