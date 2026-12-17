# Etapa 583-CZ.3-AH.7.486 — redução da base de momentos mistos por reversão

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Objetivo

Quantificar quantas estatísticas mistas são independentes após aplicar a simetria de transposição homologada na AH.485, para graus totais 2, 4, 6 e 8.

## Contagem teórica candidata

Cada classe possui (3+5+7+9=24) posições de momentos mistos. Nas quatro classes auto-reversas, (S(p,q)=S(q,p)), restando (2+3+4+5=14) posições independentes por classe: 56 no total.

Em cada um dos dois pares de classes reversas, basta guardar os 24 momentos de uma classe; os 24 da parceira são recuperados por transposição. Isso acrescenta 48 posições.

Portanto, a base candidata tem
[
4cdot14+2cdot24=104
]
momentos independentes, em vez de 192. As 88 posições restantes devem ser reconstruíveis por AH.485, uma redução de (88/192).

## Auditoria

O verificador percorre os dados mistos exatos produzidos pela rotina AH.484, valida cada relação de transposição e enumera explicitamente os representantes da base. A CI deve confirmar 104 representantes e 88 posições redundantes, distribuídos entre quatro classes auto-reversas e dois pares de classes.

## Artefatos

- Verificador: `scripts/verify_stage583cz3ah7_486_independent_moment_basis.py`
- Testes: `scripts/tests/test_stage583cz3ah7_486_independent_moment_basis.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-486.yml`

## Estado

Pendente de cálculo, artefato e CI verde. A redução é uma contagem estrutural deduzida da simetria AH.485; a auditoria computacional da base e das posições redundantes ainda não foi homologada.

## Escopo

A redução refere-se somente aos momentos mistos da enumeração finita de trocas de árvores geradoras no grafo auxiliar. Não é um invariante de nó ou enlace.


## Homologação

**Homologada** na CI `50120211845`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50120211845). O cálculo, publicação do resumo, upload do artefato e três testes unitários concluíram com sucesso. O artefato `result.json` foi baixado e inspecionado: 192 posições totais, 104 representantes independentes e 88 reconstruíveis por reversão, redução de 45,833333%. A classificação contém quatro classes auto-reversas com 14 representantes cada e dois pares reversos com 24 representantes por par.
