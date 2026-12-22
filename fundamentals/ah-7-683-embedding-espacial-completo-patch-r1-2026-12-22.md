# AH.7.683 — auditoria do embedding espacial completo do patch R1

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

A AH.682 verificava apenas a separação vertical no crossing projetado. Esta etapa transforma todos os vértices do patch posterior em pontos 3D e audita todos os pares de segmentos não adjacentes da poligonal espacial.

## Levantamento racional

Mantemos a projeção planar da AH.663 e usamos alturas
[
(0,1,1,0,-1,2).
]
A poligonal espacial é obtida por
[
P_i=(x_i,y_i,z_i).
]
No crossing projetado (Q=(1,1)), a ramificação over tem altura (1), enquanto a under tem altura (-1/2). A desigualdade é estrita.

## Critério conservador

Reutilizamos `spatial_embedding_errors` da AH.675. Para cada par de segmentos não adjacentes, o produto misto não nulo das direções e do vetor entre pontos das retas certifica que as retas-suporte são reversas e, portanto, os segmentos são disjuntos. Pares coplanares ou paralelos permanecem inconclusivos e são rejeitados pelo auditor conservador.

Para o levantamento escolhido, os seis pares não adjacentes têm produtos mistos não nulos:
[
2, -5, 13/2, -12, -10, 7.
]
Logo, todos os pares são certificados disjuntos. Os segmentos adjacentes compartilham apenas o vértice comum; não há segmentos nulos nem retrocesso adjacente.

## Implementação

Criados:
- `scripts/verify_r1_spatial_embedding.py`
- `scripts/tests/test_r1_spatial_embedding.py`

A função `audit_r1_spatial_embedding`:
1. valida primeiro o certificado planar e a separação over/under da AH.682;
2. constrói a poligonal 3D com coordenadas racionais;
3. chama o auditor espacial conservador AH.675;
4. separa falhas do levantamento de falhas/inconclusões do embedding espacial.

O teste positivo certifica os seis pares não adjacentes; o teste degenerado confirma que alturas iguais não são aceitas.

## Conclusão e limites

Para a escolha racional de alturas acima, o patch posterior da AH.663 admite uma realização espacial poligonal que é um embedding. Isso é mais forte que a simples separação vertical de AH.682.

Ainda não temos:
- uma poligonal espacial inicial explicitamente certificada e uma comparação com a final;
- uma isotopia ambiente explícita entre as duas poligonais espaciais;
- uma prova de que a família de projeções/diagramas realiza o movimento R1 sob as condições completas do teorema.

Portanto, esta etapa certifica **o embedding espacial do patch posterior**, não a isotopia ambiente R1. G2 permanece sem homologação.

## CI

CI **Verify oriented tangle transcription #96**, execução `51065374959`, job `157671985717`: `Ran 135 tests in 0.034s`, `OK`, conclusão `success`.
