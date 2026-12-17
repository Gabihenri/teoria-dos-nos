# Etapa 583-CZ.3-AH.7.474 — padrões de incidência entre arestas nas trocas

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** `main`

## Pergunta

A interseção entre os extremos da aresta retida (e), da retirada (f) e da inserida (g) permite refinar a distribuição da variação
\[
\Delta m=m_T(e)-m_{T-f+g}(e)?
\]

## Definição de classe

A assinatura de incidência é
\[
\bigl(|e\cap f|,|e\cap g|,|f\cap g|,|V(e)\cup V(f)\cup V(g)|\bigr),
\]
em que cada aresta é identificada pelo conjunto de seus extremos. Como as arestas são distintas num grafo simples, cada interseção tem cardinalidade 0 ou 1.

## Resultado preliminar extraído do artefato AH.473

A estratificação revelou nove padrões de incidência, que particionam as 1.860.912 testemunhas. O padrão triangular ((1,1,1,3)), em que as três arestas formam um triângulo, apresenta histograma simétrico em torno de zero e soma assinada nula. Isso não ocorre em todas as demais classes.

Importante: todas as nove classes ainda contêm variações negativas, nulas e positivas. Portanto, a incidência simples dos extremos não determina sozinha o sinal da variação.

## Método e artefatos

O verificador reutiliza a enumeração AH.473 e agrega os histogramas por assinatura de incidência, verificando conservação exata do total:
- Verificador: `scripts/verify_stage583cz3ah7_474_endpoint_incidence_patterns.py`
- Testes: `scripts/tests/test_stage583cz3ah7_474_endpoint_incidence_patterns.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-474.yml`

## Limites epistemológicos

Os resultados são um censo combinatório finito no grafo auxiliar. A simetria observada na classe triangular é uma propriedade desta contagem e não implica simetria topológica de nós ou enlaces, nem uma lei universal ou probabilística.

## Homologação

Pendente de cálculo, artefato, testes e CI verde.


## Correção de implementação

A primeira execução da CI `50112482870` falhou na checagem de simetria do histograma triangular por uma conversão de tipo (`str` para `int`) no cálculo das chaves opostas. A lógica matemática e os dados de entrada não foram a causa. O verificador foi corrigido no commit `110c96aa329f5351237990c44e3f7efbd11c280d`; a reexecução após a correção ainda precisa ser concluída para homologação.


## Homologação

**Homologada** na execução `50113833993`, concluída com sucesso. O verificador corrigido classificou as 1.860.912 testemunhas em nove padrões de incidência; as nove classes contêm sinais negativo, nulo e positivo, e a classe triangular mantém histograma simétrico. Artefato `ah474-endpoint-incidence-patterns` publicado e testes unitários aprovados.


## Nota de revisão metodológica — 17/12/2026

A CI verde confirma a execução do classificador, mas não corrige a hipótese de validade herdada da AH.473. Os nove padrões e suas frequências descrevem as 1.860.912 configurações históricas; como parte delas não produz uma árvore após (T-f+g), não constituem a distribuição de padrões das trocas de base válidas. A AH.477 audita a conectividade e a classificação válida será reavaliada.

## Resultado da auditoria de conectividade AH.477

A CI AH.477 (`50114566300`) classificou 828.696 das 1.860.912 configurações como trocas válidas. Os nove padrões de incidência aqui apresentados pertencem ao conjunto misto anterior; não devem ser citados como distribuição das trocas válidas até que a estratificação seja refeita com o filtro de conectividade.