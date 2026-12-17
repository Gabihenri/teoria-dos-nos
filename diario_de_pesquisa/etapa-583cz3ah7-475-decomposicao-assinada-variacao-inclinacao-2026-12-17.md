# Etapa 583-CZ.3-AH.7.475 — decomposição assinada da variação de inclinação

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Resultado matemático

Considere uma árvore geradora (T), duas arestas distintas (e,f\in T), e os três componentes de (T-\{e,f\}). Para uma troca válida (T'=T-f+g), com (e) retida e (g) ligando (W) a (B), nomeamos os componentes (U,W,B), de modo que o corte antigo de (e) seja ((U\cup W)|B), e o novo corte seja (U|(W\cup B)).

Seja (C=E\setminus(T\cup\{g\})) o conjunto de acordes comuns. Definimos:
[
N_C(X,Y)=|\{h\in C: h\text{ tem uma ponta em }X\text{ e outra em }Y\}|.
]
Então:
[
\boxed{\Delta m=m_T(e)-m_{T'}(e)=N_C(W,B)-N_C(U,W).}
]

**Demonstração.** Para qualquer acorde comum, a contribuição para a diferença entre as cardinalidades dos cortes é:
- (+1), se liga (W) a (B);
- (-1), se liga (U) a (W);
- (0), se liga (U) a (B) (cruza ambos os cortes), ou se tem ambas as pontas no mesmo componente.

Somando sobre (C), obtém-se a identidade. As arestas trocadas (g) e (f) não pertencem a (C); a primeira é retirada do conjunto de acordes e a segunda passa a ser acorde no novo corte, cancelando os termos correspondentes na formulação completa.

## Critério de sinal

A identidade dá um critério necessário e suficiente, sem aproximações:
- (Delta m>0) se e somente se (N_C(W,B)>N_C(U,W));
- (Delta m=0) se e somente se as duas contagens são iguais;
- (Delta m<0) se e somente se (N_C(W,B)<N_C(U,W)).

Isso explica o sinal em cada testemunha, mas ainda não constitui um atalho estrutural: as duas contagens dependem do conjunto de acordes da árvore e da partição.

## Auditoria computacional

O verificador percorre as 8.712 árvores e reavalia todas as 1.860.912 trocas válidas, conferindo a identidade em cada testemunha. Também registra o censo dos pares ordenados de contagens ((N_C(W,B),N_C(U,W))), a distribuição dos sinais e o histograma total.

- Verificador: `scripts/verify_stage583cz3ah7_475_signed_cut_decomposition.py`
- Testes: `scripts/tests/test_stage583cz3ah7_475_signed_cut_decomposition.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-475.yml`

## Limites epistemológicos

A identidade é uma propriedade exata de trocas de base no grafo auxiliar e do funcional secundário considerado. Não é invariante de nó ou enlace, nem uma afirmação probabilística. A próxima questão é encontrar condições combinatórias que controlem as duas contagens sem enumerar todos os acordes.

## Homologação

Pendente de cálculo, artefato, testes e CI verde.


## Resultado computacional preliminar

O cálculo principal terminou e publicou o artefato `ah475-signed-cut-decomposition` na execução `50112964430`. Foram revalidadas as 1.860.912 testemunhas em 8.712 árvores, sem divergências. Surgiram **58 pares distintos** de contagens \((N_C(W,B),N_C(U,W))\), com máximos 8 em cada coordenada. A classificação do sinal resultou em 856.832 positivos, 741.600 negativos e 262.480 nulos; o histograma da diferença reproduz exatamente o censo AH.472. Testes unitários e conclusão da CI ainda pendentes.


## Homologação

**Homologada** na execução `50113357770`, concluída com sucesso. O cálculo confirmou a identidade nas 1.860.912 testemunhas, publicou o artefato `ah475-signed-cut-decomposition` e todos os testes unitários passaram.


## Nota de revisão metodológica — 17/12/2026

A identidade assinada foi confirmada em 1.860.912 comparações de cortes. Contudo, a auditoria AH.477 encontrou que parte das configurações não torna (T-f+g) uma árvore. Assim, a identidade permanece válida como comparação algébrica das duas partições utilizadas, mas sua interpretação como sensibilidade entre árvores deve ser restrita às configurações conectadas. A CI verde `50113357770` valida o código e a identidade tal como enumerada; não valida a classificação de todas as configurações como trocas de base.

## Resultado da auditoria de conectividade AH.477

A CI AH.477 (`50114566300`) confirmou 828.696 trocas válidas e 1.032.216 candidatas desconectadas. A identidade assinada da AH.475 continua uma identidade algébrica para as partições comparadas, mas a interpretação como sensibilidade entre árvores é válida somente no subconjunto conectado. O censo válido e a redução a contagens brutas de fronteira são objeto da AH.476.