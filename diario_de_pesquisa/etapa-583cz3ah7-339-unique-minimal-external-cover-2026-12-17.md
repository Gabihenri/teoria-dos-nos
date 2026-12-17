# Etapa 583-CZ.3-AH.7.339 — unicidade de cobertura total e cobertura mínima

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\` — branch \`main\`  
**Base:** AH.7.322, AH.7.335 e AH.7.338.

## 1. Correção conceitual importante

Na AH.7.338, a família \(\mathcal C(D)\) foi definida como o conjunto de **todas** as coberturas residuais:
\[
\mathcal C(D)=\{J'\subseteq A_Z:D\subseteq\bigcup_{j\in J'}B_j\}.
\]
Essa definição inclui coberturas redundantes e todos os seus superconjuntos admissíveis. Portanto, se \(J\in\mathcal C(D)\) e existe \(k\in A_Z\setminus J\), então:
\[
J\cup\{k\}\in\mathcal C(D),\qquad J\cup\{k\}\ne J.
\]
Consequentemente:
\[
\boxed{\mathcal C(D)=\{J\}\iff A_Z=J\ \text{e}\ J\ \text{cobre}\ D.}
\]
Assim, a unicidade literal de todas as coberturas exige que não haja nenhum outro gerador externo admissível. A AH.338 estava correta como equivalência, mas a leitura de que bastava cada elemento de \(J\) ser necessário era incompleta para a família de todas as coberturas.

## 2. Noção mais informativa: cobertura mínima

Defina \(\mathcal C_{\min}(D)\) como a família de coberturas inclusion-minimais de \(D\) por geradores externos admissíveis.

**Teorema (testemunhas privadas).** Suponha que \(J\) cubra \(D\). Então \(J\) é a única cobertura inclusion-minimal se, e somente se, para cada \(j\in J\) existe:
\[
x_j\in D\cap B_j
\quad\text{tal que}\quad
x_j\notin B_k\quad\text{para todo }k\in A_Z\setminus\{j\}.
\]
Em palavras: cada gerador designado precisa possuir um elemento residual privado, não coberto por nenhum outro gerador externo admissível.

**Prova.**

(\(\Leftarrow\)) Se cada \(j\in J\) possui \(x_j\) privado, toda cobertura de \(D\) precisa conter cada \(j\). Logo toda cobertura contém \(J\). Como \(J\) já cobre \(D\), é a única cobertura inclusion-minimal.

(\(\Rightarrow\)) Suponha que \(J\) seja a única cobertura inclusion-minimal. Fixe \(j\in J\) e defina:
\[
P_j=D\setminus\bigcup_{k\in J\setminus\{j\}}B_k.
\]
Como \(J\) é minimal, \(P_j\ne\varnothing\), e \(P_j\subseteq B_j\). Se todo elemento de \(P_j\) fosse coberto por algum gerador admissível diferente de \(j\), a união de todos os geradores admissíveis exceto \(j\), junto com \(J\setminus\{j\}\), cobriria \(D\). Essa cobertura teria uma subcobertura inclusion-minimal que não contém \(j\), contradizendo a unicidade de \(J\). Portanto existe \(x_j\in P_j\) não coberto por nenhum outro gerador admissível. QED.

## 3. Exemplos e contraexemplos

- Nas incidências residuais de AH.7.335, \(D=\{7,8,9\}\), e os dois geradores externos designados possuem testemunhas privadas: \(8\) para B5 e \(9\) para B6.
- Nas incidências residuais de AH.7.322, \(D=\{5,7\}\), com testemunhas privadas \(7\) para B4 e \(5\) para B6.
- Exemplo sintético com gerador externo redundante: a cobertura designada continua sendo a única mínima, mas deixa de ser a única cobertura total, pois pode-se acrescentar o gerador redundante.
- Outro exemplo sintético admite uma cobertura mínima alternativa; nele, falha a condição de testemunha privada.

## 4. Enumeração exata

O verificador enumera todas as famílias de três geradores sobre um universo residual de três elementos, todos os resíduos não vazios e todas as escolhas de cobertura designada. Em cada caso em que a cobertura designada cobre o resíduo, compara:
1. unicidade da cobertura inclusion-minimal;
2. existência de testemunhas privadas para todos os geradores designados.

As duas condições coincidem em toda a enumeração. Os testes também verificam AH.7.322, AH.7.335 e os dois exemplos sintéticos.

A verificação finita valida a implementação e a classificação exaustiva no universo de três elementos. A prova do teorema acima é combinatória e independente da enumeração.

## 5. Consequência para a pesquisa

A AH.7.338 deve ser lida com a distinção:
- **fibra saturada por uma única parte externa em todas as representações:** exige \(A_Z=J\) e cobertura de \(D\);
- **uma única parte externa minimal:** pode admitir geradores externos adicionais redundantes, desde que cada gerador de \(J\) tenha testemunha residual privada.

A segunda noção é mais flexível e provavelmente mais útil para estudar famílias gerais. As testemunhas AH.7.322 e AH.7.335 satisfazem a condição forte e também a condição de testemunhas privadas.

## 6. Arquivos e CI

- \`scripts/verify_stage583cz3ah7_339_unique_minimal_external_cover.py\`
- \`scripts/tests/test_stage583cz3ah7_339_unique_minimal_external_cover.py\`
- \`.github/workflows/verify-stage583cz3ah7-339.yml\`

A CI verifica a caracterização por enumeração exata em três elementos e os exemplos de controle. Não se afirma que toda família admissível do problema satisfaça unicidade de cobertura mínima.


## 7. Homologação CI

A execução [50038487040](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50038487040) concluiu com sucesso. O passo de verificação exata e os quatro testes automatizados passaram.

**AH.7.339 homologada pela CI.** A homologação cobre a implementação, os exemplos e a enumeração exaustiva de três elementos. O teorema geral é sustentado pela demonstração combinatória da seção 2; a CI não substitui essa prova.

A pendência de CI da AH.7.338 permanece separada: a AH.7.339 não deve ser interpretada como reexecução retroativa daquela workflow.
