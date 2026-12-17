# Etapa 583-CZ.3-AH.7.503 — totais por peso de Hamming

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`

## Padrão observado
Os totais das oito assinaturas de incidência parecem depender somente de (k=\alpha+\beta+\gamma). Valores por assinatura:
- (k=0): 50.352;
- (k=1): 112.728;
- (k=2): 124.248;
- (k=3): 67.416.

Para cada peso, todas as assinaturas correspondentes têm exatamente o mesmo total. O total geral é 828.696.

## Interpretação cautelosa
A regularidade é verificada computacionalmente no censo AH.494. Ela sugere uma possível simetria combinatória entre os três parâmetros de incidência, talvez uma ação de permutações, mas não demonstra tal ação. Não extrapolar para uma lei geral antes de construir uma bijeção ou prova.

## Arquivos
- Protocolo: `fundamentals/protocol-hamming-weight-incidence-totals.md`
- Verificador: `scripts/verify_stage583cz3ah7_503_hamming_weight_totals.py`
- Testes: `scripts/tests/test_stage583cz3ah7_503_hamming_weight_totals.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-503.yml`

## Limite
Resultado auxiliar do censo de trocas em árvores geradoras, não invariante topológico de nós/links.


## Homologação computacional e explicação estrutural

A CI `50128010414` terminou com sucesso: verificador, resumo, artefato e três testes unitários aprovados. A regularidade dos totais está homologada para o censo finito de 828.696 trocas.

A investigação seguinte identificou uma explicação combinatória candidata e explícita: reversão `R:(T;e,f,g)→(T-f+g;e,g,f)` e rotação `C:(T;e,f,g)→(T-f+g;g,e,f)`. Elas induzem, respectivamente, a transposição `(a,b,c)→(b,a,c)` e o ciclo `(a,b,c)→(b,c,a)), gerando `S3`. A demonstração detalhada e o teste dos histogramas tridimensionais foram separados na AH.504; a covariância tridimensional ainda aguarda CI.
