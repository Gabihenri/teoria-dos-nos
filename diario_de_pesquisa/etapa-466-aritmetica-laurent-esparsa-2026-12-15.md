# Etapa 466 — aritmética Laurent esparsa — 15/12/2026

## 1. Objetivo

Separar o custo da conectividade do custo algébrico. Na Etapa 464, cada estado de fronteira carregava uma expressão SymPy. Nesta etapa, o coeficiente é representado por um dicionário finito
\[
P(A)=\sum_{k\in\mathbb Z}c_kA^k,\qquad c_k\in\mathbb Z,
\]
armazenando apenas expoentes com coeficiente não nulo.

## 2. Operações exatas

Implementamos:
- soma com remoção imediata de coeficientes nulos;
- multiplicação por deslocamento de expoentes;
- convolução de suportes para produtos;
- potências de \(\delta=-A^2-A^{-2}\);
- agregação dos polinômios por chave de conectividade.

Não há aproximação numérica nem aritmética de ponto flutuante nos coeficientes.

## 3. Verificação

Cinco casos de largura 2, 3 e 4 fios são comparados simbolicamente com a soma de estados bruta da Etapa 460. A igualdade é exata, inclusive para expoentes negativos.

O script registra suporte Laurent, maior coeficiente absoluto observado, transições, tempo e memória.

## 4. Interpretação e cautelas

A representação esparsa pode evitar a sobrecarga de árvores de expressão simbólica quando o suporte é pequeno. Entretanto, a multiplicação é uma convolução e pode tornar o suporte denso. Também não é correto comparar diretamente o tempo da DP esparsa com a enumeração bruta SymPy como se apenas a representação algébrica mudasse: os algoritmos combinatórios são diferentes.

A comparação controlada com a DP SymPy da Etapa 464 fica reservada para a etapa seguinte. Não se afirma ganho universal.

## 5. Próxima etapa — 467

Executar uma comparação pareada:
- mesma DP de conectividade;
- mesma família e ordem de cruzamentos;
- coeficientes SymPy versus Laurent esparso;
- tempos, picos de memória, suporte e coeficientes;
- igualdade polinomial em todos os casos.

## Arquivos

- Verificador: \`scripts/borromean_stage466_sparse_laurent_dp.py\`
- Certificado: \`certificados/borromean_stage466_sparse_laurent_dp.json\`
- Workflow: \`.github/workflows/borromean-stage466.yml\`

**Status:** aguardando CI.


## Resultados homologados — CI 49543763997

As cinco verificações passaram. A DP esparsa coincidiu exatamente com a soma de estados SymPy independente em todas as palavras testadas:

| Fios | Cruzamentos | Suporte final | DP esparsa (s) | Referência bruta (s) |
|---:|---:|---:|---:|---:|
| 2 | 10 | 10 | 0,001588 | 0,481600 |
| 2 | 12 | 2 | 0,001341 | 3,989934 |
| 3 | 8 | 5 | 0,002410 | 0,108173 |
| 3 | 9 | 10 | 0,003103 | 0,236711 |
| 4 | 8 | 2 | 0,005560 | 0,116784 |

A comparação com a referência bruta não isola apenas a representação algébrica; por isso, os fatores de tempo não devem ser atribuídos exclusivamente à esparsidade. Essa separação foi feita na Etapa 467.
