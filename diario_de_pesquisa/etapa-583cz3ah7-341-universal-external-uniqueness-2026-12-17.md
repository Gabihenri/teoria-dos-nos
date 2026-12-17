# Etapa 583-CZ.3-AH.7.341 — unicidade universal da parte externa e testemunhas privadas

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\` — branch \`main\`  
**Base:** AH.7.338, AH.7.339 e AH.7.340.

## 1. Teorema

Fixem-se:
- o conjunto interno de índices \(I\);
- o alvo \(Z\);
- a união interna \(U_I=\bigcup_{i\in I}B_i\);
- o resíduo \(D=Z\setminus U_I\);
- os índices externos admissíveis \(A_Z=\{j\notin I:B_j\subseteq Z\}\);
- uma parte externa designada \(J\subseteq A_Z\), que cobre D.

Então são equivalentes:

1. **Unicidade universal:** toda representação \(L\cup J'\) de Z, com \(L\subseteq I\) e \(J'\subseteq I^c\), tem \(J'=J\).
2. **Cobertura externa única:** a única cobertura de D por subconjuntos de \(A_Z\) é J:
   \[
   \mathcal C(D)=\{J\}.
   \]
3. **Condição estrutural e testemunhas privadas:**
   \[
   A_Z=J
   \]
   e, para cada \(j\in J\), existe
   \[
   x_j\in D\cap B_j,\qquad
   x_j\notin B_k\quad\forall k\in A_Z\setminus\{j\}.
   \]

Na condição 3, como \(A_Z=J\), cada elemento testemunha pertence a exatamente um dos geradores externos admissíveis.

## 2. Demonstração

### (1) implica (2)

Se \(J'\subseteq A_Z\) cobre D, então:
\[
U_I\cup\bigcup_{j\in J'}B_j=Z.
\]
Logo \(I\cup J'\) é uma representação de Z. Pela unicidade universal, \(J'=J\). Portanto \(\mathcal C(D)=\{J\}\).

### (2) implica (1)

Se \(L\cup J'\) representa Z, nenhum gerador de \(J'\) pode conter elemento fora de Z; assim \(J'\subseteq A_Z\). Como \(U_L\subseteq U_I\), a igualdade da representação implica \(D\subseteq\bigcup_{j\in J'}B_j\). Portanto \(J'\in\mathcal C(D)\), e a hipótese força \(J'=J\).

### (2) equivale a (3)

Se \(\mathcal C(D)=\{J\}\), qualquer \(k\in A_Z\setminus J\) produziria outra cobertura \(J\cup\{k\}\). Logo \(A_Z=J\). Além disso, J é inclusion-minimal; pelo critério AH.7.339, cada \(j\in J\) tem testemunha privada residual.

Reciprocamente, se \(A_Z=J\) e cada j tem testemunha privada, toda cobertura precisa conter cada índice j. Como J cobre D, J é a única cobertura.

A prova também mostra que a unicidade universal é mais forte que a unicidade da cobertura inclusion-minimal: ela exclui geradores admissíveis redundantes fora de J.

## 3. Hierarquia lógica esclarecida

- **AH.7.339:** J é a única cobertura inclusion-minimal iff cada j∈J possui testemunha privada contra todos os outros admissíveis. Isso ainda permite coberturas maiores por adição de geradores redundantes.
- **AH.7.341:** unicidade de toda parte externa iff, além das testemunhas privadas, não existem geradores admissíveis fora de J (\(A_Z=J\)).
- A unicidade da fatia externa na fibra superior completa, quando entendida como enumeração de todas as partes externas que junto com I cobrem Z, é exatamente a condição \(\mathcal C(D)=\{J\}\), não uma hipótese mais fraca.
- **AH.7.340:** mostra que fibra inferior dupla e essencialidade não fornecem essa unicidade.

## 4. Auditoria dos exemplos

- AH.7.335: \(D=\{7,8,9\}\); os dois geradores admissíveis externos são exatamente B5 e B6. As testemunhas privadas são 8 para B5 e 9 para B6.
- AH.7.322: \(D=\{5,7\}\); os admissíveis são B4 e B6, com testemunhas privadas 7 e 5.
- Exemplo AH.7.339 com gerador redundante: J continua sendo a única cobertura minimal e tem testemunhas privadas, mas \(A_Z\neq J\); J e J acrescido do gerador redundante são coberturas distintas.
- AH.7.340: aparece uma cobertura minimal alternativa, e os geradores designados perdem testemunhas privadas.

## 5. Verificação computacional

O verificador enumera todos os resíduos não vazios e todas as famílias ordenadas de três subconjuntos em universo residual de três elementos, juntamente com todas as escolhas de J. Para cada caso em que J cobre D, compara:
- unicidade de todas as coberturas;
- igualdade \(A_Z=J\);
- existência de testemunha privada para cada índice designado.

A enumeração finita é uma auditoria independente do código. A prova geral é a demonstração por inclusão e minimalidade acima.

## 6. Arquivos

- \`scripts/verify_stage583cz3ah7_341_universal_external_uniqueness.py\`
- \`scripts/tests/test_stage583cz3ah7_341_universal_external_uniqueness.py\`
- \`.github/workflows/verify-stage583cz3ah7-341.yml\`

## 7. Limites

O teorema é uma caracterização geral de cobertura finita para o resíduo D. Não demonstra, por si só, que toda família geométrica admissível satisfaça \(A_Z=J\). Essa propriedade deve ser verificada ou derivada das hipóteses específicas do problema.


## 7. Homologação CI

A execução [50039176648](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50039176648) concluiu com sucesso. O verificador de caracterização exata e os quatro testes passaram. A enumeração exaustiva cobriu todas as famílias ordenadas de três conjuntos no universo residual de três elementos, todos os resíduos não vazios e todas as escolhas de parte externa designada que efetivamente cobrem o resíduo.

**AH.7.341 homologada pela CI.** A CI valida a implementação e os casos finitos enumerados; a equivalência geral é sustentada pela demonstração matemática das seções 1–2.
