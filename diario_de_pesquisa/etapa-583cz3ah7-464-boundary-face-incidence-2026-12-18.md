# Etapa 583-CZ.3-AH.7.464 — incidência de faces na fronteira — 18/12/2026

**Branch:** `research/ah7-464-boundary-face-incidence`  
**Base:** AH.7.463, branch `research/ah7-463-boundary-order-certificate`.

## Modelo
Cada patch finito contém portos em ordem cíclica orientada, emparelhamento terminal, lista de faces, incidência de face em cada intervalo orientado da fronteira e uma face externa distinguida. A face associada ao intervalo iniciado em p_i é registrada para o trecho de p_i até p_(i+1).

## Invariante
Os nomes das faces são arbitrários. Para cada face, computamos a assinatura formada pelos rótulos dos portos que iniciam intervalos incidentes a ela. Comparamos o multiconjunto dessas assinaturas, preservando a quantidade de faces, e comparamos separadamente a assinatura da face externa. A indexação por rótulos de portos torna o teste compatível com rotações cíclicas da lista.

## Verificação
Fixtures sintéticas verificam: renomeação das faces, rotação cíclica, alteração da partição dos intervalos, troca da face externa e inserção de face interna adicional. Testes adversariais validam rótulos, cardinalidade e cobertura dos intervalos.

## Resultado e limites
**Demonstrado para os registros sintéticos:** o algoritmo compara a incidência de faces na fronteira sem depender dos nomes arbitrários das faces e detecta alteração da face externa ou do número de faces.

**Não demonstrado:** equivalência combinatória completa dos patches, pois não são modeladas as adjacências entre faces internas nem as incidências de arestas internas. O certificado não prova homeomorfismo relativo, isotopia no disco ou fidelidade de transcrição de figura fonte. Não há aplicação à G2 nesta etapa.

## Artefatos
- `docs/boundary-face-incidence-AH7-464.md`
- `data/boundary_face_incidence_fixtures_AH7_464.json`
- `scripts/verify_boundary_face_incidence_AH7_464.py`
- `scripts/tests/test_boundary_face_incidence_AH7_464.py`
- workflow CI dedicado.
