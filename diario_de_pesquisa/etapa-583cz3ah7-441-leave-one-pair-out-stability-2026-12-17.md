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

A execução integral do verificador na CI `50085956310` produziu:

- Censo: 153 pares, 578 cenários válidos e 15 cenários residuais.
- Taxa global integral: 2,595%.
- Leave-one-pair-out global: mínimo 2,091%, máximo 2,613%, amplitude 0,523 ponto percentual.
- Árvore–árvore: 21 pares, 72 cenários, 6 resíduos; taxa integral 8,333%; faixa LOO 5,882%–8,824%.
- Corda–árvore: 77 pares, 286 cenários, 9 resíduos; taxa integral 3,147%; faixa LOO 2,128%–3,191%.
- Corda–corda: 55 pares, 220 cenários, nenhum resíduo; faixa LOO 0%.

A menor taxa global ocorre ao excluir o par `[[0,1],[2,3]]`. Esses números são resultados do verificador integral, mas ainda são provisórios para fins de homologação porque a suíte unitária não passou naquela execução.

## Estado

A CI `50085956310` concluiu o cálculo integral com sucesso, mas falhou em um teste unitário por expectativa incorreta no fixture sintético (mínimo esperado 0 em vez de 0,5). A versão atual do teste em `main` foi corrigida: ao excluir o par com um único resíduo em um cenário, restam um resíduo em dois cenários, taxa 0,5. A correção está no commit `c45c168c23e3230364d601ceee7fe1694bcc61f9`; atualização do workflow no commit `73c28fb7440b73b558a8021613fb962723957435`. Ainda não foi localizada uma nova execução de CI associada a esses commits. Portanto, AH.7.441 permanece não homologada.

## Escopo

Censo finito de perturbações simultâneas ±1 no grafo ponderado AH.421, com classes definidas relativamente à árvore-base fixa. Não se afirma causalidade, probabilidade, universalidade ou invariância topológica.
