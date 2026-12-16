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
