# O quadrado de Milnor ciclotômico para \(\mathbb Z[C_7]\)

## 1. Objetivo

O capítulo anterior comparou imagens de unidades de Bass no corpo ciclotômico e no subcampo real. Para relacioná-las ao grupo de Whitehead integral, é necessário controlar a ordem
\[
R=\mathbb Z[C_7]\cong\mathbb Z[t]/(t^7-1)
\]
e sua inclusão na ordem maximal com componentes
\[
S=\mathbb Z\times\mathbb Z[\zeta_7].
\]
A inclusão não é um isomorfismo: seu defeito é medido por um quociente finito de característica \(7\).

## 2. O quadrado cartesiano

Ponha \(O=\mathbb Z[\zeta_7]\), \(\Phi_7(t)=1+t+\cdots+t^6\) e
\[
\mathbb F_7\cong O/(1-\zeta_7).
\]
A avaliação em \(t=1\) e em \(t=\zeta_7\) produz o diagrama
\[
\begin{array}{ccc}
R&\longrightarrow&\mathbb Z\times O\\
\downarrow&&\downarrow\\
\mathbb F_7&=&\mathbb F_7,
\end{array}
\]
em que o mapa da esquerda é redução do aumento módulo \(7\), e o mapa da direita envia
\[
(a,b)\longmapsto a\bmod 7
\quad\text{e}\quad
b=f(\zeta_7)\longmapsto f(1)\bmod 7.
\]
O diagrama é um quadrado cartesiano de anéis.

### Prova da propriedade de produto fibrado

Todo elemento de \(R\) possui representante \(f(t)\in\mathbb Z[t]\) de grau no máximo \(6\), e sua imagem é \((f(1),f(\zeta_7))\). Como
\[
\Phi_7(1)=7,\qquad \Phi_7(\zeta_7)=0,
\]
as duas coordenadas satisfazem a congruência indicada.

Reciprocamente, tome \((a,b)\in\mathbb Z\times O\) com coordenadas compatíveis. Escreva \(b=f(\zeta_7)\), com \(f\in\mathbb Z[t]\). A compatibilidade significa que \(a-f(1)=7k\) para algum \(k\in\mathbb Z\). Então
\[
g(t)=f(t)+k\Phi_7(t)
\]
satisfaz \(g(1)=a\) e \(g(\zeta_7)=b\). Logo todo par compatível vem de \(R\).

Finalmente, se \(f(1)=0\) e \(f(\zeta_7)=0\), então \(t-1\) e \(\Phi_7(t)\) dividem \(f\) em \(\mathbb Z[t]\). Como são coprimos em \(\mathbb Q[t]\), seu produto \(t^7-1\) divide \(f\). A classe de \(f\) em \(R\) é zero. Isso prova a injetividade e a identificação com o produto fibrado.

## 3. Sequência de Mayer–Vietoris em \(K\)-teoria

Para um quadrado de Milnor de anéis, a sequência exata clássica contém
\[
K_2(\mathbb F_7)\longrightarrow K_1(R)
\longrightarrow K_1(\mathbb Z)\oplus K_1(O)
\xrightarrow{\delta}K_1(\mathbb F_7).
\]
Para corpos finitos, \(K_2(\mathbb F_q)=0\); além disso,
\[
K_1(\mathbb F_7)=\mathbb F_7^\times\cong C_6,
\qquad K_1(\mathbb Z)=\{\pm1\}.
\]
Portanto o mapa
\[
K_1(R)\longrightarrow K_1(\mathbb Z)\oplus K_1(O)
\]
é injetivo, e sua imagem é exatamente \(\ker\delta\). Explicitamente, \(\delta\) é a diferença entre as duas reduções ao anel residual \(\mathbb F_7\).

A formulação deliberadamente conserva \(K_1(O)\), sem substituir automaticamente esse grupo por \(O^\times\): essa substituição exige justificar a trivialidade do \(SK_1(O)\) na convenção de \(K_1\) usada. O quadrado, por si só, já fornece a restrição de congruência integral.

## 4. As unidades de Bass satisfazem a congruência

Considere as unidades
\[
u_{2,3}(t)=(1+t)^3-\Phi_7(t),
\qquad
u_{3,6}(t)=(1+t+t^2)^6-104\Phi_7(t).
\]
Seus aumentos são
\[
u_{2,3}(1)=2^3-7=1,
\qquad
u_{3,6}(1)=3^6-104\cdot7=1.
\]
Sob a redução \(O\to\mathbb F_7\), que envia \(\zeta_7\mapsto1\), suas imagens são
\[
(1+1)^3=8\equiv1\pmod7,
\qquad
(1+1+1)^6=3^6=729\equiv1\pmod7.
\]
Assim, os pares de imagens
\[
(1,u_{2,3}(\zeta_7)),\qquad
(1,u_{3,6}(\zeta_7))
\]
pertencem ao núcleo de \(\delta\), como deve ocorrer para unidades provenientes de \(R\). A verificação residual não prova que essas unidades gerem todo \(K_1(R)\) ou todo \(\operatorname{Wh}(C_7)\); ela confirma a condição de colagem exigida pelo quadrado.

## 5. O que o quadrado resolve — e o que não resolve

| Questão | Resultado |
|---|---|
| Inclusão integral \(R\to\mathbb Z\times O\) | Descrita como produto fibrado |
| Anel residual | \(\mathbb F_7\) |
| \(K_1(\mathbb F_7)\) | \(C_6\) |
| \(K_2(\mathbb F_7)\) | Zero |
| Mapa \(K_1(R)\to K_1(\mathbb Z)\oplus K_1(O)\) | Injetivo |
| Imagem desse mapa | Núcleo da diferença das reduções residuais |
| Índice das unidades de Bass em \(\operatorname{Wh}(C_7)\) | Ainda não determinado por este capítulo |

O resultado transforma a questão global em um problema explícito de imagem de redução e de identificação de \(K_1(O)\). Não calcula, sozinho, o índice do subgrupo de Bass no grupo de Whitehead nem as coordenadas da torção de Reidemeister.

## 6. Verificador exato

O script \`simulacoes/quadrado_milnor_c7.py\` verifica em aritmética inteira:
- \(\Phi_7(1)=7\) e \(\Phi_7(\zeta_7)=0\), usando a relação ciclotômica;
- os aumentos \(u_{2,3}(1)=u_{3,6}(1)=1\);
- as congruências residuais \(8\equiv1\) e \(3^6\equiv1\pmod7\);
- o fato de \(K_1(\mathbb F_7)\) ter ordem \(6\), por cálculo de unidades não nulas módulo \(7\).

Esses testes certificam as contas finitas e as congruências; a propriedade universal do produto fibrado e a sequência de Mayer–Vietoris são resultados teóricos provados/citados, não descobertos pelo programa.

## 7. Próxima etapa

O próximo problema é determinar rigorosamente a imagem de
\[
K_1(O)\longrightarrow K_1(\mathbb F_7)
\]
e separar a contribuição das unidades ciclotômicas, das raízes da unidade e de \(SK_1(O)\). Em seguida, será possível traduzir a condição de colagem para o quociente por \(\{\pm C_7\}\) e comparar o índice efetivo das unidades de Bass com o reticulado de \(\operatorname{Wh}(C_7)\).

## Referências

- H. Bass, *Algebraic K-Theory*, W. A. Benjamin, 1968, capítulo XII (quadrados de Milnor e sequência de Mayer–Vietoris).
- D. G. Quillen, “On the cohomology and K-theory of the general linear groups over a finite field”, *Annals of Mathematics* 96 (1972), 552–586.
- C. Weibel, *The K-book: An Introduction to Algebraic K-theory*, Graduate Studies in Mathematics 145, American Mathematical Society, 2013.
- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997.
