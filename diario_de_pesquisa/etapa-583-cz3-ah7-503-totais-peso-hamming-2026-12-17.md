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
