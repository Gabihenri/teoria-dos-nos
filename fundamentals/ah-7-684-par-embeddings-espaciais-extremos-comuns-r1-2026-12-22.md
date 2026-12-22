# AH.7.684 — comparação dos embeddings espaciais antes/depois do patch R1

**Data:** 22/12/2026  
**Branch:** main

## Configurações

A configuração inicial é o segmento espacial reto entre os attachments:
[
A_3=(-1/2,3/2,0),qquad B_3=(5/2,1,2).
]
A configuração final é a poligonal espacial da AH.683, com vértices
[
(-1/2,3/2,0), (0,2,1), (2,0,1),(0,0,0), (2,2,-1), (5/2,1,2).
]

As duas configurações têm exatamente os mesmos extremos espaciais marcados.

## Auditoria

Criados:
- `scripts/audit_spatial_r1_endpoint_pair.py`
- `scripts/tests/test_spatial_r1_endpoint_pair.py`

A função `audit_spatial_arc_pair` exige um arco antes e um depois, confere igualdade dos dois extremos e executa separadamente o verificador conservador AH.675 em cada poligonal.

Resultado do exemplo:
- arco inicial: embedding certificado;
- arco final: embedding certificado, com seis pares não adjacentes certificados disjuntos;
- extremos espaciais: iguais.

Testes negativos rejeitam extremos diferentes e uma configuração final com autointerseção/degeneração.

## Interpretação

Temos agora duas configurações espaciais poligonais próprias, individualmente certificadas como embeddings e com os mesmos extremos. Isso elimina uma lacuna importante na comparação de endpoints.

**Não se conclui que as duas configurações sejam isotópicas relativamente à fronteira.** Igualdade dos extremos e condição de embedding são condições necessárias, mas não constituem certificado de isotopia ambiente. O verificador não produz uma família (H_t), nem verifica suporte compacto ou fixação do exterior durante a deformação.

A próxima etapa deve construir um certificado de isotopia PL relativa à fronteira, com triangulações compatíveis e transporte do arco marcado. Não se deve inferir esse certificado apenas da classificação geral de arcos sem demonstrar as hipóteses topológicas e a realização PL concreta.

## Classificação

Dois embeddings espaciais racionais com endpoints comuns, verificados independentemente. Isotopia ambiente entre eles permanece aberta nesta trilha. G2 permanece sem homologação.

## CI

CI **Verify oriented tangle transcription #97**, execução `51065727503`, job `157673210650`: `Ran 138 tests in 0.045s`, `OK`, conclusão `success`.
