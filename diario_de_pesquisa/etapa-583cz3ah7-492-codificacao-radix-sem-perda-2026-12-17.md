# Etapa 583-CZ.3-AH.7.492 — codificação univariada sem perda por radix

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** \`main\`

## Motivação

AH.490 mostrou que \(F_s(t,t^{-1})\) colapsa pares distintos com mesma diferença. AH.492 investiga se a distribuição bivariada pode ser serializada em um único polinômio univariado sem perder informação.

## Resultado teórico

Se \(0\le X<B\), a codificação
\[
(X,Y)\longmapsto X+BY
\]
é injetiva. A substituição \(R_B(F)(q)=F(q,q^B)\) admite decodificação por divisão euclidiana: \(X=n\bmod B\), \(Y=\lfloor n/B\rfloor\).

## Auditoria computacional

O verificador calcula o limite máximo de \(X\) no censo, escolhe \(B=M+1\), e reenumera as 828.696 trocas válidas. Para as oito classes, verifica a ausência de colisões, a recuperação exata dos pares e a preservação das multiplicidades.

## Ressalva

Codificar em uma variável não significa comprimir: o número de coeficientes não nulos deve permanecer igual ao suporte bivariado. O método é uma representação serializada reversível, não uma redução garantida de informação ou tamanho.

## Artefatos e estado

- Proposição: \`fundamentals/proposition-lossless-radix-encoding-bivariate.md\`
- Verificador: \`scripts/verify_stage583cz3ah7_492_lossless_radix_encoding.py\`
- Testes: \`scripts/tests/test_stage583cz3ah7_492_lossless_radix_encoding.py\`
- Workflow: \`.github/workflows/verify-stage583cz3ah7-492.yml\`
- Estado: pendente de CI, artefato e testes.


## Homologação

**Homologada** na CI \`50123266757\`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50123266757). Todos os steps, incluindo os três testes unitários, terminaram com sucesso. O artefato \`ah492-lossless-radix-encoding\` foi baixado e inspecionado: 828.696 trocas válidas, oito classes, 348 chaves de suporte, \(M_X=M_Y=9\), base radix \(B=10\), expoente máximo 93, decodificação exata e preservação das multiplicidades. Nenhuma colisão foi observada.