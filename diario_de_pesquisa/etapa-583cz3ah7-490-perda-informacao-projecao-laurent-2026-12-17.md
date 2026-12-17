# Etapa 583-CZ.3-AH.7.490 — perda de informação na projeção de Laurent

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** \`main\`

## Pergunta

A função geradora univariada \(F_s(t,t^{-1})\), que registra \(X-Y\), determina a função geradora bivariada \(F_s(z,w)\)?

## Análise

A especialização é a aplicação
\[
z^Xw^Y\longmapsto t^{X-Y}.
\]
Logo, o coeficiente de \(t^d\) é a soma das multiplicidades de todos os pares \((X,Y)\) na fibra \(X-Y=d\). Pares distintos com a mesma diferença são agregados. A projeção sempre preserva a distribuição ponderada da diferença, mas não necessariamente permite reconstruir a distribuição conjunta.

AH.489 encontrou 348 pares distintos de suporte bivariado, somados sobre as oito classes. AH.490 calcula, por classe, o suporte das diferenças, o excesso de colisões e exemplos explícitos de fibras com pares distintos.

## Auditoria

O verificador reexecuta o censo de 828.696 trocas direcionadas válidas e calcula os histogramas conjuntos e suas projeções. Os testes exigem colisões reais; nenhum número de suporte projetado é antecipado sem o resultado do cálculo.

## Artefatos

- Verificador: \`scripts/verify_stage583cz3ah7_490_laurent_projection_information_loss.py\`
- Testes: \`scripts/tests/test_stage583cz3ah7_490_laurent_projection_information_loss.py\`
- Workflow: \`.github/workflows/verify-stage583cz3ah7-490.yml\`

## Estado

Pendente de CI, inspeção do artefato e testes unitários.

## Escopo

Estatística combinatória das trocas válidas de árvores geradoras no grafo auxiliar; não é invariante de nó ou enlace nem distribuição probabilística.
