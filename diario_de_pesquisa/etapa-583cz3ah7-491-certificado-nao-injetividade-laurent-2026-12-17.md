# Etapa 583-CZ.3-AH.7.491 — certificado de não injetividade da projeção de Laurent

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** \`main\`

## Questão

A projeção \(F(z,w)\mapsto F(t,t^{-1})\) permite recuperar o polinômio bivariado?

## Proposição

Uma fibra \(x-y=d\) com dois pares distintos no suporte positivo fornece imediatamente dois polinômios bivariados distintos, de coeficientes inteiros não negativos, com a mesma projeção. Basta transferir uma unidade de coeficiente entre os dois monômios da fibra.

## Testemunha AH.490

A classe \((1,0,1,4)\), diferença \(d=0\), contém os pares \((2,2)\) e \((3,3)\). A perturbação
\[
F'=F-z^2w^2+z^3w^3
\]
mantém coeficientes não negativos e a mesma especialização de Laurent, mas altera o polinômio bivariado.

## Auditoria

O verificador AH.491 reexecuta o censo AH.490 e valida a testemunha, além das contagens de 88 fibras multivaloradas e máximo de cinco pares por fibra. O argumento algébrico geral está formalizado em \`fundamentals/proposition-laurent-projection-noninjectivity.md\`.

## Estado

Pendente de CI, artefato e testes unitários.

## Escopo

Não injetividade da projeção em polinômios de coeficientes inteiros não negativos, certificada por dados de trocas de árvores geradoras do grafo auxiliar. Não é invariante topológico nem distribuição probabilística.


## Homologação

**Homologada** na CI \`50122885177\`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50122885177). Verificador, resumo, artefato e três testes unitários concluíram com sucesso. O artefato \`ah491-laurent-noninjectivity-certificate\` foi baixado. A testemunha da classe \`(1,0,1,4)\), com os pares \`(2,2)\) e \`(3,3)\`, certifica a perturbação não trivial \(F'=F-z^2w^2+z^3w^3\), que mantém coeficientes não negativos e a mesma projeção Laurent. O censo confirma 88 fibras multivaloradas e máximo de cinco pares por fibra.