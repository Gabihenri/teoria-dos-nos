# Etapa 583-CZ.3-AH.7.458 — órbitas de automorfismos do grafo ponderado e classes de resposta

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

As classes de resposta das arestas identificadas em AH.456 podem ser explicadas, total ou parcialmente, por simetrias exatas do grafo ponderado subjacente?

## Hipótese operacional

Se uma permutação dos oito vértices preserva exatamente a adjacência e todos os pesos, então ela é um automorfismo do grafo ponderado. A ação desse grupo sobre as arestas produz órbitas. Como a enumeração de árvores geradoras e os critérios lexicográficos são invariantes por relabeling, arestas da mesma órbita devem compartilhar a assinatura numérica de resposta, desde que tenham o mesmo domínio admissível de perturbações.

A identidade literal das árvores selecionadas deve ser comparada com cuidado: sob automorfismos, os conjuntos de rótulos podem mudar. Portanto, classes completas definidas por igualdade literal de rótulos podem subdividir uma órbita sem contradizer a equivariância.

## Método

- Reconstruir o grafo ponderado de 8 vértices e 18 arestas pela cadeia AH.411/AH.414.
- Enumerar as 8! permutações e reter apenas as que preservam exatamente adjacência e peso de cada aresta.
- Calcular as órbitas da ação dos automorfismos sobre as 18 arestas.
- Importar o censo de resposta AH.456, sem redefinir suas assinaturas.
- Verificar que cada órbita está contida em uma única classe numérica; verificar também se cada classe numérica é união de órbitas.
- Registrar separadamente como as órbitas se distribuem entre classes completas, que incluem árvores selecionadas com rótulos literais.

## Arquivos

- Verificador: `scripts/verify_stage583cz3ah7_458_weighted_automorphism_response_orbits.py`
- Testes: `scripts/tests/test_stage583cz3ah7_458_weighted_automorphism_response_orbits.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-458.yml`

## Resultado do cálculo exato (artefato da CI)

A enumeração de todas as (8! = 40,320) permutações encontrou:

- **1 automorfismo ponderado**, a identidade;
- **18 órbitas de arestas**, todas unitárias;
- **15 classes numéricas** na assinatura AH.456;
- **66 perturbações admissíveis** e 6 excluídas por peso não positivo.

A classe numérica de quatro arestas
[
{(1,5),(1,6),(4,6),(5,6)}
]
é a união de quatro órbitas unitárias distintas. Portanto, a igualdade de resposta numérica observada nessas quatro arestas **não é explicada por automorfismos não triviais** do grafo ponderado: a instância tem grupo de automorfismos ponderados trivial.

Esse achado é compatível com o lema AH.459: a implicação “mesma órbita (Rightarrow) mesma resposta” é verdadeira, mas, nesta instância, não agrupa arestas distintas. A recíproca não vale aqui: quatro arestas distintas têm a mesma assinatura numérica sem pertencer à mesma órbita.

**Situação de validação:** o cálculo e o artefato JSON da CI `50104714656` foram concluídos; os testes unitários ainda estavam em execução na última consulta. Logo, os valores são resultados computacionais produzidos, mas a AH.458 ainda não está homologada.

## Estado

Implementação publicada; cálculo exato concluído e artefato produzido na CI `50104714656`; testes unitários ainda pendentes na última consulta. Não declarar homologação até CI verde.

## Limites

O teste diz respeito exclusivamente ao grafo ponderado finito derivado da codificação combinatória atual. Automorfismo do grafo ponderado não é automaticamente equivalência de nós ou enlaces. Coincidência de classes de resposta não constitui invariante topológico. A etapa não reivindica classificação topológica nem novidade matemática.
