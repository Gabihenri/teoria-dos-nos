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

## Resultados e homologação

**Homologada** na CI `50111982957`: 8.712 árvores geradoras, 1.860.912 testemunhas e 4.896 triplas ordenadas distintas. As 18 arestas aparecem em cada papel (retida, retirada e inserida), e a identidade AH.472 foi revalidada em todas as testemunhas. Artefato `ah473-stratified-exchange-sensitivity` publicado; testes unitários aprovados.

A estratificação por aresta produz quatro assinaturas agregadas distintas em cada papel. Como aresta retida, por exemplo, `(0,1),(0,2),(1,3),(2,3)` compartilham a assinatura: 104.700 testemunhas; 48.158 variações negativas, 11.882 nulas e 44.660 positivas. Essa coincidência de perfil não prova simetria do grafo nem constitui critério determinístico.

As assinaturas agregadas diferem conforme o papel da aresta. Portanto, a identidade da aresta isolada não determina a variação individual; a análise por tripla ordenada é necessária.


## Nota de revisão metodológica — 17/12/2026

A estratificação herdou a enumeração AH.472, que incluía configurações (T-f+g) desconectadas. Os histogramas e agregações acima descrevem o conjunto de comparações de cortes enumerado, mas não devem ser interpretados como censo exclusivo de trocas de base válidas. A classificação correta por conectividade está sendo refeita na AH.477; a futura estratificação válida deverá usar somente o subconjunto conectado.

## Resultado da auditoria de conectividade AH.477

A CI AH.477 (`50114566300`) confirmou que a enumeração de 1.860.912 configurações contém 828.696 trocas conectadas e 1.032.216 candidatas desconectadas. Assim, os perfis agregados registrados nesta etapa são descritivos do conjunto misto. A distribuição estratificada exclusiva das trocas válidas deverá ser recalculada, sem reutilizar as frequências antigas como se fossem censo de bases.