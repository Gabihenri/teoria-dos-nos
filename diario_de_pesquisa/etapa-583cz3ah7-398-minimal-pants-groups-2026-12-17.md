# Etapa 583-CZ.3-AH.7.398 — grupos mínimos dos pares de calças e inclusões de fronteira

**Data:** 17/12/2026  
**Branch:** `main`  
**Base:** AH.386, AH.397

## Objetivo

Reduzir as apresentações celulares locais dos quatro pares de calças a grupos livres de posto 2, obter mapas explícitos entre as bases mínimas determinadas pelas duas árvores locais e transportar as três inclusões de fronteira em cada superfície.

## Redução de Tietze

Para cada uma das quatro superfícies, e para cada uma das duas árvores geradoras locais:
- apresentação inicial: 29 geradores e 27 relatores;
- 27 eliminações unitárias de Tietze;
- apresentação final: dois geradores e nenhum relator, isto é, (F_2).

As substituições de Tietze foram compostas para obter a projeção explícita dos 29 geradores iniciais sobre a base livre mínima. Os 27 relatores de faces foram verificados como palavras triviais após essa projeção.

## Mapas mínimos de Nielsen

Em cada superfície, os dois geradores sobreviventes da árvore A foram transportados para a base mínima da árvore B, usando o mapa de mudança de árvore do 1-esqueleto AH.397 e, em seguida, a projeção de Tietze da árvore B. O mapa inverso foi construído da mesma forma.

Em todas as quatro superfícies:
- os mapas diretos e inversos estão definidos nos dois geradores;
- ambas as composições reduzem à identidade;
- portanto, os mapas são isomorfismos explícitos (F_2\cong F_2).

## Inclusões das fronteiras

As três circunferências de fronteira de cada par de calças foram reescritas em (F_2). Para comparar as palavras nas duas árvores, foi usado o mesmo caminho geométrico conector entre a raiz e o ponto inicial de cada ciclo. Isso é essencial: comparar ciclos baseados por conectores diferentes pode introduzir conjugação e produzir uma falsa discrepância.

Em todas as quatro superfícies, as três inclusões foram transportadas exatamente. Total: 12 inclusões verificadas.

Na base mínima registrada, as palavras das três fronteiras são:
- (c_0 = x^{-1});
- (c_1 = y^{-1});
- (c_2 = xy^{-1}).

A convenção de orientação e a escolha da base determinam essas palavras; não se trata de uma classificação independente dessas convenções.

## Histórico de depuração

A primeira execução comparou as palavras de fronteira sem uniformizar o caminho de base, falhando na primeira componente. A análise identificou a diferença de conectores, e o verificador foi corrigido para usar o conector geométrico comum já adotado em AH.397. A execução corrigida passou. A falha inicial foi preservada no histórico de CI e não é apresentada como resultado válido.

## Conclusão e alcance

Para as quatro superfícies trianguladas específicas da fixture AH.386, as apresentações celulares reduzem explicitamente a (F_2), as bases mínimas das duas árvores são relacionadas por isomorfismos explícitos e todas as inclusões de fronteira são compatíveis em (F_2).

A etapa não afirma que todas as árvores geradoras possíveis foram enumeradas, nem conclui ainda a composição global dos quatro grupos (F_2) com as cinco colagens. Essa composição global, incluindo a verificação das duas letras estáveis, fica para AH.399.

## Arquivos

- `scripts/verify_stage583cz3ah7_398_minimal_pants_groups.py`
- `scripts/tests/test_stage583cz3ah7_398_minimal_pants_groups.py`
- `.github/workflows/verify-stage583cz3ah7-398.yml`

## CI

[AH.398 — execução 50063072127](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50063072127): sucesso; verificador principal e quatro testes aprovados.

**AH.398 homologada** para as quatro superfícies da fixture AH.386 e as duas árvores locais determinísticas por superfície.
