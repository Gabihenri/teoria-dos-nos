# Etapa 583-CZ.3-AH.7.441 — estabilidade por exclusão de um par

Data: 17/12/2026  
Frente: Teoria dos Nós  
Repositório: `Gabihenri/teoria-dos-nos`  
Branch: `main`

## Pergunta

As taxas de resíduos observadas no censo finito permanecem semelhantes quando removemos, um de cada vez, todos os cenários direcionais associados a um par de arestas?

## Método

Agrupar os 578 cenários válidos pelos 153 pares distintos. Para cada par, registrar quantidade de cenários, quantidade de resíduos não nulos e incidências primária/secundária. Em seguida:
- calcular a taxa integral de resíduos por classe árvore–árvore, corda–árvore e corda–corda;
- excluir cada par integralmente, recalcular a taxa da classe e obter mínimo, máximo e amplitude leave-one-pair-out;
- repetir a exclusão no conjunto global;
- verificar conservação dos 153 pares e 578 cenários entre classes.

A exclusão é por par completo, não por cenário individual, para evitar tratar direções do mesmo par como observações independentes.

## Interpretação

A amplitude de exclusão é uma análise determinística de sensibilidade. Não constitui intervalo de confiança, bootstrap, modelo probabilístico ou evidência de estabilidade fora do censo analisado. Classes com um único par não têm taxa leave-one-pair-out definida.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_441_leave_one_pair_out_stability.py`
- Testes: `scripts/tests/test_stage583cz3ah7_441_leave_one_pair_out_stability.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-441.yml`

## Resultado computacional provisório

A execução integral corrigida foi concluída em duas CIs independentes (`50087120314` no commit `c45c168c23e3230364d601ceee7fe1694bcc61f9` e `50087172354` no commit `73c28fb7440b73b558a8021613fb962723957435`). Ambas aprovaram cálculo integral e testes unitários. Resultados:

- Censo: 153 pares, 578 cenários válidos e 15 cenários residuais.
- Taxa global integral: 2,595%.
- Leave-one-pair-out global: mínimo 2,091%, máximo 2,613%, amplitude 0,523 ponto percentual.
- Árvore–árvore: 21 pares, 72 cenários, 6 resíduos; taxa integral 8,333%; faixa LOO 5,882%–8,824%.
- Corda–árvore: 77 pares, 286 cenários, 9 resíduos; taxa integral 3,147%; faixa LOO 2,128%–3,191%.
- Corda–corda: 55 pares, 220 cenários, nenhum resíduo; faixa LOO 0%.

A menor taxa global ocorre ao excluir o par `[[0,1],[2,3]]`. Os valores foram reproduzidos nas duas execuções corrigidas; a amplitude global é 0,52265 ponto percentual (arredondada a 0,523 p.p.).

## Estado

A CI inicial `50085956310` falhou apenas no teste unitário por expectativa incorreta no fixture sintético (mínimo esperado 0 em vez de 0,5). O teste foi corrigido: ao excluir o par com um único resíduo em um cenário, restam um resíduo em dois cenários, taxa 0,5. As duas execuções corrigidas `50087120314` e `50087172354` concluíram com sucesso; em ambas, o cálculo integral e os dois testes unitários passaram. AH.7.441 homologada quanto à execução e às invariantes verificadas.

## Escopo

Censo finito de perturbações simultâneas ±1 no grafo ponderado AH.421, com classes definidas relativamente à árvore-base fixa. Não se afirma causalidade, probabilidade, universalidade ou invariância topológica.
