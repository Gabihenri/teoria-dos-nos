# AH.7.546-C15 — órbitas dos estabilizadores sob mudanças de levantamento

**Data:** 31/12/2026

## Objetivo

Combinar o transporte de AH.545 com os subgrupos residuais de AH.544 e determinar as órbitas dos estabilizadores sob as 16 mudanças centrais de levantamento r em F2^4.

## Ação

Para t'_i=z^{r_i}t_i, a identificação interna é
[
F_r(v,k)=(v,k+\langle r,v\rangle).
]
Ela preserva a componente vetorial e, para cada v, permuta as duas coordenadas centrais k=0,1.

AH.544 mostrou que, para cada resíduo vetorial aceito (m,n), as duas escolhas k em F2 pertencem ao estabilizador: a condição x phi(x)=1 não depende de k, pois z é central, phi(z)=z e z²=1. Portanto, cada fibra central completa está presente.

Consequentemente, para todo r em F2^4,
[
F_r^{-1}(S)=S.
]
Assim, os 16 levantamentos não dividem um estabilizador em órbitas distintas: cada subconjunto estabilizador é fixado como conjunto. A descrição de representantes individuais ainda muda pela permutação da coordenada k.

## Verificador

O arquivo verificadores/ah7546_c15_stabilizer_lift_orbits.py percorre:
- todos os parâmetros binários que satisfazem a auditoria de relações AH.531;
- os quatro resíduos vetoriais da rede de AH.542;
- os 16 vetores r de mudança de levantamento;
- ambas as coordenadas centrais sobre cada resíduo aceito.

Para cada caso, verifica a igualdade entre o estabilizador original e sua imagem transportada. O resultado numérico e a execução CI devem ser consultados antes de registrar homologação computacional.

## Conclusão e limites

- **Demonstrado estruturalmente:** a ação F_r permuta k=0 e k=1 em cada fibra vetorial; como as fibras do estabilizador são completas, o conjunto é invariável.
- **Verificação computacional:** exaustão das 16 mudanças e de todos os parâmetros admissíveis do ansatz, condicionada ao CI.
- **Não concluído:** classificação de extensões fora do ansatz; identificação com classes de H²; classe de Whitehead em C15.

A invariância aqui é do subconjunto estabilizador transportado, não de cada representante individual. A afirmação não implica que todas as apresentações ou extensões sejam equivalentes.

## Próximo passo

AH.547 deve auditar as contagens e os padrões concretos de subgrupos produzidos por AH.544 e AH.546, e verificar se a enumeração do ansatz cobre todos os padrões abstratamente possíveis de subgrupos de F2².
