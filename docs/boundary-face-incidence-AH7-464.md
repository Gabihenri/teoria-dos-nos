# AH.7.464 — incidência de faces na fronteira de patches

## Modelo de entrada
Um patch finito é codificado por:
- `ports`: portos distintos em ordem cíclica orientada;
- `strands`: emparelhamento dos portos em pares;
- `faces`: rótulos distintos de faces;
- `boundary_face_by_interval`: para cada porto (p_i), o rótulo da face incidente ao intervalo orientado da fronteira de (p_i) até (p_{i+1});
- `external_face`: rótulo da face externa distinguida.

Faces internas que não tocam a fronteira aparecem em `faces`, mas não na sequência de incidências. Isso permite preservar também sua multiplicidade, sem fingir que conhecemos sua adjacência interna.

## Invariante comparado
Os nomes das faces são arbitrários. Para cada face, construímos sua assinatura: conjunto dos portos que iniciam intervalos de fronteira incidentes a ela. Comparamos o multiconjunto dessas assinaturas antes/depois. A assinatura da face externa é comparada separadamente.

A comparação usa rótulos de portos, não índices posicionais, de modo que uma rotação cíclica da lista de portos não altera o resultado. A etapa também exige a ordem cíclica orientada e o emparelhamento terminal já certificados na AH.7.463.

## O que o certificado estabelece
Para os registros fornecidos, certifica igualdade da ordem cíclica marcada, do emparelhamento terminal, da partição dos intervalos de fronteira por faces, da quantidade de faces e da incidência da face externa.

## Limites
Não codifica adjacência entre faces exclusivamente internas, incidências de arestas internas, estrutura completa de um mapa celular, nem geometria do patch. Portanto, igualdade dessas assinaturas não implica equivalência combinatória completa, homeomorfismo relativo ou isotopia no disco. A transcrição de uma figura fonte continua independente e não é abordada aqui.

Todas as fixtures são sintéticas e não derivadas da figura G2.
