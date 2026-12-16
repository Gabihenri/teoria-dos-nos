# Etapa 583-CZ.3-AH.7.18 — contribuição KL por classe exata de isomorfismo

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.17 confirmou que cada classe exata tem uma única matriz C8 30×2 comum a todos os seus componentes. Logo, os termos KL célula-a-célula são iguais por componente dentro da classe. A análise correta deve separar o escore de um componente do total agregado da classe, que é multiplicidade vezes escore individual.

## Unidade e fontes

- Unidade: classe exata de isomorfismo dos grafos bipartidos rotulados em F5, conforme a bijeção AH.7.16.
- Dados: AH.7.1, 583-AB, AH.7.16 e AH.7.17.
- Referência de reconciliação: AH.7.8, que decompõe (I(W;Cmid H=h)) por classe D8.
- Grupos: global, MI local positiva e complemento de MI local nula. Classes sem C8 positivo não entram no cálculo KL.
- Sinais positivos e negativos célula-a-célula devem ser mantidos, sem truncamento.

## Definições

Para classe exata (j), multiplicidade (m_j), matriz C8 por componente (n_{jwh}), holonomia (h) e classe D8 (w):

[
N_h=sum_j m_jsum_w n_{jwh},quad
R_{wh}=sum_j m_j n_{jwh},quad
C_{jh}=sum_w n_{jwh}.
]

Termo por componente:

[
kappa_{jwh}=rac{n_{jwh}}{N_h}
log_2!left(rac{n_{jwh}N_h}{R_{wh}C_{jh}}ight),
]

com termo zero quando (n_{jwh}=0).

- Contribuição KL por componente: (kappa_{jh}=sum_wkappa_{jwh}ge0).
- Contribuição total da classe: (K_{jh}=m_jkappa_{jh}).
- Peso da holonomia: (p(h)=N_h/sum_{h'}N_{h'}).
- Contribuição total ponderada da classe: (K_j=sum_h p(h)K_{jh}).
- Contribuição por componente ponderada: (K_j/m_j).

Os termos (kappa_{jwh}) podem ser negativos; a soma em (w) para cada classe é uma KL não negativa. Reportar separadamente massas célula-a-célula positivas, negativas e líquidas.

## Resultados a produzir

1. Por grupo e holonomia, calcular (K_{jh}), (kappa_{jh}), e participação de cada classe em (I(W;Cmid H=h)).
2. Calcular (K_j) e (K_j/m_j), com rankings separados por contribuição total da classe e contribuição por componente.
3. Para cada classe D8 e holonomia, agregar (m_jkappa_{jwh}) por classe exata e reconciliar com (K_w(h)) de AH.7.8.
4. Reportar as classes com maior contribuição total e maior contribuição por componente; não confundir as duas ordens.
5. Manter grupos aninhados como análise de estratificação, não replicação independente.

## Controles

- AH.7.1: run 49803451685, artifact 17008002286, JSON SHA-256 `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- 583-AB: run 49766437176, artifact 16981704053, JSON SHA-256 `52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1`.
- AH.7.16: run 49910985832, artifact 17051836325, JSON SHA-256 `b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206`.
- AH.7.17: run 49911648969, artifact 17050673060, JSON SHA-256 `68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c`.
- AH.7.8: run 49905354852, artifact 17049086470, JSON SHA-256 `ca7eeb385eedfdb04e4104ced3f0a8a5678086348b8f8a80cada5ba12fee050b`.
- Reconciliar MI por holonomia, MI ponderada global e todas as 30 contribuições D8 por holonomia, com tolerância (10^{-12}) bits.
- Testes sintéticos para multiplicidade, igualdade entre per-component e class-total, termos célula-a-célula negativos com soma KL não negativa e ausência de divisão por zero.

## Limites

A decomposição é uma identidade algébrica da distribuição empírica finita. Não produz p-valores, inferência IID, causalidade, equivalência de matrizes sob mudanças gerais de base, conjugação não linear ou invariância topológica do enlace.


## Implementação e homologação

**CI final:** [49912713256 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49912713256).  
**Artefato:** `17052996168`, `borromean-stage583cz3ah7-18-exact-class-kl-contributions`.  
**SHA-256 ZIP:** `c200bff4d04346e95571b683d1a206c1283c090d19b82992294a8eb613cacfea`.  
**SHA-256 JSON:** `840512bc5e79fc890e32fad98824cf0b88bf113e194addfd83cc25006edbd4f0`, conferido com o manifesto interno.

Quatro testes sintéticos passaram. A CI verificou os cinco artefatos de entrada, a invariância da matriz por classe e reconciliou os resultados por classe com AH.7.8. Duas execuções iniciais falharam por validação de status e chave de crosswalk do artefato AH.7.17; os contratos foram corrigidos e a execução final passou.

## Reconciliação global

| Grupo | Componentes | Classes exatas | (I(W;C\mid H)) |
|---|---:|---:|---:|
| Global | 20.909 | 22 | 0,24338958763745638 bits |
| MI local positiva | 284 | 12 | 0,23858353043903358 bits |
| Complemento MI local nula | 20.625 | 10 | 0,006208019795495438 bits |

No grupo global, as massas brutas por holonomia são 393.224.484.964 para H={1,4} e 236.518.870.308 para H={2,3}; as informações condicionais são 0,24204277081952463 e 0,24562873814955888 bits. A média ponderada pelas massas recupera (I(W;C\mid H)).

A reconciliação foi feita para cada uma das 30 classes D8 e cada holonomia, além dos totais por estrato. A maior discrepância numérica observada em protótipo independente ficou em aproximadamente (2,83\times10^{-15}) bits, abaixo da tolerância de (10^{-12}).

## Ranking correto — contribuição total da classe

**Grupo global**, contribuição ponderada pelos pesos brutos das holonomias:

| Classe exata | Multiplicidade | Contribuição total (bits) | Participação em (I(W;C\mid H)) |
|---|---:|---:|---:|
| CU-cohort-19 (1.618 × 1.230; 4.500 arestas) | 35 | 0,0833587274 | 34,249% |
| Singleton raiz 82674 (59.950 × 49.281) | 1 | 0,0530050291 | 21,778% |
| CU-cohort-22 (2.571 × 1.720; 8.588 arestas) | 35 | 0,0181453741 | 7,455% |
| CU-cohort-20 (1.886 × 1.325; 6.576 arestas) | 35 | 0,0179954617 | 7,394% |
| CU-cohort-17 (1.201 × 930; 4.564 arestas) | 35 | 0,0178489168 | 7,333% |
| CU-cohort-18 (1.619 × 1.124; 4.262 arestas) | 35 | 0,0158490158 | 6,512% |

A coorte repetida CU-cohort-19 é a maior contribuição total, embora seu escore por componente seja 0,0023816779 bits. A classe singleton da raiz 82674 contribui 0,0530050291 bits por componente e ocupa o segundo lugar no total porque sua multiplicidade é um.

## Ranking por componente — ordem diferente

As maiores contribuições ponderadas por componente no grupo global são:
1. Singleton raiz 82674: 0,0530050291 bits por componente.
2. Singleton raiz 545423: 0,0042125048.
3. Singleton raiz 332438: 0,0027352351.
4. CU-cohort-19, multiplicidade 35: 0,0023816779.
5. Singleton raiz 175358: 0,0018513177.

Portanto, a ordem por componente não é a ordem por contribuição total da classe. O fator multiplicidade é substantivo: 35 componentes com escore individual menor podem formar a maior contribuição agregada.

## Estratificação

### MI local positiva

12 classes e 284 componentes. A maior contribuição total é CU-cohort-19: 0,0840334810 bits (35,222% do total do estrato); a singleton raiz 82674 contribui 0,0536938570 bits (22,505%). A mesma distinção entre escore individual e total de classe permanece.

### Complemento de MI local nula

10 classes e 20.625 componentes. H={1,4} tem (I(W;C\mid H=h)=0,010968354182300053) bits; H={2,3} tem exatamente zero. A maior contribuição total ponderada é a coorte CU-cohort-10 (31 × 20; 62 arestas), multiplicidade 2.485, com 0,0014542217 bits (23,425% do total do estrato). Seu escore por componente é apenas (5,8520\times10^{-7}) bits. A classe de multiplicidade 45 (194 × 281; 644 arestas) tem o maior escore por componente do estrato, (1,7340\times10^{-5}), mas contribuição total menor, 0,0007802909 bits.

Os estratos são subconjuntos do grupo global e têm normalizações próprias; suas informações condicionais não devem ser somadas para reconstruir a global.

## Conclusão AH.7.18

A correção da unidade de análise altera a interpretação: o ranking por raiz top-10 foi afetado por empates intraclasse; o ranking por classe exata, calculado diretamente das matrizes C8 comuns e ponderado pela multiplicidade, é a decomposição apropriada.

O resultado central é a coexistência de duas ordenações:
- **escore por componente:** singleton raiz 82674 lidera;
- **contribuição total da classe:** CU-cohort-19, com 35 componentes isomorfos, lidera.

A contribuição total por classe é uma decomposição exata de (I(W;C\mid H)) na distribuição empírica finita. Não constitui inferência IID, teste de significância, causalidade ou invariante topológico.
