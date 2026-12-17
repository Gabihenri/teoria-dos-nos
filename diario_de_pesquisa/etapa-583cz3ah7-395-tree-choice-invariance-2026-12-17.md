# Etapa 583-CZ.3-AH.7.395 — invariância da apresentação sob escolha da árvore maximal do grafo

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Verificar se a apresentação algébrica de AH.386 permanece com o mesmo tipo de redução quando se altera a árvore maximal do grafo finito de espaços, mantendo fixas as quatro superfícies-vértice, as cinco identificações de fronteira e as bases locais canônicas.

## Implementação

- `graph_of_surfaces_presentation` em AH.385 agora aceita o parâmetro opcional `tree_edges`.
- A entrada é validada: deve conter exatamente (V-1) índices válidos, ser conexa e não conter ciclos.
- `scripts/verify_stage583cz3ah7_395_tree_choice_invariance.py` enumera todas as árvores geradoras do grafo de colagens AH.386.
- Para cada árvore, constrói a apresentação, confere se as letras estáveis correspondem precisamente às arestas fora da árvore e aplica as eliminações unitárias de Tietze.
- AH.394 é executada como controle: a equivalência completa com a base celular e o mapa inverso continuam certificados para a árvore canônica.

## Resultado

O grafo de colagens tem quatro vértices e cinco arestas. Foram enumeradas **oito árvores geradoras distintas**.

Em todas as oito escolhas:
- 118 geradores na apresentação inicial;
- 113 relatores;
- duas letras estáveis, associadas às duas arestas fora da árvore;
- 113 eliminações unitárias de Tietze;
- cinco geradores sobreviventes;
- zero relatores restantes.

Logo, para cada uma das oito árvores, a apresentação computacional reduz a uma apresentação de (F_5). A superfície quociente permanece orientável de gênero 2, com duas componentes de fronteira; o posto livre esperado é (2g+b-1=5).

## Interpretação e limites

O resultado certifica a invariância do tipo de redução algébrica para todas as árvores geradoras do grafo de colagens desta fixture. A apresentação e a atribuição de letras estáveis mudam com a árvore, mas o processo de Tietze retorna (F_5) em todos os casos.

A AH.394 fornece o mapa completo gerador por gerador, seu inverso e as composições verificadas para a árvore canônica. Nesta etapa, **não** foi construído ainda um mapa explícito de Nielsen entre cada uma das sete bases alternativas e a base canônica. A redução comum a (F_5) não deve ser confundida com esse certificado de transporte.

As árvores geradoras locais das superfícies-vértice também foram mantidas canônicas. Alterá-las exige recalcular simultaneamente as apresentações dos grupos-vértice e as palavras das inclusões de fronteira; essa tarefa fica para etapa posterior, sem misturar mudanças de base locais com a mudança da árvore do grafo.

## Arquivos

- `scripts/verify_stage583cz3ah7_395_tree_choice_invariance.py`
- `scripts/tests/test_stage583cz3ah7_395_tree_choice_invariance.py`
- `.github/workflows/verify-stage583cz3ah7-395.yml`
- Alteração compatível em `scripts/verify_stage583cz3ah7_385_finite_graph_of_surfaces.py` para receber e validar `tree_edges`.

## Homologação

CI [50061190584](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50061190584): sucesso; cinco testes aprovados.  
CI de regressão AH.394 [50061190462](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50061190462): sucesso.

Etapa homologada para a fixture AH.386 e para as oito árvores geradoras enumeradas.


## CI final após diário e índice

A execução final [50061307379](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50061307379) foi concluída com sucesso: verificador aprovado e cinco testes aprovados. A execução confirma as oito árvores geradoras e as oito reduções a (F_5). A regressão AH.394 também havia passado na execução [50061190462](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50061190462).
