# Etapa 583-CZ.3-AH.7.500 — estrutura combinatória das oito classes

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

As oito classes de AH.494 são oito fenômenos independentes ou decorrem de uma estrutura combinatória comum?

## Resultado matemático

Na decomposição (U,W,B), as arestas retida, removida e inserida ligam, respectivamente, (U-B), (U-W) e (W-B). As três interseções par a par ocorrem em componentes distintos. Cada uma é binária, (alpha,eta,gamma\in\{0,1\}), e a união dos extremos tem cardinalidade (6-alpha-eta-gamma). Portanto a assinatura tem necessariamente a forma
[
(\alpha,\beta,\gamma,6-\alpha-\beta-\gamma),
]
com exatamente oito padrões possíveis.

A reversão troca removida e inserida, induzindo
[
(\alpha,\beta,\gamma,u)\mapsto(\beta,\alpha,\gamma,u).
]
Consequentemente há quatro classes auto-reversas e dois pares de classes mutuamente reversas.

## Auditoria computacional

O verificador AH.500 reconstrói o censo de AH.494, verifica a presença das oito assinaturas e compara exatamente os histogramas de cada classe com o histograma transposto da classe reversa. O total esperado é 828.696 trocas dirigidas.

## Arquivos

- Protocolo: `fundamentals/protocol-eight-incidence-classes.md`
- Verificador: `scripts/verify_stage583cz3ah7_500_incidence_structure.py`
- Testes: `scripts/tests/test_stage583cz3ah7_500_incidence_structure.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-500.yml`

## Limites

A classificação é analítica para o modelo de três componentes e três tipos de aresta. A ocorrência integral e a simetria dos histogramas são resultados computacionais do censo AH.494. Nada aqui estabelece invariante topológico de nós/links, universalidade além do modelo, nem novidade bibliográfica.
