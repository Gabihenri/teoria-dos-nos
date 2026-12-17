# Etapa 583-CZ.3-AH.7.340 — contraexemplo: fibra inferior dupla sem testemunhas privadas

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\` — branch \`main\`  
**Base:** AH.7.335, AH.7.338 e AH.7.339.

## 1. Pergunta

A fibra inferior com exatamente dois representantes, combinada com a essencialidade dos vértices internos, força testemunhas residuais privadas para a cobertura externa mínima designada?

**Resposta:** não. Construímos um contraexemplo exato com dez geradores em universo de dez elementos.

## 2. Construção

Partimos da família AH.7.335 e alteramos somente:
\[
B_7=\{10\}\quad\longrightarrow\quad B_7'=\{7,8,9\}.
\]
Os demais geradores permanecem:
\[
\begin{aligned}
&B_1=\{1,4\},\ B_2=\{2,5\},\ B_3=\{3,6\},\\
&B_4=\{1,2,3\},\ B_5=\{4,5,7,8\},\\
&B_6=\{4,6,7,9\},\ B_7'=\{7,8,9\},\\
&B_8=\{1,10\},\ B_9=\{2,10\},\ B_{10}=\{3,10\}.
\end{aligned}
\]

Máscaras:
\[
(9,18,36,7,216,360,448,513,514,516).
\]

## 3. Fibra inferior e essencialidade preservadas

A união inferior continua:
\[
Y=\{1,2,3,4,5,6\},\qquad \Phi^{-1}(Y)=\{7,15\}.
\]
A alteração não cria novos representantes de \(Y\), pois \(B_7'\) não é subconjunto de \(Y\), e os geradores B8–B10 contêm o elemento 10.

Mantendo a fatia designada \(J=\{B_5,B_6\}\), os conjuntos internos que cobrem \(Z=\{1,\ldots,9\}\) são exatamente as máscaras:
\[
\mathcal K_J=\{7,8,9,10,11,12,13,14,15\}.
\]
Os sete vértices essenciais continuam:
\[
\mathcal E_J=\{8,9,10,11,12,13,14\}.
\]
Seu grafo é conexo e os sete rótulos residuais distintos são:
\[
\{1,2,3\},\{2,3\},\{1,3\},\{3\},
\{1,2\},\{2\},\{1\}.
\]
O grafo de sobreposição dos dez geradores também permanece conexo, e a interseção máxima de um par continua sendo pelo menos dois elementos.

## 4. Falha das testemunhas privadas

A união interna é \(U_I=\{1,\ldots,6\}\), logo:
\[
D=Z\setminus U_I=\{7,8,9\}.
\]
Os geradores externos admissíveis, isto é, contidos em \(Z\), são:
\[
B_5=\{4,5,7,8\},\quad
B_6=\{4,6,7,9\},\quad
B_7'=\{7,8,9\}.
\]
Em relação ao resíduo D, suas incidências são:
\[
B_5\cap D=\{7,8\},\quad
B_6\cap D=\{7,9\},\quad
B_7'\cap D=\{7,8,9\}.
\]

As coberturas inclusion-minimais do resíduo são exatamente:
\[
\boxed{\{B_5,B_6\}\quad\text{e}\quad\{B_7'\}.}
\]
Assim, a cobertura designada \(J=\{B_5,B_6\}\) não é única minimal. Além disso, B5 não possui elemento residual privado, pois 8 também pertence a B7'; B6 não possui elemento privado, pois 9 também pertence a B7'. O elemento 7 é compartilhado por todos.

## 5. Conclusão lógica

A implicação investigada é falsa:
\[
\text{fibra inferior dupla + vértices essenciais}
\centernot\implies
\text{testemunhas privadas externas}.
\]

O contraexemplo preserva também:
- dez geradores em universo de dez elementos;
- sete rótulos residuais distintos;
- conectividade do grafo essencial;
- conectividade do grafo de sobreposição dos geradores;
- uma interseção de pelo menos dois elementos entre algum par.

O que ele **não** preserva é a unicidade da fatia externa da AH.7.335: agora a fibra superior admite a parte externa alternativa \(\{B_7'\}\). Isso identifica a hipótese adicional relevante: unicidade da parte externa (ou, mais fraco, unicidade da cobertura externa inclusion-minimal) não decorre da fibra inferior dupla nem da essencialidade interna; precisa ser imposta ou demonstrada separadamente.

## 6. Arquivos e CI

- \`scripts/verify_stage583cz3ah7_340_lower_fibre_private_witness_counterexample.py\`
- \`scripts/tests/test_stage583cz3ah7_340_lower_fibre_private_witness_counterexample.py\`
- \`.github/workflows/verify-stage583cz3ah7-340.yml\`

A CI confere as fibras por enumeração exata, os sete vértices e rótulos essenciais, a conectividade e as duas coberturas externas minimais. A conclusão é um contraexemplo matemático concreto, não uma conjectura.


## 7. Homologação CI

A execução [50038872062](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50038872062) concluiu com sucesso. O verificador exato e os quatro testes passaram, incluindo a enumeração integral das fibras inferior e superior relevante, a classificação das coberturas residuais minimais, os sete rótulos essenciais e a conectividade.

**AH.7.340 homologada pela CI.** A homologação certifica a instância concreta e as verificações codificadas. A refutação da implicação geral decorre da construção explícita descrita nas seções 2–5.
