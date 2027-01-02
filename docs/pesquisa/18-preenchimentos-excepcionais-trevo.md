# Preenchimentos excepcionais do trevo: cirurgias lens e soma conexa

## 1. Convenção de inclinação

Trabalhamos com o exterior do trevo positivo \(T(2,3)\), meridiano-longitude preferida \((\mu,\lambda)\) e inclinação primitiva
\[
\alpha=P\mu+Q\lambda,\qquad \gcd(P,Q)=1.
\]
A distância à fibra regular \(6\mu+\lambda\) é
\[
\Delta=|P-6Q|.
\]
Esta convenção corresponde à cirurgia usual \(P/Q\). A condição \(Q=0\) descreve cirurgia integral; as fórmulas de Moser também abrangem o caso racional \(Q\ne0\).

## 2. Critério lens de Moser

O teorema de Moser para nós toroidais, na convenção meridiano-longitude acima, afirma que se
\[
|P-6Q|=1,
\]
o preenchimento é um espaço lens. Para \(T(r,s)\), a expressão do parâmetro lens depende da convenção de orientação e da escolha dos dois ciclos do toro suporte. Na convenção usual citada em fontes posteriores, a fórmula é
\[
L(P,Qs^2).
\]
Para o trevo, \(r=2,s=3\), isso dá
\[
\boxed{X(P/Q)\cong L(P,9Q)}
\]
até as convenções de orientação explicitadas na referência. A notação \(L(P,k)\) requer \(|P|>0\); quando \(|P|=1\), o espaço lens é \(S^3\).

A condição \(|P-6Q|=1\) é o critério que elimina a terceira fibra excepcional: a base deixa de ter três multiplicidades não triviais e o preenchimento é lens.

## 3. Caso paralelo à fibra

Se
\[
P-6Q=0,
\]
a inclinação é paralela à fibra regular. Como \(\gcd(P,Q)=1\), temos \((P,Q)=(6,1)\) ou \((-6,-1)\), representando a mesma inclinação não orientada. O resultado clássico de Moser é uma soma conexa:
\[
\boxed{X(6/1)\cong L(2,3)\#L(3,2).}
\]
Como \(L(2,3)\cong L(2,1)\cong\mathbb{RP}^3\) e \(L(3,2)\cong L(3,1)\) até orientação, esse caso não é lens: é redutível e tem grupo fundamental um produto livre não trivial.

## 4. Grupo fundamental após cirurgia

Do capítulo 16,
\[
\lambda=\mu^{-6}z,\qquad z=(xy)^3=a^2=b^3,
\]
com \(\mu=x=b^{-1}a\). A cirurgia acrescenta a relação
\[
\mu^P\lambda^Q=1.
\]
Como \(z\) é central, a relação pode ser escrita
\[
\mu^{P-6Q}z^Q=1.
\]
Logo uma apresentação para o grupo fundamental do preenchimento é
\[
\boxed{
\pi_1(X(P/Q))=
\langle a,b\mid a^2=b^3, (b^{-1}a)^{P-6Q}(a^2)^Q=1\rangle.
}
\]
Esta apresentação é uma consequência algébrica da apresentação do grupo e da classe periférica fixada. Ela não determina sozinha a identificação homeomorfa do espaço lens.

## 5. Abelianização e primeira homologia

A abelianização de um preenchimento \(P/Q\) de um nó em \(S^3\) é
\[
H_1(X(P/Q);\mathbb Z)\cong
\begin{cases}
\mathbb Z/|P|\mathbb Z,&P\ne0,\\
\mathbb Z,&P=0.
\end{cases}
\]
A fórmula pode ser vista diretamente: \(H_1(X)\cong\mathbb Z\) é gerado por \(\mu\), a longitude é nula em homologia e a relação de preenchimento impõe \(P[\mu]=0\).

No caso lens \(|P|=1\), a homologia é trivial, consistente com \(S^3\). Para \(|P|>1\), o grupo fundamental lens é cíclico de ordem \(|P|\), e sua abelianização coincide com \(H_1\).

## 6. Exemplos

| Inclinação \(P/Q\) | \(\Delta=|P-6Q|\) | Resultado |
|---:|---:|---|
| \(5/1\) | 1 | \(L(5,9)\), até orientação |
| \(7/1\) | 1 | \(L(7,9)\), até orientação |
| \(1/0\) | 1 | \(S^3=L(1,0)\) |
| \(6/1\) | 0 | \(L(2,3)\#L(3,2)\) |
| \(0/1\) | 6 | Base euclidiana; não é lens pelo critério \(\Delta=1\) |

A tabela não afirma que toda cirurgia com homologia cíclica é lens. A homologia de ordem \(|P|\) é necessária, mas não suficiente para identificar uma variedade lens.

## 7. Verificador exato

O script `simulacoes/preenchimentos_excepcionais_trevo.py` verifica:
- primitividade da inclinação;
- distância à fibra;
- critério lens \(\Delta=1\);
- caso paralelo \(\Delta=0\);
- ordem de \(H_1\) quando \(P\ne0\).

O programa não prova o teorema de Moser nem a identificação homeomorfa com \(L(P,9Q)\). Esses passos são resultados topológicos clássicos citados.

## 8. Estado epistemológico

- **Consequência algébrica:** apresentação do grupo após adicionar a relação de cirurgia.
- **Consequência homológica:** cálculo de \(H_1\) pela classe meridional.
- **Teorema clássico aplicado:** critério lens e caso de soma conexa de Moser.
- **Convenção:** o parâmetro lens é apresentado até as ressalvas de orientação da referência; não se afirma equivalência orientada sem fixar todos os sinais.
- **Limite:** o código verifica aritmética exata, não homeomorfismos de 3-variedades.

## Referências

- L. Moser, “Elementary surgery along a torus knot”, *Pacific Journal of Mathematics* 38 (1971), 737–745, DOI: 10.2140/pjm.1971.38.737.
- W. B. R. Lickorish, *An Introduction to Knot Theory*, Springer, 1997.
- D. Rolfsen, *Knots and Links*, Publish or Perish, 1976.
