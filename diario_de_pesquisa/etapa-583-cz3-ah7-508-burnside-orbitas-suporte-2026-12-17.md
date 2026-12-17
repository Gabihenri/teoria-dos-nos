# Etapa 583-CZ.3-AH.7.508 — lema de Burnside para órbitas do suporte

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
**Homologada** na CI `50130608018`, com todos os passos e testes unitários aprovados. Artefato `17151897036`, SHA-256 do ZIP `bdfe6b6bbae2917411c2cb61e65d8b80d155a3a5c365fb2110bfb940a1fcfb9f`. Resultado inspecionado: 828.696 trocas válidas; 486 pontos de suporte; Burnside e enumeração canônica coincidem exatamente em 17, 58, 74 e 38 órbitas nos quatro representantes, totalizando 187. Contagens de pontos fixos: `[70,10,10,1,1,10]`, `[102,14]`, `[136,12]` e `[178,16,16,1,1,16]`. Escopo restrito ao censo auxiliar; não é invariante de nós/links.
