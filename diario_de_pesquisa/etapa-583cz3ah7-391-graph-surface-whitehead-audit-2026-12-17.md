# Etapa 583-CZ.3-AH.7.391 — auditoria reutilizável de órbitas em grafos de superfícies

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Reutilizar o mecanismo de certificados da AH.7.390 em duas famílias anteriores de grafos de superfícies: o ciclo triangular de três anéis (AH.385) e o grafo de quatro pares de calças com cinco colagens (AH.386).

## Método

O novo verificador importa os resultados e rotinas de AH.385, AH.386 e AH.390. Para pares de apresentações com um único relator, enumera:
- todos os 12.288 movimentos tipo II no posto 6, quando esse for o posto;
- todas as 46.080 permutações assinadas tipo I no posto 6;
- classes cíclicas de imagens com comprimento preservado;
- interseções entre os conjuntos de vizinhos de um passo, guardando as imagens e os parâmetros de cada movimento como certificado.

O método é parametrizado pelo posto efetivo, portanto as contagens se ajustam ao posto de cada relator.

## Tratamento de apresentações sem relatores

Se ambas as apresentações reduzidas não têm relatores e têm o mesmo número de geradores, o resultado identifica o mesmo grupo livre abstrato pelo posto. Isso **não** é registrado como certificado de mudança de base de Nielsen entre as bases concretas. A construção explícita dessa mudança é um problema separado.

Apresentações com múltiplos relatores não são tratadas pelo algoritmo de relator único nesta etapa.

## Arquivos

- `scripts/verify_stage583cz3ah7_391_graph_surface_whitehead_audit.py`
- `scripts/tests/test_stage583cz3ah7_391_graph_surface_whitehead_audit.py`
- `.github/workflows/verify-stage583cz3ah7-391.yml`

## Critérios epistemológicos

- Uma interseção não vazia, com imagens verificadas, produz um caminho de dois movimentos entre as classes cíclicas dos relatores.
- Uma interseção vazia só exclui o caminho direto de dois movimentos considerado; não exclui uma cadeia mais longa.
- Igualdade de postos de grupos livres classifica o tipo abstrato, mas não fornece uma transformação explícita das bases.
- Nenhuma conclusão é extrapolada dos exemplos para todos os grafos finitos de superfícies.

## Estado de validação

A homologação depende da execução da CI AH.7.391. Os resultados numéricos finais serão registrados após a execução; até lá, esta etapa permanece em validação.
