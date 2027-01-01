# AH.7.584-C15 — auditoria de extremos e cortes de fronteira

**Data:** 01/01/2027

## Questão

Os extremos dos segmentos enumerados em AH.582 incluem dois tipos distintos: vértices reais do arranjo e pontos introduzidos apenas porque a reta atravessa a fronteira do cubo fundamental. Estes últimos não devem ser promovidos automaticamente a 0-células do toro; após a colagem, são pontos interiores de estratos que atravessam a fronteira.

## Auditoria implementada

O verificador reutiliza os enumeradores exatos de AH.581 e AH.583. Para cada segmento do cubo, classifica seus extremos como:
1. vértice do arranjo, pertencente ao conjunto exato de AH.581;
2. corte de fronteira, com ao menos uma coordenada igual a 0 ou 1.

Exige que todo extremo pertença a uma dessas classes e verifica que a aplicação afim preserva o conjunto de vértices genuínos. A execução reporta separadamente os extremos de fronteira que não são vértices.

## Limite

A auditoria não calcula ainda a relação completa de incidência vértice-aresta no toro, nem identifica todos os pontos de colagem como pontos interiores de arestas. Também não prova completude do poset de faces. Ela impede, porém, que cortes artificiais do cubo sejam confundidos com vértices geométricos do arranjo.

## Próxima etapa

AH.585: construir a colagem explícita das faces opostas para os segmentos, subdividindo estratos que atravessam a fronteira quando necessário e definindo os vértices toroidais apenas a partir das interseções genuínas do arranjo.
