# Etapa 583-CZ.3-AH.7.489 — função geradora bivariada das fronteiras

**Data:** 17/12/2026  
**Frente:** Teoria dos Nós  
**Branch:** \`main\`

## Pergunta

A simetria estrutural \(X\leftrightarrow Y\) sob reversão pode ser expressa como identidade exata para a distribuição conjunta completa das duas contagens de fronteira?

## Resultado matemático

Para cada classe de incidência \(s\), defina
\[
F_s(z,w)=\sum_{x\in s}z^{X(x)}w^{Y(x)}.
\]
A bijeção reversa da AH.488 transforma cada par \((X,Y)\) em \((Y,X)\). Logo, para a classe reversa \(s^*\):
\[
F_{s^*}(z,w)=F_s(w,z).
\]
Nas classes auto-reversas, \(F_s(z,w)=F_s(w,z)\).

A identidade codifica a distribuição conjunta finita completa dos pares de fronteira e, por derivação, todos os momentos mistos. A especialização \(F_s(t,t^{-1})\) recupera a função geradora de Laurent da diferença \(X-Y\).

## Auditoria computacional

O verificador acumula a frequência exata de cada par inteiro \((X,Y)\) em cada classe, transpõe os pares e compara os histogramas bivariados completos das classes reversas. Espera-se confirmar 828.696 trocas válidas, oito classes, quatro classes auto-reversas e dois pares reversos.

## Artefatos

- Proposição: \`fundamentals/proposition-bivariate-boundary-generating-function.md\`
- Verificador: \`scripts/verify_stage583cz3ah7_489_bivariate_boundary_generating_function.py\`
- Testes: \`scripts/tests/test_stage583cz3ah7_489_bivariate_boundary_generating_function.py\`
- Workflow: \`.github/workflows/verify-stage583cz3ah7-489.yml\`

## Estado

Pendente de CI, inspeção do artefato e testes unitários.

## Escopo

Funções geradoras finitas das trocas de árvores geradoras no grafo auxiliar. Não são invariantes de nó ou enlace nem distribuições probabilísticas.
