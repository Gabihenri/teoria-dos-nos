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


## Resultado homologado

**Homologada** na CI \`50122299693\`: [execução](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50122299693). O censo de 828.696 trocas válidas e oito classes confirmou:
- 348 pares distintos no suporte conjunto, somados por classe;
- 120 diferenças distintas no suporte projetado, somadas por classe;
- excesso de 228 ocorrências de suporte colapsadas pela projeção;
- 88 fibras (classe, diferença) contendo mais de um par distinto;
- fibra máxima com cinco pares distintos.

Exemplo concreto, na classe \`(1,0,1,4)\), a diferença zero recebe os pares \`(2,2),(3,3),(4,4),(5,5),(6,6)\`. A função de Laurent agrega esses cinco monômios em um único coeficiente de \(t^0\), perdendo a localização bivariada, embora preserve a multiplicidade total.

O artefato \`ah490-laurent-projection-information-loss\` foi baixado e inspecionado; todos os três testes unitários passaram.

## Conclusão

A especialização de Laurent não é injetiva sobre os polinômios bivariados observados: ela preserva os totais por diferença \(d=X-Y\), mas não determina em geral a distribuição conjunta. Resultado estritamente combinatório do grafo auxiliar, sem interpretação como invariante topológico ou lei probabilística.