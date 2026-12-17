- AH.7.508 — **homologada** na CI `50130608018`: lema de Burnside coincide com enumeração canônica nos quatro representantes (17, 58, 74, 38 órbitas; total 187); 486 pontos de suporte; 828.696 trocas válidas; todos os testes aprovados; artefato `17151897036`, SHA-256 `bdfe6b6bbae2917411c2cb61e65d8b80d155a3a5c365fb2110bfb940a1fcfb9f`. Escopo: censo auxiliar, não invariante topológico.\n# Etapa 583-CZ.3-AH.7.508 — lema de Burnside para órbitas do suporte

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta
A contagem de 187 termos armazenados na AH.506 pode ser obtida por uma fórmula independente da escolha de representantes canônicos?

## Método
Aplicar o lema de Burnside a cada suporte tridimensional dos quatro representantes. Calcular os pontos fixos de cada elemento do estabilizador, dividir a soma pelo tamanho do grupo e comparar com a enumeração canônica direta. Verificar também a constância das multiplicidades nas órbitas.

## Arquivos
- Protocolo: `fundamentals/protocol-burnside-support-orbits.md`
- Verificador: `scripts/verify_stage583cz3ah7_508_burnside_support_orbits.py`
- Testes: `scripts/tests/test_stage583cz3ah7_508_burnside_support_orbits.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-508.yml`

## Estatuto
Em validação automatizada. O resultado esperado é reproduzir 187 órbitas a partir de 486 pontos de suporte nos quatro representantes; nenhum resultado é presumido antes da CI.
