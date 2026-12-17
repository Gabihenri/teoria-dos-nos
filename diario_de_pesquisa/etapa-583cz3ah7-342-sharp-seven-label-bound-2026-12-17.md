# Etapa 583-CZ.3-AH.7.342 — limite de sete rótulos permanece ótimo sob unicidade externa universal

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\` — branch \`main\`  
**Base:** AH.7.335, AH.7.339, AH.7.340 e AH.7.341.

## 1. Pergunta

A combinação de fibra inferior com dois representantes, unicidade universal da parte externa e conectividade do grafo essencial força um limite de rótulos menor que sete?

**Resposta:** não. A testemunha AH.7.335 já satisfaz simultaneamente todas essas condições e realiza os sete rótulos não vazios.

## 2. Limite geral

Se \(R(K)\) é um rótulo residual associado ao gerador redundante \(B_i\), a identidade de transição (AH.7.325) dá:
\[
R(K)=Z\setminus\bigcup_{r\in(K\setminus\{i\})\cup J}B_r.
\]
Pela essencialidade de i, \(R(K)\neq\varnothing\); e, pela definição, \(R(K)\subseteq B_i\). Portanto:
\[
\mathcal M\subseteq\mathcal P(B_i)\setminus\{\varnothing\},
\qquad
\boxed{|\mathcal M|\le 2^{|B_i|}-1}.
\]
Para \(|B_i|=3\), o limite é sete.

## 3. Atingimento simultâneo das hipóteses

Reauditamos a família AH.7.335:
\[
(9,18,36,7,216,360,512,513,514,516)
\]
em máscaras no universo de dez elementos.

- União inferior \(Y=\{1,2,3,4,5,6\}\), fibra exata \(\{7,15\}\).
- União superior \(Z=\{1,\ldots,9\}\), fibra exata \(\{55,\ldots,63\}\).
- Índices internos \(I=\{1,2,3,4\}\); resíduo externo \(D=\{7,8,9\}\).
- Os únicos geradores externos admissíveis contidos em Z são B5 e B6; portanto \(A_Z=J=\{B_5,B_6\}\).
- Testemunhas privadas: 8 pertence ao resíduo e a B5, mas não a B6; 9 pertence ao resíduo e a B6, mas não a B5.
- Coberturas internas para J: nove; essenciais: sete.
- Grafo essencial conexo.
- Os sete rótulos são todos os subconjuntos não vazios de \(B_4=\{1,2,3\}\).
- Grafo de sobreposição dos dez geradores conexo; existe par com interseção de pelo menos dois elementos.

Assim, a unicidade universal da parte externa, a fibra inferior dupla e a conectividade essencial coexistem com sete rótulos.

## 4. Conclusão

O limite:
\[
\boxed{|\mathcal M|\le 2^{|B_i|}-1}
\]
continua ótimo sob as hipóteses combinadas investigadas. Não há redução para seis ou menos sem acrescentar alguma condição independente.

O resultado é um certificado de sharpness: limite geral mais testemunha que o atinge. Não é uma classificação de todas as famílias admissíveis.

## 5. Arquivos

- \`scripts/verify_stage583cz3ah7_342_sharp_seven_label_bound.py\`
- \`scripts/tests/test_stage583cz3ah7_342_sharp_seven_label_bound.py\`
- \`.github/workflows/verify-stage583cz3ah7-342.yml\`

O verificador reenumera as fibras completas de 1024 subconjuntos, as partes externas admissíveis, as coberturas internas, os vértices essenciais e os rótulos.

## 6. Limite e próximo problema

A estrutura atual não reduz o máximo. O próximo passo útil é identificar hipóteses geométricas ou combinatórias independentes que excluam a realização simultânea de todos os subconjuntos não vazios de \(B_i\), sem simplesmente impor um limite de cardinalidade.


## 7. Homologação CI

A execução [50039437284](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50039437284) concluiu com sucesso. O verificador reenumerou as 1024 partes da família e confirmou a fibra inferior, a fibra superior, a totalidade dos geradores externos admissíveis, as testemunhas privadas, os sete vértices essenciais, a conectividade e a realização dos sete rótulos. Os quatro testes passaram.

**AH.7.342 homologada pela CI.** A conclusão de sharpness decorre da cota geral e da testemunha explícita AH.7.335; a CI certifica a instância e as verificações implementadas.
