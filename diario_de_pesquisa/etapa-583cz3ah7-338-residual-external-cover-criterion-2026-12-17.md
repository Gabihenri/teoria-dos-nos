# Etapa 583-CZ.3-AH.7.338 — critério de cobertura residual externa

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\` — branch \`main\`  
**Base:** AH.7.322, AH.7.335, AH.7.336 e AH.7.337.

## 1. Pergunta

Quais condições forçam toda representação da união superior \(Z\) a usar a mesma parte externa \(J\), independentemente da parte interna \(L\subseteq I\)?

## 2. Critério exato

Fixe os índices internos \(I\), uma fatia externa designada \(J\subseteq O=I^c\), e suponha:
\[
Z=\bigcup_{i\in I\cup J}B_i.
\]
Escreva:
\[
U_I=\bigcup_{i\in I}B_i,\qquad
D=Z\setminus U_I.
\]
Defina o conjunto de índices externos admissíveis:
\[
A_Z=\{j\in O:B_j\subseteq Z\}.
\]
Considere a família de coberturas residuais externas:
\[
\mathcal C(D)=
\left\{J'\subseteq A_Z:
D\subseteq\bigcup_{j\in J'}B_j\right\}.
\]

**Teorema (critério de saturação externa).** Sob a hipótese \(Z=\bigcup_{i\in I\cup J}B_i\), são equivalentes:

1. Toda representação \(S\subseteq I\cup O\) com \(\bigcup_{s\in S}B_s=Z\) satisfaz \(S\cap O=J\).
2. \(\mathcal C(D)=\{J\}\).

**Prova.**

(1 ⇒ 2) Como \(Z=\bigcup_{i\in I\cup J}B_i\), temos \(J\in\mathcal C(D)\). Seja \(J'\in\mathcal C(D)\). Cada gerador de \(J'\) está contido em \(Z\), e \(J'\) cobre \(D=Z\setminus U_I\). Como \(U_I\subseteq Z\), segue que:
\[
\bigcup_{i\in I\cup J'}B_i=Z.
\]
Pela hipótese (1), a parte externa dessa representação tem de ser \(J\); portanto \(J'=J\). Logo \(\mathcal C(D)=\{J\}\).

(2 ⇒ 1) Seja \(S=L\cup J'\) uma representação de \(Z\), com \(L\subseteq I\), \(J'\subseteq O\). Como a união de seus geradores é exatamente \(Z\), cada \(B_j\), \(j\in J'\), está contido em \(Z\); logo \(J'\subseteq A_Z\). Além disso, os elementos de \(D=Z\setminus U_I\) não pertencem a \(U_I\), portanto não podem ser cobertos pelos geradores de \(L\). Assim:
\[
D\subseteq\bigcup_{j\in J'}B_j.
\]
Logo \(J'\in\mathcal C(D)\), e pela unicidade \(J'=J\). QED.

O critério é necessário e suficiente. Ele reduz a saturação da fibra à unicidade de uma cobertura do resíduo \(D\) pelos geradores externos que não ultrapassam \(Z\).

## 3. Verificação nas famílias já construídas

### AH.7.335

\[
U_I=63=\{1,2,3,4,5,6\},\qquad
D=448=\{7,8,9\}.
\]
Os únicos geradores externos contidos em \(Z\) são os índices zero-based 4 e 5 (B5 e B6). Ambos são necessários para cobrir \(D\), portanto:
\[
\mathcal C(D)=\{48\}=\{J\}.
\]
A fibra superior tem nove representantes, todos com a parte externa \(J\).

### AH.7.322

\[
U_I=942=\{2,3,4,6,8,9,10\},\qquad
D=80=\{5,7\}.
\]
Os únicos geradores externos contidos em \(Z\) são os índices zero-based 3 e 5 (B4 e B6). Ambos são necessários:
\[
\mathcal C(D)=\{40\}=\{J\}.
\]
A fibra superior tem dez representantes, todos com a parte externa \(J\).

### Classe local AH.7.336

O critério foi testado em todas as 26 famílias sobreviventes da enumeração de 36.051 mutações. As 26 têm cobertura residual externa única e a parte externa de todos os representantes da fibra é a fatia designada \(J=48\).

## 4. Consequência conceitual

A unicidade da fatia externa não precisa ser postulada separadamente para cada cobertura interna. Basta demonstrar que o resíduo \(D=Z\setminus U_I\) tem uma única cobertura pelos geradores externos contidos em \(Z\).

Isso fornece uma rota combinatória concreta para provar a identidade:
\[
\Phi^{-1}(Z)=\{L\cup J:L\in\mathcal K_J\}.
\]

A AH.7.322 é um controle particularmente útil: a mesma condição aparece numa fibra de tamanho dez, enquanto AH.7.335 a realiza numa fibra de tamanho nove. Portanto, o critério não força cardinalidade nove nem impõe, por si só, um número específico de rótulos residuais.

## 5. Limites

O teorema é geral para famílias finitas de conjuntos e prova a equivalência indicada. As verificações nas testemunhas não demonstram que toda família admissível da pesquisa satisfaça a condição de cobertura residual única. O próximo problema é caracterizar quando a estrutura de fibras inferiores, essenciais e rótulos implica essa unicidade — ou produzir contraexemplo admissível.

## 6. Arquivos e verificação

- \`scripts/verify_stage583cz3ah7_338_residual_external_cover_criterion.py\`
- \`scripts/tests/test_stage583cz3ah7_338_residual_external_cover_criterion.py\`
- \`.github/workflows/verify-stage583cz3ah7-338.yml\`

A verificação local independente reproduziu:
- AH.7.322: resíduo 80, única cobertura externa 40, fibra de tamanho 10;
- AH.7.335: resíduo 448, única cobertura externa 48, fibra de tamanho 9;
- classe AH.7.336: 36.051 famílias examinadas, 26 sobreviventes; as 26 satisfazem a unicidade e têm fibra de tamanho 9;
- caso sintético não único: duas coberturas residuais, detectadas corretamente.

## 7. Auditoria CI

A primeira execução CI \`50037841126\` falhou antes dos testes porque o verificador tratou o retorno-resumo de \`enumerate_class()\` da AH.337 como se fosse uma tupla de sobreviventes. A interface foi corrigida e a enumeração local independente confirmou os resultados acima. Foi também acrescentado um caso sintético com duas coberturas residuais para testar a detecção da não unicidade.

**Estado de homologação:** a CI corrigida ainda não apareceu associada aos commits subsequentes. Portanto, AH.7.338 está matematicamente formulada e verificada localmente, mas permanece pendente de homologação CI. A falha inicial não deve ser ocultada nem classificada como sucesso.
