# AH.7.571-C15 — classificação abstrata do pareamento de ligação torsional

**Data:** 01/01/2027

## 1. Grupos torsionais

Os dados homologados de homologia/cohomologia e UCT dão
\[
\operatorname{Tor}H^2(M_1;\mathbb Z)\cong
\operatorname{Tor}H^3(M_1;\mathbb Z)\cong(\mathbb Z/2)^2,
\]
e
\[
\operatorname{Tor}H^2(M_i;\mathbb Z)\cong
\operatorname{Tor}H^3(M_i;\mathbb Z)\cong\mathbb Z/2,\quad i=2,3.
\]
As classes torsionais de \(H^2\) são detectadas por Bocksteins integrais de grau um: em M1, as duas classes adicionais de \(H^1(\mathbb F_2)\) produzem geradores cujas reduções são \([b_0]\) e \([b_1]\); em M2/M3, a classe adicional produz a redução \([b_3]\), conforme AH.568.

## 2. Pareamento de ligação

Para uma variedade fechada orientada de dimensão quatro, a dualidade de Poincaré e a sequência universal de coeficientes fornecem o pareamento de ligação não singular
\[
\lambda_i:\operatorname{Tor}H^2(M_i;\mathbb Z)
\times\operatorname{Tor}H^3(M_i;\mathbb Z)
\longrightarrow\mathbb Q/\mathbb Z.
\]
Como os dois grupos têm expoente dois, todos os valores pertencem a \(\{0,\tfrac12\}\). Multiplicando por dois, obtemos um pareamento bilinear perfeito sobre \(\mathbb F_2\).

## 3. Tipo abstrato

Se \(r_i=2,1,1\), escolha uma base \((\tau_1,\ldots,\tau_{r_i})\) de \(\operatorname{Tor}H^2\). Pela não degenerescência, existe uma base dual \((\sigma_1,\ldots,\sigma_{r_i})\) de \(\operatorname{Tor}H^3\) tal que
\[
\lambda_i(\tau_j,\sigma_k)=
\begin{cases}
\tfrac12\pmod{\mathbb Z},&j=k,\\
0,&j\ne k.
\end{cases}
\]
Logo, abstratamente, o pareamento é a forma padrão entre \((\mathbb Z/2)^{r_i}\) e seu dual. Não há outro tipo de pareamento perfeito entre esses dois grupos quando mudanças de base independentes são permitidas.

## 4. O que ainda falta

O resultado determina o tipo abstrato, não a matriz em bases geométricas/celulares específicas de \(\operatorname{Tor}H^2\) e \(\operatorname{Tor}H^3\). A base de \(\operatorname{Tor}H^2\) é identificada por AH.568; a construção explícita da base dual de \(H^3\), por cociclos e cadeias, permanece aberta. O pareamento de ligação não deve ser confundido com a torção de Whitehead \(\operatorname{Wh}(C_{15})\), que continua não resolvida.

## Verificador

\`verificadores/ah7571_c15_torsion_linking_pairing.py\`.

## Homologação

Pendente da CI AH.571.
