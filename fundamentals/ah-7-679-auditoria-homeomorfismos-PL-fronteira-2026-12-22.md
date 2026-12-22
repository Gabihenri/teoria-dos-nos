# AH.7.679 — auditoria de homeomorfismos PL relativos à fronteira

**Data:** 22/12/2026  
**Branch:** main

## Objetivo

Converter a hipótese central da AH.678 — existência de um homeomorfismo da bola que fixa a fronteira — em um contrato verificável para mapas simpliciais lineares por partes.

## Certificado

Criados:
- `scripts/verify_pl_ball_map.py`
- `scripts/tests/test_pl_ball_map.py`

O certificado recebe dois complexos tetraédricos, coordenadas racionais, uma aplicação de vértices e a lista de vértices declarados na fronteira. O auditor verifica:
1. igualdade da cardinalidade dos conjuntos de vértices e bijetividade da aplicação;
2. validade e ausência de duplicação dos tetraedros;
3. envio de cada tetraedro fonte a um tetraedro alvo e sobrejetividade nos tetraedros;
4. não degenerescência geométrica dos tetraedros;
5. preservação da orientação em cada tetraedro;
6. fixação individual dos vértices de fronteira.

Uma bijeção simplicial que preserva orientação e fixa a subcomplexo de fronteira ponto a ponto define, por extensão afim em cada tetraedro, um homeomorfismo PL relativo à fronteira — **desde que** os complexos fornecidos sejam de fato triangulações da mesma 3-bola e que a lista de vértices de fronteira represente toda a fronteira.

## Relação com AH.678

Sob essa hipótese topológica de entrada, AH.679 fornece a verificação combinatória/geométrica do mapa (h). O princípio de Alexander então produz uma isotopia ambiente com suporte na bola.

## Limites

O auditor não decide se um complexo arbitrário é uma 3-bola, não verifica sozinho a condição de manifold em faces/arestas, nem prova que a lista declarada é a fronteira completa. Essas propriedades devem vir de uma triangulação de bola certificada separadamente. A etapa não constrói ainda o mapa PL específico de um patch R1/R2/R3; não reivindica isotopia para esses movimentos. G2 permanece sem homologação.

## Testes

Cinco testes cobrem identidade válida, movimento de vértice de fronteira, reversão de orientação, tetraedro alvo ausente e mapa de vértices não bijetivo.

## CI

CI **Verify oriented tangle transcription #90**, execução `51064110019`, job `157667651998`: `Ran 128 tests in 0.053s`, `OK`, conclusão `success`.
