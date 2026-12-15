# Etapa 385 — Teste de obstrução por conjugação em grau 4 — 15/12/2026

## Pergunta

As discrepâncias de grau 4 da etapa 384 poderiam ser eliminadas conjugando individualmente cada relator candidato inverso, mantendo fixa a identificação dos geradores?

## Fórmula

Se \(w\) tem expansão logarítmica iniciando em grau 3,
\[
\log(w)=L_3+L_4+O(5),
\]
e \(g\) é um conjugador, então
\[
\log(gwg^{-1})
=e^{\operatorname{ad}(\log g)}\log(w)
=L_3+L_4+[a_1,L_3]+O(5),
\]
onde \(a_1\) é a parte de grau 1 de \(\log g\). Os termos de grau 2 ou superior do conjugador só afetam graus a partir de 5. Portanto, a variação possível em grau 4 está contida no espaço
\[
\operatorname{span}_{\mathbb Q}\{[X_1,L_3],[X_2,L_3],[X_3,L_3]\}.
\]

## Cálculo exato

Usei as classes iniciais de grau 3 da etapa 383 e as discrepâncias de grau 4 da etapa 384. Recalculei os três vetores de conjugação na base de Lyndon de grau 4 e comparei os postos das matrizes, com aritmética racional exata.

| Par | Posto do espaço de deslocamentos | Posto após incluir a discrepância |
|---|---:|---:|
| \(R_1\), \(r_1^{-1}\) | 3 | 4 |
| \(R_2\), \(r_2^{-1}\) | 3 | 4 |
| \(R_3\), \(r_3^{-1}\) | 3 | 4 |

Em todos os três casos, a discrepância está fora do espaço de deslocamentos possíveis por conjugação individual.

## Conclusão

Nenhuma das três diferenças de grau 4 pode ser eliminada simplesmente conjugando o relator candidato inverso correspondente, mantendo fixa a marcação dos geradores.

Isso é mais restrito que uma equivalência de apresentações. O teste não exclui multiplicar relatores por conjugados de outros relatores, substituir o conjunto normal gerador, mudar os geradores por Nielsen, aplicar movimentos de Andrews–Curtis ou usar outras transformações que preservem o fecho normal. Não prova desigualdade dos fechos normais nem dos grupos apresentados.

## Reprodutibilidade

O verificador reconstrói as bases de Lyndon, calcula os colchetes \([X_j,L_3]\), converte tudo para coordenadas racionais e exige posto 3 para o espaço de conjugação e posto 4 após acrescentar a discrepância. O certificado é comparado integralmente pelo script.
