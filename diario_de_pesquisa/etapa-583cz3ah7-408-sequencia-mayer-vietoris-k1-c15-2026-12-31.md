# Etapa 583-CZ.3-AH.7.408 — sequência de Mayer–Vietoris e os termos K1 nas colagens de C15

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Ponto de partida

Usamos exclusivamente os três quadrados de colagem estabelecidos na etapa 407. Não repetimos a fatoração integral nem os resultantes. O objetivo é escrever a sequência K-teórica correta para cada quadrado e calcular os grupos \(K_1\) dos anéis finitos de interseção.

## 2. Forma da sequência

Para um quadrado de Milnor de anéis
\[
P=A\times_C B
\]
em que as duas projeções \(A\to C\) e \(B\to C\) são sobrejetivas, a sequência clássica de Mayer–Vietoris é exata nos termos
\[
K_1(P)\longrightarrow K_1(A)\oplus K_1(B)
\xrightarrow{\;\Delta\;}K_1(C)
\xrightarrow{\partial}K_0(P)
\longrightarrow K_0(A)\oplus K_0(B)
\longrightarrow K_0(C).
\]
A aplicação \(\Delta\) é a diferença das duas aplicações de redução. Em particular,
\[
\operatorname{im}\bigl(K_1(P)\to K_1(A)\oplus K_1(B)\bigr)
=\ker(\Delta).
\]
A sequência não afirma que \(K_1(P)\) seja simplesmente o produto fibrado dos \(K_1\) dos dois lados: a aplicação de colagem e o termo \(K_0(P)\) são essenciais.

Esta é a sequência clássica para quadrados de Milnor; não estamos invocando uma sequência longa ilimitada em graus superiores. Também não precisamos inserir um termo “Nil” ad hoc na sequência escrita acima. Questões de excisão em teorias mais gerais ou em quadrados que não sejam de Milnor exigiriam hipóteses adicionais.

## 3. Primeiro quadrado: bloco {1,5} com {3,15}

Da etapa 407:
\[
R=A\times_C B,\quad
C=\mathbb F_3[t]/(t^5-1).
\]
Como \(t^5-1=(t-1)\Phi_5(t)\) em \(\mathbb F_3[t]\), e \(\Phi_5\) é irredutível sobre \(\mathbb F_3\) (a ordem de 3 em \((\mathbb Z/5)^\times\) é 4), o CRT sobre o corpo dá
\[
C\cong\mathbb F_3\times\mathbb F_{3^4}
=\mathbb F_3\times\mathbb F_{81}.
\]
Para um corpo finito \(F\), \(K_1(F)\cong F^\times\), pelo determinante. Logo
\[
K_1(C)\cong\mathbb F_3^\times\times\mathbb F_{81}^\times,
\qquad |K_1(C)|=2\cdot80=160.
\]
A sequência exata deste quadrado é
\[
K_1(R)\to K_1(A)\oplus K_1(B)\to
\mathbb F_3^\times\times\mathbb F_{81}^\times
\to K_0(R)\to K_0(A)\oplus K_0(B)\to K_0(C).
\]

## 4. Segundo quadrado: componentes 1 e 5

O anel de colagem é \(\mathbb Z/5=\mathbb F_5\). Portanto
\[
K_1(\mathbb F_5)=\mathbb F_5^\times\cong C_4.
\]
A sequência correspondente é
\[
K_1(A)\to K_1(\mathbb Z)\oplus K_1(\mathbb Z[\zeta_5])
\to C_4\to K_0(A)\to\cdots.
\]
A ordem \(4\) do grupo de colagem é conhecida; ainda não calculamos o núcleo da aplicação de redução nem a imagem da fronteira em \(K_0(A)\).

## 5. Terceiro quadrado: componentes 3 e 15

O anel de colagem é
\[
D=\mathbb Z[\zeta_3]/(5)
\cong\mathbb F_5[t]/(t^2+t+1).
\]
O polinômio \(t^2+t+1\) é irredutível sobre \(\mathbb F_5\), pois seu discriminante \(-3\equiv2\pmod5\) não é quadrado. Assim \(D\cong\mathbb F_{25}\) e
\[
K_1(D)\cong\mathbb F_{25}^\times\cong C_{24}.
\]
A sequência deste quadrado é
\[
K_1(B)\to K_1(\mathbb Z[\zeta_3])\oplus
K_1(\mathbb Z[\zeta_{15}])
\to C_{24}\to K_0(B)\to\cdots.
\]

## 6. Consequência para a unidade residual F3

A unidade integral \(F_3^{(4)}\in R^\times\) define uma classe em \(K_1(R)\), cuja imagem nos dois blocos é o par das suas avaliações nos blocos. A compatibilidade no anel \(C\) é automática porque \(F_3^{(4)}\) provém de um único elemento de \(R\). A exatidão apenas confirma que esse par pertence ao núcleo da diferença em \(K_1(C)\); não identifica a classe em \(K_1(R)\) nem a sua imagem no quociente \(\operatorname{Wh}(C_{15})\).

Para decidir a classe de Whitehead ainda faltam:
1. determinar os grupos/imagens relevantes de \(K_1(A)\) e \(K_1(B)\), incluindo os possíveis \(SK_1\) das ordens integrais;
2. calcular o núcleo da aplicação para \(K_1(C)\) e a fronteira \(K_1(C)\to K_0(R)\);
3. controlar as unidades triviais \(\{\pm t^j\}\) na passagem a \(\operatorname{Wh}(C_{15})\);
4. compor os resultados das duas colagens internas com a colagem externa.

Não se conclui nesta etapa que \([F_3]\) seja trivial ou não trivial em Whitehead.

## 7. Verificação algébrica

As fatorações finitas foram verificadas exatamente:
\[
t^5-1=(t-1)\Phi_5(t)\quad\text{em }\mathbb F_3[t],
\]
com \(\Phi_5\) irredutível de grau 4, e \(t^2+t+1\) irredutível em \(\mathbb F_5[t]\). Os grupos de unidades finitos resultam então dos teoremas elementares para corpos finitos e \(K_1(F)=F^\times\).

**Classificação:** demonstração algébrica para a forma da sequência de Milnor e fatorações; cálculo teórico exato dos grupos \(K_1\) finitos; nenhum cálculo dos grupos \(K_0\) dos anéis de colagem; nenhuma CI remota.

## 8. Referências

- H. Bass, *Algebraic K-Theory*, W. A. Benjamin, 1968, capítulo XII, §8.3 (sequência de Mayer–Vietoris para quadrados de Milnor).
- J. F. Davis e P. Kirk, *Lecture Notes in Algebraic Topology*, para o contexto de torção de Whitehead e espaços lens: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf
