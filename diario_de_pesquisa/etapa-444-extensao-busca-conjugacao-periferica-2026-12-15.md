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

## Resultados
A execução e os resultados numéricos serão registrados após a CI. Não se antecipam conclusões negativas.

## Limites
A busca finita não decide conjugação geral. O redutor é apenas um conjunto de transformações válidas, sem completude demonstrada. Nenhum resultado desta etapa, isoladamente, constrói isotopia ambiente ou homeomorfismo entre a triangulação e um diagrama.

**Status:** aguardando CI.
