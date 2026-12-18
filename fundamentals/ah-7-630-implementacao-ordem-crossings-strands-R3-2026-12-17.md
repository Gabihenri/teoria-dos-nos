# AH.7.630 — implementação da ordem de crossings nas strands orientadas

**Data:** 17/12/2026  
**Arquivos alterados:**
- `scripts/verify_r3_planar_embedding.py`
- `tests/test_verify_r3_planar_embedding.py`

## 1. Alteração implementada

Foi acrescentada a função `_crossing_order_along_strand`, que reconstrói a sequência dos crossings a partir do grafo de incidências, dos rótulos de strand e dos portos orientados. Ela não recebe a sequência como dado declarado.

Convenção operacional explicitada:
- porto com direção (+1): extremidade inicial da orientação da strand;
- porto com direção (-1): extremidade terminal.

A função percorre o caminho único entre os portos e registra, em cada crossing, o par de strands que se encontra ali (AB, AC ou BC).

## 2. Nova condição de validação

Para cada strand (X\in\{A,B,C\}), o validador agora exige que a ordem derivada no estado posterior seja a inversa da ordem no estado anterior:
\[
\operatorname{ord}_{\mathrm{antes}}(X)
=
\operatorname{rev}\!\left(\operatorname{ord}_{\mathrm{depois}}(X)\right).
\]

Essa condição é necessária para o R3 representativo especificado em AH.7.629: cada uma das três strands troca a ordem dos dois crossings incidentes, preservando a identidade dos crossings.

A verificação é derivada dos caminhos port-to-port; não se limita a comparar uma tabela inserida manualmente.

## 3. Testes acrescentados

A suíte recebeu testes que verificam as seis sequências da fixture geométrica:
- antes: A=(AB,AC), B=(AB,BC), C=(AC,BC);
- depois: A=(AC,AB), B=(BC,AB), C=(BC,AC).

Também permanece o teste de aprovação da fixture canônica completa.

## 4. Limites remanescentes

Esta etapa não resolve:
- cálculo dos sinais a partir das tangentes orientadas e da convenção determinantal;
- validação de que a ordem de alturas declarada corresponde à realização espacial da fonte;
- prova de isotopia geométrica relativa à fronteira;
- correspondência entre a fixture e os painéis G2;
- classificação de todas as variantes de orientação/rotação do R3, além do representante adotado.

A condição de reversão de ordem é um filtro necessário para o modelo representativo e não substitui a prova completa de equivalência local.

## 5. Verificação de execução

Os dois arquivos foram atualizados no GitHub:
- script: commit `7df4f2087358662cc49f9af9287cf27ebaa2a0bd`;
- testes: commit `566983dbde890088bf71787fdeb8d38b28692d0c`.

A consulta de execuções de Actions associadas ao commit dos testes não retornou workflow de evento `push`. Portanto, **não há execução de testes nem CI confirmada nesta etapa**. Os testes foram escritos, mas não executados.

## 6. Consequência para G2

A extensão melhora a capacidade do verificador de rejeitar transcrições cuja ordem dos crossings não corresponda ao R3 representativo. Ela não preenche os dados desconhecidos dos painéis G2 e não altera o estado de homologação.

**Veredito:** verificador ampliado com derivação automática da ordem dos crossings em cada strand e comparação antes/depois. Execução pendente. G2 permanece não homologada e não refutada.
