# Etapa 583-BN — restrição do quociente de Fox ao Sylow 5

**Data:** 16/12/2026  
**Base:** Etapa 583-BM, commit documental d49759740df78ff7fb562f8537a6a9715ec35545.  
**Estado:** implementação publicada; resultados quantitativos dependem da CI.

## 1. Pergunta

A Etapa BM demonstrou que o quociente Q=F5^1875/M, de dimensão 1.579, não é semissimples como módulo de F5[S5×S5]. Esta etapa restringe a ação ao subgrupo de Sylow 5:
\[
P=C_5\times C_5\leq S_5\times S_5,\qquad |P|=25.
\]

## 2. Construção

Escolhem-se ciclos de comprimento cinco, um em cada fator S5. A ação induzida no quociente é construída pela mesma forma normal nas coordenadas não pivô de M, preservando a base e o submódulo da Etapa BM.

Para os operadores \(N_A=A-I\) e \(N_B=B-I\), calculam-se:
- postos individuais;
- dimensão dos invariantes comuns \(\ker N_A\cap\ker N_B\);
- dimensão dos coinvariantes \(Q/(N_AQ+N_BQ)\).

A implementação verifica em todos os 1.579 vetores da base que A^5=B^5=I e AB=BA no quociente.

## 3. Critério de semissimplicidade

Sobre \(\mathbb F_5\), todo módulo simples de um 5-grupo finito é trivial. Assim, um módulo semissimples para P seria soma de módulos triviais e teria ação trivial. Se algum dos operadores A-I ou B-I tiver posto positivo, a restrição não é semissimples.

## 4. Resultados

Os postos, dimensões e hashes serão incorporados após a CI produzir o certificado JSON. Não se antecipam valores numéricos.

## 5. Limites

A não semissimplicidade da restrição a P aprofunda a estrutura modular já observada, mas não fornece, por si só, a série de composição nem identifica todas as extensões. O resultado não demonstra pertencimento ou não pertencimento ao fecho normal, nem substitui a análise topológica e periférica. Estudo em andamento; bibliografia preliminar; sem alegações de originalidade ou prioridade.
