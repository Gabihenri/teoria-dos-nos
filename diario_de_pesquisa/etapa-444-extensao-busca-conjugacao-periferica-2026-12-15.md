# Etapa 444 — extensão da busca de conjugação periférica — 15/12/2026

## Ponto de partida
HEAD inicial verificado: `340014f7c8b5ff6854f03ed5fe467e2ddf67a241`.

Foram relidos os certificados das Etapas 329, 330, 439 e 443. A etapa prolonga a busca da Etapa 440, sem tratar o redutor de Dehn como completo.

## Método
- Reconstituir os três relatores de comprimento 10 da apresentação de Wirtinger.
- Gerar as substituições exatas por arcos complementares de comprimento menor, usando apenas subpalavras de comprimento pelo menos 6.
- Para cada meridiano baseado, testar conjugação ao meridiano nomeado.
- Para cada longitude baseada, testar conjugação à longitude preferencial e à sua inversa.
- Enumerar todos os conjugadores livremente reduzidos de comprimento até 6.
- Testar separadamente o comutador das palavras baseadas meridiano/longitude de cada toro por redução de Dehn.

Uma redução a palavra vazia é um certificado positivo de igualdade no grupo apresentado. A não redução é inconclusiva: não foi provado que a apresentação seja Dehn.

## Resultados verificados
- CI aprovada: run [49533743367](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49533743367), job `verify-stage444`.
- Foram enumerados 23.437 conjugadores reduzidos por teste malsucedido (comprimento até 6).
- Fronteira 1 ↔ componente 2: nenhum conjugador certificado para o meridiano ou para a longitude preferencial e sua inversa; comutador baseado de comprimento 18, sem redução Dehn.
- Fronteira 2 ↔ componente 1: o meridiano baseado é exatamente `m1`, com conjugador vazio — confirmação de resultado já conhecido nas Etapas 439–440, não uma descoberta nova. As duas comparações longitudinais não produziram certificado; comutador baseado de comprimento 30, sem redução Dehn.
- Fronteira 3 ↔ componente 3: nenhum conjugador certificado para o meridiano ou para as duas orientações da longitude; comutador baseado de comprimento 22, sem redução Dehn.
- Os oito testes de conjugação que não deram certificado percorreram integralmente o orçamento de 23.437 candidatos cada.
- Nenhum dos três comutadores baseados foi reduzido pelo redutor de Dehn (traço vazio e palavra residual não vazia).

**Classificação:** `bounded_search_inconclusive_no_new_peripheral_certificates`. A etapa não encontrou novos certificados periféricos. A identidade vazia da fronteira 2 apenas reconfirma o caso já estabelecido.

## Limites
A busca finita não decide conjugação geral. O redutor é apenas um conjunto de transformações válidas, sem completude demonstrada. Nenhum resultado desta etapa, isoladamente, constrói isotopia ambiente ou homeomorfismo entre a triangulação e um diagrama.

**Status:** verificado computacionalmente dentro dos limites acima; não há prova negativa de não conjugação nem de falha de comutação.
