# Etapa 583-CZ.3-AH.7.493 — custo de chaves em largura fixa

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** \`main\`

## Motivação

AH.492 mostrou que a codificação radix é reversível, mas não reduz o número de coeficientes. Esta etapa compara somente o custo ideal das chaves de suporte em largura fixa, sem incluir multiplicidades ou metadados.

## Cálculo

No censo AH.492, \(0\le X,Y\le9\), há 348 chaves de suporte somadas nas oito classes. A chave bivariada exige 4 bits para cada coordenada, totalizando 8 bits. O expoente radix varia até 93 e exige 7 bits. A economia ideal é, portanto, um bit por chave, ou 348 bits (43,5 bytes equivalentes).

## Ressalva

A conta não prediz o tamanho de arquivos JSON/CSV, registros de banco ou arquivos comprimidos. Cabeçalhos, alinhamento, coeficientes e metadados não foram contabilizados. O resultado é estritamente uma comparação de payload de chaves em largura fixa.

## Artefatos

- Proposição: \`fundamentals/proposition-fixed-width-radix-key-cost.md\`
- Verificador: \`scripts/verify_stage583cz3ah7_493_fixed_width_key_cost.py\`
- Testes: \`scripts/tests/test_stage583cz3ah7_493_fixed_width_key_cost.py\`
- Workflow: \`.github/workflows/verify-stage583cz3ah7-493.yml\`

## Estado

Pendente de CI, inspeção do artefato e testes.


## Homologação

**Homologada** na CI \`50123820044\`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50123820044). Todos os steps, incluindo os testes unitários, concluíram com sucesso. O artefato \`ah493-fixed-width-key-cost\` foi baixado e inspecionado. Confirma 8 bits por chave bivariada, 7 bits por chave radix e economia ideal total de 348 bits (43,5 bytes equivalentes), sem incluir multiplicidades ou metadados.