# Etapa 583-CZ.3-AH.7.354 — interface genérica de colagem por fronteira

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`.

## Objetivo
Construir uma interface reutilizável para colar um patch local a arcos exteriores fixos, em vez de codificar separadamente o diagrama global antes e depois de R2.

## Modelo
O disco tem quatro terminais rotulados A0,A1,B0,B1, na ordem cíclica declarada. O patch contém dois caminhos internos, um para cada fio. O exterior é dado por dois arcos, A1–A0 e B1–B0. A colagem concatena cada caminho interno ao arco exterior correspondente e produz dois caminhos fechados.

O patch pode ser livre de cruzamentos ou conter X,Y. Cada cruzamento declara os dois fios incidentes e qual passa por cima.

## Certificados
A validação verifica:
- ordem e rótulos da fronteira;
- extremidades de cada caminho;
- incidência exatamente dupla de cada cruzamento;
- presença de uma única escolha sobre/baixo por cruzamento;
- emparelhamento externo bijetivo;
- preservação de dois componentes fechados após a colagem.

Nos fixtures, o patch sem cruzamentos produz dois círculos e o patch R2 produz os mesmos dois componentes com dois cruzamentos.

## Limites
A interface é genérica para este tipo de caminho com dois fios, mas não é cirurgia de rotação de mapas combinatórios: não calcula a rotação cíclica dos vértices globais, não reconstrói faces e não reconhece vizinhanças R2 arbitrárias. A colagem apenas certifica os dados de fronteira e caminhos declarados.

## Arquivos
- `scripts/verify_stage583cz3ah7_354_boundary_gluing.py`
- `scripts/tests/test_stage583cz3ah7_354_boundary_gluing.py`
- `.github/workflows/verify-stage583cz3ah7-354.yml`

**Correção de auditoria:** a primeira execução usou uma revisão anterior à correção da concatenação lista/tupla. O verificador foi corrigido em commit `740e079d221145e91a5e22bd366d813360fff4fc`; esta atualização do diário dispara nova validação sobre a versão corrigida.\n\n**Estado:** CI da revisão corrigida pendente.
