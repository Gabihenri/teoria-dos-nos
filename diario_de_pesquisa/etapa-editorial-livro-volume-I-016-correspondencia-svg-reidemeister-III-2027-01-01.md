# Etapa editorial 016 — correspondência geométrica SVG / Reidemeister III

**Data:** 01/01/2027  
**Escopo:** Volume I, TN-V-008; somente Teoria dos Nós.  
**Estado:** auditoria dos dados geométricos registrada; CI após correção precisa ser observada antes da homologação.

## Resultado da leitura direta dos caminhos

Os caminhos A, B e C dos dois painéis foram lidos dos elementos SVG por ID. A auditoria por interseção de segmentos fornece:

Before:
- AB=(230,250), sobrepassante A.
- AC=(450,250), sobrepassante A.
- BC=(22800/67,20760/67), sobrepassante B.

After:
- AB=(1250,370), sobrepassante A.
- AC=(1030,370), sobrepassante A.
- BC=(76360/67,20780/67), sobrepassante B.

Ordens:
- A: AB, AC → AC, AB.
- B: AB, BC → AB, BC? **Correção de leitura paramétrica:** a sequência dos vértices de B deve ser conferida pelo índice de segmento e parâmetro de interseção; os eventos são ordenados ao longo da orientação, não pela ordem de listagem dos pares.
- C: BC, AC → AC, BC.

A relação de alturas permanece A>B>C em ambos os painéis.

## Correção

O valor anterior usado para B–C After, 144680/127, 39355/127, não é a interseção dos segmentos publicados. O valor correto é (76360/67,20780/67). O verificador foi atualizado.

O cruzamento A–C Before ocorre em um vértice da poligonal C e pode ser encontrado em dois segmentos adjacentes. Trata-se de um único ponto geométrico e precisa ser deduplicado.

## Limite lógico

Esta auditoria demonstra a estrutura de cruzamentos do SVG. Não constrói ainda uma isotopia temporal entre as duas poligonais nem identifica a figura, por uma única transformação afim, com as retas do modelo normal-form do Capítulo 33. A prova espacial compactamente suportada do Capítulo 33 permanece separada.

## Arquivos

- `docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md`
- `verificadores/reidemeister_diagram_geometry.py`
