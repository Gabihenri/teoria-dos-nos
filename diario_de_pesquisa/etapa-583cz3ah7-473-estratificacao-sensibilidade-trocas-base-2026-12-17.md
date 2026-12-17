# Etapa 583-CZ.3-AH.7.473 — estratificação da sensibilidade por troca de base

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

Como a variação da inclinação do funcional secundário se distribui quando estratificamos as trocas válidas pela aresta retida, pela aresta retirada e pela aresta inserida?

## Método

Partindo da enumeração exaustiva AH.472, o verificador percorre novamente todas as testemunhas ordenadas de troca válida. Para cada troca (T'=T-f+g), com (e) retida, calcula
[
\Delta m=m_T(e)-m_{T'}(e),
]
e estratifica a contagem, os sinais, os extremos e o histograma por:
- aresta retida (e);
- aresta retirada (f);
- aresta inserida (g);
- tripla ordenada ((e,f,g)).

A identidade exata AH.472 é reavaliada em cada testemunha, como controle independente da agregação.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_473_stratified_exchange_sensitivity.py`
- Testes: `scripts/tests/test_stage583cz3ah7_473_stratified_exchange_sensitivity.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-473.yml`

## Questões de interpretação

A estratificação é um censo finito de testemunhas combinatórias, não uma distribuição probabilística. As classes podem ter exposições distintas, e testemunhas diferentes podem compartilhar árvores, cortes ou arestas. Não inferir causalidade, universalidade ou propriedades topológicas de nós/enlaces.

## Homologação

Pendente de cálculo, artefato, testes e CI verde.
