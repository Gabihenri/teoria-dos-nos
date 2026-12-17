# Etapa 583-CZ.3-AH.7.377 — auditoria e classificação de superfícies

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Desenvolver um classificador que não deduza gênero apenas da característica de Euler. Primeiro, a entrada deve ser validada como apresentação celular de uma superfície compacta, conexa e bidimensional; em seguida, testa-se orientabilidade e só então se calcula gênero ou número de crosscaps.

## Critérios combinatórios implementados

1. Cada face deve possuir palavra de incidência fechada e contínua.
2. Cada aresta deve ter exatamente uma incidência de face (fronteira) ou duas (interior). Zero ou mais de duas incidências não descrevem uma superfície de dimensão 2 sem hipóteses adicionais.
3. O 1-esqueleto deve ser conexo.
4. O link de cada vértice deve ser uma única cadeia (vértice de fronteira) ou um único ciclo (vértice interior).
5. As arestas de fronteira devem formar união disjunta de ciclos.

Os links distinguem as duas extremidades de uma aresta, inclusive para arestas-loop. As incidências das faces são interpretadas com orientação, não apenas como conjuntos de arestas.

## Orientabilidade

A cada face (f) associa-se uma variável (x_f\in\{+1,-1\}), indicando se a orientação de referência da face é mantida ou invertida.

Se uma aresta interior (e) aparece em duas faces (f_1,f_2), com sinais (s_1,s_2\in\{+1,-1\}) nas palavras de incidência, a coerência exige:
[
x_{f_2}=-x_{f_1}s_1s_2.
]
A propagação dessas restrições no grafo dual detecta contradições. Ausência de contradição fornece uma orientação coerente para a superfície validada; uma contradição certifica não orientabilidade dentro do modelo combinatório.

## Classificação após validação

Com (V,E,F) células e (b) componentes de fronteira:
[
\chi=V-E+F.
]
Se orientável:
[
g=\frac{2-b-\chi}{2}.
]
Se não orientável:
[
k=2-b-\chi,
]
onde (k) é o número de crosscaps.

A implementação rejeita valores incompatíveis com as fórmulas. Não tenta classificar objetos que falhem os critérios de superfície.

## Exemplos incluídos

- Disco: orientável, gênero 0, uma fronteira.
- Esfera: orientável, gênero 0, sem fronteira.
- Toro: orientável, gênero 1.
- Plano projetivo: não orientável, um crosscap.
- Garrafa de Klein: não orientável, dois crosscaps.

## Arquivos

- `scripts/verify_stage583cz3ah7_377_surface_classification.py`
- `scripts/tests/test_stage583cz3ah7_377_surface_classification.py`
- `.github/workflows/verify-stage583cz3ah7-377.yml`

## Estado epistemológico

**Demonstrado matematicamente sob as hipóteses verificadas:** a propagação de orientações pelas incidências de faces é um teste combinatório de orientabilidade; as fórmulas de Euler classificam o gênero/crosscap de uma superfície compacta conexa após a validação da condição de superfície e uso do teorema de classificação de superfícies.

**A verificar computacionalmente:** a implementação dos links de vértices, das incidências e da propagação em todos os exemplos e testes da etapa.

**Limites:** o classificador aceita apresentações poligonais finitas com extremos de arestas explicitados e palavras de fronteira fechadas. A validação é deliberadamente conservadora; não reconhece automaticamente toda apresentação abstrata de superfície, especialmente estruturas com subdivisões singulares ou identificações que precisem ser normalizadas primeiro. O resultado depende da correção do modelo de incidências fornecido.

## Critério de homologação

A etapa só será homologada após o verificador e a suíte completa passarem na CI. Os exemplos não substituem a validação local de cada entrada nem autorizam extrapolações para complexos que não satisfaçam as hipóteses.


## Homologação computacional

- [Execução 50050927100](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50050927100) — sucesso.
- O verificador principal executou os quatro casos de referência: disco, esfera, toro e plano projetivo.
- Nove testes passaram, incluindo garrafa de Klein, contradição de orientabilidade, aresta com incidência excessiva, desconexidade e passeio de face inválido.
- A primeira execução de testes revelou uma expectativa incorreta no teste de vértice isolado: a verificação de conexidade ocorre antes da verificação de links. O teste foi corrigido para refletir a ordem real e a execução subsequente passou integralmente.

**Homologação limitada:** a CI confirma os exemplos e invariantes cobertos; não prova que toda apresentação arbitrária de superfície será reconhecida. A validação continua conservadora e depende da fidelidade da estrutura de incidências.
