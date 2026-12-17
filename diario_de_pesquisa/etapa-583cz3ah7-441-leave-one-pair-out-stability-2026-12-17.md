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

## Estado

A execução integral do verificador passou na CI `50085956310`, mas um teste unitário revelou expectativa incorreta no fixture sintético (mínimo esperado 0 em vez de 0,5). O verificador do censo não falhou. A expectativa foi corrigida; nova CI disparada. A etapa permanece não homologada até os testes corrigidos passarem.

## Escopo

Censo finito de perturbações simultâneas ±1 no grafo ponderado AH.421, com classes definidas relativamente à árvore-base fixa. Não se afirma causalidade, probabilidade, universalidade ou invariância topológica.
