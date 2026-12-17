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


## Resultado da execução

A CI executou o verificador e os quatro testes com sucesso.

### Ciclo triangular de três anéis (AH.385)

- Apresentações reduzidas: posto 2, um relator cíclico de comprimento 4.
- Enumeração por relator: 16 movimentos tipo II e 8 permutações assinadas tipo I.
- Classes distintas alcançadas: 1 em cada lado; interseção: 1.
- Certificado comum: classe `[-2,-1,2,1]`.
- Movimento tipo II em ambos os lados: multiplicador (x_1), subconjunto ({x_1}), imagem `[-1,-2,1,2]`.

Logo, as duas apresentações de (pi_1) para o ciclo triangular têm conexão explícita em dois movimentos, aqui com a mesma transformação tipo II em cada lado. A validação é específica às apresentações produzidas por AH.385.

### Grafo de quatro pares de calças (AH.386)

- As apresentações reduzidas têm zero relatores e posto livre 5.
- A classificação identifica ambas como o grupo livre abstrato (F_5).
- Não foi produzido certificado de Nielsen que transporte uma base concreta à outra; o diário não afirma essa equivalência de bases.

### CI

[Execução 50057385199](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50057385199) — sucesso; verificador e quatro testes aprovados.

## Conclusão

AH.7.391 estende o mecanismo de Whitehead para o caso de relator único e posto variável. O ciclo triangular de três anéis recebeu certificado explícito. O grafo de quatro pares de calças foi classificado como livre de posto 5, mas a transformação concreta entre bases permanece aberta. O algoritmo ainda não suporta apresentações com múltiplos relatores nem constitui um decisor geral para grafos de espaços.
