# Etapa 583-CZ.3-AH.7.373 — mapas explícitos entre refinamentos de fronteira

**Data:** 17/12/2026  
**Branch:** `research/ah7-373-explicit-refinement-maps`.

## Objetivo

Substituir a afirmação informal de que dois refinamentos representam a mesma superfície por certificados explícitos de mapas combinatórios entre as cellulações.

## Construção

Para uma cellulação base e uma fronteira selecionada, o certificado de refinamento associa cada aresta original a um caminho orientado de subarestas. A aplicação em vértices fixa os vértices antigos e registra os novos vértices por parâmetros racionais ao longo da aresta original. Cada caminhada de face e cada componente de fronteira é transportada pela expansão dos caminhos de arestas.

Para dois refinamentos de comprimentos (N_1,N_2), constrói-se um refinamento comum de comprimento
[
N_*=operatorname{lcm}(N_1,N_2).
]
Os dois mapas são verificados face a face e componente de fronteira a componente de fronteira, com igualdade das caminhadas transportadas no alvo comum.

## Invariantes verificados

- Continuidade e extremos corretos de cada caminho de arestas.
- Compatibilidade com todas as caminhadas de faces.
- Compatibilidade com todas as componentes de fronteira.
- Preservação de (Delta V=Delta E) e (Deltachi=0) para cada refinamento.
- Respeito às orientações negativas das referências de fronteira.

## Limites lógicos

O artefato certifica morfismos combinatórios de subdivisão por caminhos de arestas e um refinamento comum explícito. Não prova, para complexos arbitrários com mapas de incidência não regulares, um teorema geral de realização PL. A identificação PL é justificada no modelo regular em que cada face é um disco poligonal e a subdivisão apenas marca pontos adicionais nas arestas; essa hipótese deve ser auditada separadamente para os dados provenientes de mapas ribbon.

Não reconstrói ainda ((D,\alpha,\sigma)), nem estabelece equivalência de diagramas de nós.

## Arquivos

- `scripts/verify_stage583cz3ah7_373_explicit_refinement_maps.py`
- `scripts/tests/test_stage583cz3ah7_373_explicit_refinement_maps.py`
- `.github/workflows/verify-ah7-373-explicit-refinement-maps.yml`

**CI homologada:** execução GitHub Actions `50188478165` concluída com sucesso; verificador principal aprovado e 13 testes passaram em 0,14 s. A homologação é computacional e limitada aos morfismos combinatórios e fixtures declarados; revisão matemática e integração continuam pendentes.
