# Etapa 583-CZ.3-AH.7.484 — reconstrução dos momentos por fronteiras brutas

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

Os momentos pares das variações podem ser reconstruídos diretamente a partir dos momentos mistos das duas contagens brutas de fronteira que aparecem na identidade AH.476?

## Definições

Para cada troca válida com partição orientada ((U,W,B)), defina
[
X=|E(W,B)|,qquad Y=|E(U,W)|,qquad Delta=X-Y.
]
Logo, para qualquer inteiro (ngeq 0), a expansão binomial fornece
[
Delta^n=(X-Y)^n
=sum_{q=0}^{n}(-1)^qinom nq X^{n-q}Y^q.
]
Somando sobre as trocas de uma classe de incidência (s):
[
M_n(s)=sum_{q=0}^{n}(-1)^qinom nq
sum_{xin s}X(x)^{n-q}Y(x)^q.
]
Esta é uma identidade combinatória exata, sem hipótese probabilística.

## Auditoria proposta

O verificador percorre as trocas conectadas válidas, calcula (X,Y) independentemente das potências de (Delta), acumula os momentos mistos por classe e reconstrói (M_2,M_4,M_6,M_8). Em paralelo, acumula diretamente as potências de (Delta), exigindo igualdade em cada classe e no total. A contagem deve permanecer 828.696 trocas e oito classes.

## Valores globais de referência

[
M_2=6.371.488,quad M_4=112.033.888,
]
[
M_6=2.855.399.008,quad M_8=92.571.596.128.
]

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_484_boundary_moment_reconstruction.py`
- Testes: `scripts/tests/test_stage583cz3ah7_484_boundary_moment_reconstruction.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-484.yml`

## Estado

Pendente de execução, artefato e CI verde. A fórmula binomial é demonstrada algebricamente; a reconstrução da instância e os números por classe ainda não estão homologados.


## Homologação

**Homologada** na CI `50118928876`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50118928876). O cálculo, resumo, artefato e testes unitários terminaram com sucesso; o artefato foi baixado e inspecionado.

A auditoria percorreu 828.696 trocas válidas e oito classes. Em cada classe, a expansão binomial dos momentos mistos das fronteiras brutas reproduziu exatamente os momentos pares calculados diretamente. No total, foram recuperados (M_2=6.371.488), (M_4=112.033.888), (M_6=2.855.399.008) e (M_8=92.571.596.128).

A igualdade é combinatória e finita, relativa à instância auxiliar de árvores geradoras. Não constitui invariante topológico nem distribuição probabilística.
