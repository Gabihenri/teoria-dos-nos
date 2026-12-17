# Etapa 583-CZ.3-AH.7.483 — decomposição dos momentos pares por classes

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

Como os momentos pares globais da distribuição finita de variações se decompõem pelas oito classes de incidência, e o que a involução de reversão impõe aos pares de classes?

## Base homologada

AH.478 identificou oito classes; AH.479 estabeleceu a involução de reversão; AH.480 demonstrou cancelamento dos observáveis ímpares; AH.481 homologou a função geradora global; AH.482 homologou sua decomposição por classes.

## Método

Para cada classe, calcular exatamente
[
M_{2k}(a,b,c,u)=sum_{Delta}Delta^{2k}H_{a,b,c,u}(Delta),
quad k=1,2,3,4.
]
Somar as oito contribuições e comparar com os momentos globais homologados na AH.481. Para cada par reverso, comparar os momentos pares e calcular as frações exatas de contribuição de cada classe.

## Predição

A reversão troca (Delta) por (-Delta), logo classes reversas têm momentos pares iguais:
[
M_{2k}(a,b,c,u)=M_{2k}(b,a,c,u).
]
As contribuições de todas as classes devem somar os valores globais (M_2=6.371.488), (M_4=112.033.888), (M_6=2.855.399.008) e (M_8=92.571.596.128).

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_483_even_moment_decomposition.py`
- Testes: `scripts/tests/test_stage583cz3ah7_483_even_moment_decomposition.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-483.yml`

## Estado

Pendente de execução integral, artefato e CI verde. As identidades de reversão são consequências de AH.479; os valores e a decomposição exata serão auditados computacionalmente.
