# Etapa 583-CZ.3-AH.7.36 — proveniência da interação extrema de sexta ordem

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução empírica pendente; não homologada.

## Motivação

A AH.7.35 identificou o mesmo máximo nas duas holonomias: exclusão sêxtupla P04–P05–P11–P18–P20–P24, com testemunha na classe retida P13 e palavra D8 `11111111`. Os resíduos são +0,291428604899 bits em {1,4} e +0,297413221061 bits em {2,3}. O conjunto que maximiza cruzamentos é outro.

Antes de avançar para sétima ordem, é necessário explicar a proveniência numérica e combinatória desse extremo.

## Objetivos

1. Recalcular, independentemente, os 64 valores f(E)=log2 R para a testemunha P13/`11111111` e para cada subconjunto E do sextuplo dominante, nas duas holonomias.
2. Exibir os 64 termos assinados (-1)^(6-|E|) f(E), sua soma, soma positiva, soma negativa e cancelamento líquido; verificar a reconciliação com I6 da AH.7.35.
3. Organizar os termos por cardinalidade |E| (0 a 6), identificando quais ordens de exclusão dominam a soma assinada e onde ocorre cancelamento.
4. Fazer auditoria de estabilidade numérica: recomputação em precisão estendida ou racional quando os dados permitirem, comparação com ponto flutuante e tolerâncias explicitadas. Não tratar diferenças da escala 1e-15 como estrutura real.
5. Comparar a testemunha P13/`11111111` com as testemunhas dos próximos sextuplos de maior resíduo e verificar se o padrão de cancelamento é exclusivo ou recorrente.
6. Testar sensibilidade à remoção individual de cada um dos seis membros do conjunto dominante, sem confundir essas diferenças de ordem inferior com o próprio I6.
7. Relacionar as classes P04, P05, P11, P18, P20 e P24 às suas multiplicidades e invariantes estruturais já homologados, sem inferir causalidade topológica.

## Método e controles

A identidade a auditar é:
\[
I_6(Q;c,w)=\sum_{E\subseteq Q}(-1)^{6-|E|}f(E).
\]
O universo Q é fixo no caso principal; os 64 subconjuntos devem ser enumerados explicitamente. Os estados com denominador/marginal nula serão tratados segundo as regras do cálculo de referência, nunca convertidos silenciosamente em zero. A soma dos 64 termos deverá reconciliar com o valor da AH.7.35 dentro de tolerância declarada.

A análise comparativa dos extremos será feita separadamente por holonomia. Os conjuntos selecionados e critérios de desempate serão fixados antes do cálculo. O resultado não poderá ser generalizado para outras classes ou apresentações sem prova independente.

## Critério de conclusão

A etapa só poderá ser homologada após:
- testes sintéticos de diferenças finitas e cancelamento;
- reconciliação exata de subconjuntos e soma assinada;
- comparação independente com o artefato AH.7.35;
- auditoria explícita de precisão numérica;
- CI aprovada e artefato conferido por SHA-256.

## Limites interpretativos

A decomposição é uma auditoria da funcional definida sobre a matriz rotulada e suas exclusões. Não constitui decomposição topológica invariante, explicação causal, teste de significância ou prova de universalidade. A etapa não presume que o sextuplo dominante seja estruturalmente privilegiado fora deste universo finito.
