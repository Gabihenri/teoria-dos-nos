# Correção registrada — polinômio de orientação da interpolação PL (AH.854/AH.886)

**Data:** 02/01/2027  
**Estado:** correção matemática identificada; revalidação de todas as dependências pendente.  
**Arquivo-fonte afetado:** `verificadores/tn_v_008_semialgebraic_candidate.py`, função `polynomial_orientation`.

## 1. Contrato matemático da interpolação

Os estados `before` e `after` são posições geométricas. Para cada ponto, o filme usa
[
A(t)=A_0+t(A_1-A_0),quad
B(t)=B_0+t(B_1-B_0),quad
C(t)=C_0+t(C_1-C_0).
]
Defina
[
u_0=B_0-A_0,quad u_1=(B_1-A_1)-u_0,
]
[
v_0=C_0-A_0,quad v_1=(C_1-A_1)-v_0.
]
Então
[
det(B(t)-A(t),C(t)-A(t))
=det(u_0,v_0)
+t[det(u_1,v_0)+det(u_0,v_1)]
+t^2det(u_1,v_1).
]

## 2. Defeito localizado

A função anterior calculava (u_0=B_0-A_0), mas definia o segundo vetor como (u_1=B_1-A_1), e analogamente para (v_1). Em seguida, usava esses vetores finais como coeficientes de (t), em vez de subtrair os vetores iniciais. Assim, a expressão coincidia em (t=0), mas em geral não representava a orientação das posições interpoladas para (t>0), nem em (t=1).

A chamada nos verificadores passa efetivamente posições `before` e `after`, não velocidades. Portanto, a correção necessária é substituir os vetores finais pelos incrementos (u_1=(B_1-A_1)-(B_0-A_0)) e (v_1=(C_1-A_1)-(C_0-A_0)).

## 3. Evidência independente

O verificador `verificadores/tn_v_008_orientation_polynomial_consistency.py`, workflow AH.854 Global Algebraic Event Ledger run 12 (`53268553699`), executou com sucesso e comparou 1.576 orientações:
- polinômios exatamente iguais: 0/1.576;
- igualdade em (t=0): 1.576/1.576;
- igualdade em (t=1): 0/1.576.

Os dois registros de fronteira que o ledger anterior classificava como contato não finito foram avaliados diretamente nas coordenadas. Para ambos, os sinais geométricos diretos em (t=1) são ((+1,-1,-1,+1)), correspondendo a cruzamento próprio; os sinais obtidos dos polinômios antigos divergem. Isso confirma a necessidade de corrigir a função antes de confiar nos eventos e isoladores.

## 4. Escopo da correção e integridade

Esta nota é registrada **antes** da alteração da função-fonte. A correção proposta altera somente a fórmula que constrói os coeficientes do determinante, mantendo:
- os mesmos estados geométricos antes/depois;
- os mesmos pares de fios e pares de segmentos;
- os mesmos critérios de incidência finita;
- todas as asserções originais de aceitação, sem relaxamento ou remoção.

Após a alteração, devem ser reexecutados os verificadores semialgébricos e os censos AH.854/AH.886. Se alguma asserção falhar, ela não deve ser ajustada para forçar aprovação; a falha deve ser analisada e registrada como consequência da correção matemática.

## 5. Impacto provisório nas conclusões anteriores

Até a reexecução:
- as 108 raízes globais e 217 células reportadas por AH.886 não estão validadas para a interpolação efetiva;
- os 12 registros de contato e 16 mudanças do ledger AH.854 são contagens da fórmula anterior, não resultados certificados do filme geométrico;
- as quatro classes de pontos interiores obtidas com raízes da fórmula anterior ficam em revisão;
- AH.886 deve ser tratada como **homologação anterior sob auditoria de dependência**, restrita à execução com a fórmula antiga;
- AH.854 permanece **NÃO HOMOLOGADA**.

Não se altera nem se apaga o histórico das CIs anteriores. Seus resultados permanecem registrados com a ressalva de dependência agora identificada. A colagem original C15 e `Wh(C15)` continuam em aberto.
