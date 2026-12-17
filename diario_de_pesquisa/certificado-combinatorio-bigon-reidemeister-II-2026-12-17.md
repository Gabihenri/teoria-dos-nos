# Etapa — Certificado combinatório de bigon para Reidemeister II

**Data:** 17/12/2026  
**Frente:** auditoria geométrica de G4–G6 no manuscrito Carmi–Cohen  
**Branch:** `main`

## Motivação

Os verificadores anteriores recebiam como dados booleanos declarações como “bigon vazio” e “fronteira preservada”. Isso era insuficiente para uma auditoria geométrica: as declarações precisam ser substituídas, ao menos em parte, por uma estrutura combinatória que permita conferir a face do diagrama.

## Construção implementada

Foi criado `scripts/verify_planar_rii_bigon.py`. A entrada é uma rotação combinatória (ordem cíclica dos semiarcos em cada vértice), emparelhamento dos semiarcos que formam arestas, e dados de cada crossing:
- quatro semiarcos incidentes;
- identificação das duas cordas/strands por pares opostos;
- strand que passa por cima;
- sinal orientado do crossing.

O verificador calcula a permutação de faces da rotação e procura uma face de comprimento dois cujas duas arestas conectam os dois crossings candidatos. Também verifica a consistência dos strands ao longo das arestas do bigon, sinais opostos e permanência do mesmo strand por cima nos dois crossings.

## Testes e CI

Arquivos:
- `scripts/verify_planar_rii_bigon.py`
- `scripts/tests/test_planar_rii_bigon.py`
- `.github/workflows/verify-planar-rii-bigon.yml`

Seis testes foram preparados: bigon válido sintético; sinais iguais; strand superior incompatível; ausência de bigon de duas arestas; sinal inválido; e semiarco reutilizado.

Workflow disparado: `50141954508`; job `154616379449`. No momento do registro, o job ainda estava **queued**; portanto não se declara CI aprovada.

## Limites matemáticos

1. O verificador checa uma rotação combinatória fornecida; não extrai a rotação das figuras do PDF.
2. Uma face de comprimento dois na rotação certifica um bigon combinatório no mapa fornecido, mas a correspondência entre esse mapa e o desenho do artigo continua sendo uma etapa independente.
3. O certificado local não demonstra por si só que todos os demais arcos/portos do tangle são preservados; isso exige a comparação dos mapas completos dos estados antes/depois, relativamente à fronteira.
4. A validade do movimento RII ainda requer que a identificação das duas strands e a orientação dos portos esteja corretamente transcrita.

## Conclusão

**Avanço metodológico, não homologação geométrica.** A auditoria passa a ter um formato capaz de verificar uma condição local de bigon a partir de dados combinatórios explícitos. Nenhum dado foi inventado para preencher as figuras G4–G6. A reconstrução real dos portos, strands e rotações permanece pendente.

## Resultado da CI e correções

A primeira execução falhou por dois problemas do próprio verificador/test harness: import path dos testes e inclusão dos darts de grau um na permutação de faces. Ambos foram corrigidos. A execução final `50142168101`, job `154617123605`, concluiu com **success**; os seis testes passaram. Isso homologa apenas a implementação sobre o mapa sintético, não as figuras do artigo.

Commits principais: verificador `60b64ec`, teste `15d42f2`, workflow `a9762d8`, correção da orientação da face `01c832f`, mapa sintético `4208296`, correção de import `6932294`, inclusão de darts de fronteira `86529c3`.
