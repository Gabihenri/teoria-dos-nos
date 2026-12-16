# Etapa 583-CZ.3-S — inclusão-exclusão por histogramas de assinatura em F5

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Status:** homologada como identidade de contagem ponderada; censo integral ainda pendente.

## Objetivo

Transformar a fórmula da etapa CZ.3-R em uma contagem por histogramas, de modo que a inclusão-exclusão não conte apenas pares de caminhos, mas preserve o produto das assinaturas em (\mathbb F_5^*\).

## Fórmula

Para cada caminho orientado de três arestas (P), com coeficientes (w_1,w_2,w_3\), usa-se:
[
s(P)=\frac{w_1w_3}{w_2}\pmod 5.
]

Para um par de caminhos (P,Q) unidos pelas duas arestas cruzadas de coeficientes (x_1,x_2):
[
h=\frac{s(P)s(Q)}{x_1x_2}\pmod 5.
]

O histograma de produtos é a convolução multiplicativa dos histogramas de assinaturas. A inclusão-exclusão é aplicada separadamente em cada classe de produto:
[
H_{\rm válido}=H_{\rm total}
-H_{\rm mesma\ linha}
-H_{\rm mesma\ coluna}
+H_{\rm mesmo\ par\ (linha,coluna)}.
]

Antes da agregação, são excluídos os próprios extremos de cada caminho e os extremos do caminho oposto. A última parcela restaura exatamente os pares que compartilham simultaneamente a linha e a coluna internas.

## Verificação computacional

O verificador `scripts/verify_stage583cz3s_f5_c8_histogram_ie.py` comparou, bin a bin, a identidade por histogramas com a enumeração direta de pares de caminhos em cada junção:
- 65.536 suportes bipartidos K4,4;
- 18.432 ciclos C8 nesses suportes;
- classes agregadas K4,4: 10.240 em ({1,4}) e 8.192 em ({2,3});
- 100 matrizes retangulares ponderadas aleatórias;
- 17.315 ciclos adicionais, com 8.759 em ({1,4}) e 8.556 em ({2,3}).

As classes agregadas foram divisíveis por quatro, como exige a multiplicidade das quatro decomposições de cada C8. A primeira execução revelou um erro de degenerescência: o catálogo inicial permitia que um vértice interno coincidisse com o próprio extremo do caminho. O catálogo foi corrigido para excluir esses extremos antes da inclusão-exclusão; a execução final passou. As duas execuções posteriores ao ajuste terminaram com sucesso.

## CI e artefato homologado

- Run: `49742651499`
- Job: `153234753752`
- Conclusão: `success`
- Artefato: `16973650346`
- SHA-256 ZIP: `df18464361ca21799494a2172ed5aabe6446655e39fdba5efda7500368c498dc`
- Script: `scripts/verify_stage583cz3s_f5_c8_histogram_ie.py`
- Workflow: `.github/workflows/verify-stage583cz3s.yml`

## Limite e próxima etapa

Esta etapa valida a identidade de histogramas em suportes pequenos e matrizes retangulares aleatórias. **Não calcula a distribuição global** dos 157.435.838.818 ciclos C8 na matriz de incidência completa.

A próxima etapa CZ.3-T deve implementar a versão componente a componente com assinaturas compactadas e acumulação por classe de holonomia, medindo primeiro o custo real por componente. A distribuição global só poderá ser afirmada após a execução integral, verificação independente e artefato auditável. Nenhuma interpretação como invariante topológico do enlace é autorizada por este resultado isolado.
