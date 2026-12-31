# Etapa 583-CZ.3-AH.7.425 — unidades ciclotômicas adicionais do bloco B e persistência do índice dois

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Escopo

Retomamos a dicotomia da etapa AH.7.424. A imagem explícita já contém um subgrupo de ordem 80 em
\[
K_1(C_0)\cong\mathbb F_3^\times\times\mathbb F_{81}^\times,
\]
cujo índice é 2. Procuramos unidades adicionais de B que possam produzir o elemento que falta. Não repetimos a prova de que \(1+t\) é unidade nem o cálculo de sua ordem.

## 2. Família de unidades ciclotômicas

Para \(k\) ímpar, defina
\[
v_k(t)=\frac{1+t^k}{1+t}
=1-t+t^2-\cdots-t^{k-1}.
\]
Consideramos \(k=7,11,13,17,19,23,29\), todos coprimos a 15. Para cada um desses valores, a redução algébrica exata fornece
\[
\operatorname{Res}(v_k,\Phi_3\Phi_{15})=1.
\]
Logo \(v_k\) é unidade em \(B=\mathbb Z[t]/(\Phi_3\Phi_{15})\), por Bézout em \(\mathbb Z[t]\). Os resultantes foram calculados exatamente, não numericamente.

## 3. Reduções no fator \(\mathbb F_{81}\)

No fator não trivial de \(C_0\), \(t\mapsto x\), com
\[
\mathbb F_{81}=\mathbb F_3[x]/(x^4+x^3+x^2+x+1).
\]
Pondo \(y=1+x\), a etapa AH.7.424 estabeleceu \(\operatorname{ord}(y)=40\). As reduções dos novos elementos são potências de y:

| \(k\) | \(v_k(x)\) | Expoente \(e\), com \(v_k(x)=y^e\) |
|---:|---|---:|
| 7 | \(x^3-x-1\) | 26 |
| 11 | \(1\) | 0 |
| 13 | \(x^2-x+1\) | 2 |
| 17 | \(x^3-x-1\) | 26 |
| 19 | \(-x^3-x^2-x-1\) | 8 |
| 23 | \(x^2-x+1\) | 2 |
| 29 | \(-x^3-x^2-x-1\) | 8 |

As igualdades foram verificadas no quociente polinomial, reduzindo potências módulo \(\Phi_5(x)\). Portanto, todas essas unidades reduzem para o subgrupo
\[
\langle y\rangle\leq\mathbb F_{81}^\times,
\qquad |\langle y\rangle|=40.
\]
Elas não acrescentam o elemento da outra classe lateral de \(\mathbb F_{81}^\times/\langle y\rangle\).

## 4. Consequência e limite lógico

A família testada não aumenta o subgrupo de ordem 80 já obtido na etapa AH.7.424. Assim, com estas unidades, permanece apenas o limite
\[
|\operatorname{im}\partial|\mid2.
\]
Este resultado **não** prova que a imagem de \(\Delta\) tenha índice 2: ainda podem existir unidades ou classes de \(K_1(B)\) não incluídas na família examinada. Tampouco prova que a fronteira seja não trivial.

## 5. Classificação

**Demonstrado:** os sete \(v_k\) listados são unidades de B e suas reduções pertencem a \(\langle1+x\rangle\), de ordem 40.

**Não demonstrado:** que essas unidades gerem \(B^\times\), que toda a imagem de \(K_1(B)\) esteja contida no subgrupo de ordem 80, ou que a fronteira tenha ordem 2. A determinação de \(SK_1(B)\), se relevante, também não foi feita.

A aritmética finita e os resultantes foram verificados exatamente nesta investigação. Não foi executado script do repositório nem CI remota nesta etapa.

## 6. Próxima lacuna

Em vez de ampliar indefinidamente uma lista de unidades, o próximo passo deve controlar teoricamente a imagem de \(K_1(B)\): decompor a questão nas componentes \(\mathbb Z[\zeta_3]\) e \(\mathbb Z[\zeta_{15}]\), estudar a redução ao anel de colagem \(\mathbb F_{25}\), e separar a contribuição de unidades da possível contribuição de \(SK_1\). Só uma inclusão demonstrada para a imagem completa permitirá decidir a dicotomia.
