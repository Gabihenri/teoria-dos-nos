# Etapa 583-CZ.3-AH.7.446-C15 — base integral de \(\operatorname{Wh}(C_{15})\) e coordenadas da unidade residual

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7446_c15_whitehead_integral_basis.py\`

> **Desambiguação editorial:** AH.7.446 já aparece em registros anteriores. Este documento usa o qualificador C15 e trata exclusivamente da base integral de Whitehead para \(C_{15}\).

## 1. Resultado

Esta etapa combina os pullbacks externos e internos, a base real corrigida AH.7.443-C15, e a unidade não real \(\lambda=1-\zeta_{15}\). O resultado é uma base integral explícita de
\[
\operatorname{Wh}(C_{15})\cong\mathbb Z^4
\]
e as coordenadas da unidade residual:
\[
\boxed{
[F_3^{(4)}]=(0,2,0,-3)
}
\]
na base \(([V_1],[V_2],[V_3],[V_4])\). Consequentemente,
\[
\boxed{
[F_3^{(4)}]^{-1}=(0,-2,0,3).
}
\]
O cálculo é certificado por quatro unidades explícitas de \(\mathbb Z[C_{15}]\), seus inversos e uma identidade polinomial exata.

## 2. Decomposição externa dos grupos de unidades

Usamos o quadrado de pullback
\[
R=\mathbb Z[C_{15}]=A\times_{C_0}B,
\]
com
\[
A=\mathbb Z[t]/(t^5-1),\qquad
B=\mathbb Z[t]/(\Phi_3\Phi_{15}),\qquad
C_0=\mathbb F_3\times\mathbb F_{81}.
\]
Ponha \(y=1+x\), com \(\operatorname{ord}(y)=40\), e
\[
H_\mu=\langle(-1,-1),(1,x)\rangle
\subseteq \mathbb F_3^\times\times\langle y\rangle.
\]
Como \(x=y^{32}\), o grupo \(H_\mu\) tem ordem 10.

### 2.1. Bloco A

Seja
\[
\varphi=1+\zeta_5+\zeta_5^{-1}.
\]
O grupo de unidades de \(\mathbb Z[\zeta_5]\) é gerado por \(\mu_{10}\) e \(\varphi\). Na redução para \(\mathbb F_5\), \(\bar\varphi=3\), de ordem 4, enquanto \(\mu_{10}\) reduz a \(\{\pm1\}\). A condição de pullback com \(\mathbb Z^\times\) força o expoente de \(\varphi\) a ser par e determina o sinal da componente inteira. Portanto
\[
A^\times=\langle\mu_{10}^{\rm diag},\alpha\rangle,
\qquad
\alpha=(-1,\varphi^2).
\]
A imagem externa de \(\alpha\) é
\[
\rho_A(\alpha)=(-1,y^{10}).
\]

### 2.2. Bloco B

Pela AH.7.443-C15,
\[
E(K^+)/\{\pm1\}=\langle\xi_2,\xi_4,u_5\rangle.
\]
A unidade \(\lambda=1-\zeta_{15}\) completa, junto com \(\mu_{30}\), o grupo de unidades do campo ciclotômico. As identidades
\[
\lambda/\bar\lambda=-\zeta_{15},
\qquad
\lambda^2=-\zeta_{15}\xi_4^{-1}u_5^{-1}
\]
mostram que o índice de unidades de Hasse é 2 e permitem eliminar potências pares de \(\lambda\).

Na colagem interna \(D=\mathbb F_{25}\), com \(g=1-s\) de ordem 24, temos
\[
\bar\xi_2=1,\qquad
\bar\xi_4=-1=g^{12},\qquad
\bar u_5=3=g^6,\qquad
\bar\lambda=g.
\]
A compatibilidade de uma unidade
\[
\omega\xi_2^a\xi_4^b u_5^c\lambda^e
\]
com \(\mathcal O_3^\times=\mu_6=\langle g^4\rangle\) equivale a
\[
e+12b+6c\equiv0\pmod4,
\]
ou
\[
e+2c\equiv0\pmod4.
\]
Logo \(e\) é par. Substituindo \(\lambda^2=-\zeta_{15}\xi_4^{-1}u_5^{-1}\), a potência de \(u_5\) restante é par. Assim, o grupo de unidades compatíveis de \(B\) é gerado por \(\mu_{30}\) diagonal e pelas três unidades
\[
\beta_1=(1,\xi_2),\qquad
\beta_2=(-1,\xi_4),\qquad
\beta_3=(-1,u_5^2).
\]
Suas imagens externas são
\[
\rho_B(\beta_1)=(1,y^5),\quad
\rho_B(\beta_2)=(-1,1),\quad
\rho_B(\beta_3)=(-1,y^{30}).
\]

## 3. A condição exata de colagem externa

O grupo \(G=\mathbb F_3^\times\times\langle y\rangle\) tem ordem 80. O subgrupo \(H_\mu\) é o núcleo do homomorfismo
\[
\chi:G\longrightarrow\mathbb Z/8,
\qquad
\chi((-1)^s,y^n)=n-20s\pmod8.
\]
De fato, \(\chi\) é sobrejetivo e \(|\ker\chi|=80/8=10=|H_\mu|\).

Escreva uma unidade de \(A\), módulo a torção, como \(\alpha^m\), e uma unidade de \(B\), módulo a torção, como \(\beta_1^a\beta_2^b\beta_3^c\). As duas imagens podem ser ajustadas por raízes compatíveis se, e somente se, suas classes em \(G/H_\mu\) coincidirem. Aplicando \(\chi\):
\[
\chi(\rho_A(\alpha^m))=6m,
\]
\[
\chi(\rho_B(\beta_1^a\beta_2^b\beta_3^c))
=5a+2c+4b.
\]
Portanto o reticulado exato de expoentes de unidades de \(R\) é
\[
\boxed{
L=\{(m,a,b,c)\in\mathbb Z^4:
6m-5a-2c-4b\equiv0\pmod8\}.
}
\]
A congruência força \(a\) par. Escrevendo \(a=2r\), obtemos
\[
m\equiv3(r+c+2b)\pmod4.
\]
Uma base integral de \(L\) é
\[
\boxed{
(3,2,0,0),\quad(6,0,1,0),\quad
(3,0,0,1),\quad(4,0,0,0).
}
\]
O determinante da matriz dessas colunas tem valor absoluto 8. Como \(L\) é o núcleo da congruência sobrejetiva em \(\mathbb Z/8\), essa base gera o reticulado inteiro, não apenas um subreticulado de índice desconhecido.

## 4. Quatro unidades explícitas de R

Escolhemos os representantes das quatro classes de base com as seguintes avaliações nos fatores \((\Phi_1,\Phi_3,\Phi_5,\Phi_{15})\):
\[
\begin{aligned}
V_1&\longleftrightarrow(-1,-1,\varphi^6,-\eta_2),\\
V_2&\longleftrightarrow(1,1,\varphi^{12},-\xi_4),\\
V_3&\longleftrightarrow(-1,-1,\varphi^6,u_5^2),\\
V_4&\longleftrightarrow(1,1,\varphi^8,1).
\end{aligned}
\]
Na base \(1,t,\ldots,t^{14}\), os vetores de coeficientes são:

\[
\begin{aligned}
V_1={}&(1,0,-2,-2,1,3,1,-2,-2,1,3,1,-2,-2,0),\\
V_2={}&(43,13,-35,-35,13,43,14,-34,-34,14,43,13,-35,-35,13),\\
V_3={}&(3,1,-2,-2,1,2,0,-2,-2,0,2,1,-2,-2,1),\\
V_4={}&(7,2,-5,-5,2,6,2,-5,-5,2,6,2,-5,-5,2).
\end{aligned}
\]
Cada vetor representa o polinômio com esses coeficientes, módulo \(t^{15}-1\).

Os inversos integrais correspondentes são:

\[
\begin{aligned}
V_1^{-1}={}&(-1,1,-2,3,-4,4,-3,1,1,-3,4,-4,3,-2,1),\\
V_2^{-1}={}&(43,-35,14,13,-35,43,-34,13,13,-34,43,-35,13,14,-35),\\
V_3^{-1}={}&(3,-2,1,0,-2,2,-2,1,1,-2,2,-2,0,1,-2),\\
V_4^{-1}={}&(7,-5,2,2,-5,6,-5,2,2,-5,6,-5,2,2,-5).
\end{aligned}
\]
A multiplicação cíclica módulo \(t^{15}-1\) verifica exatamente
\[
V_iV_i^{-1}=1,\qquad i=1,2,3,4.
\]
Assim, os quatro representantes são unidades de \(R\).

Os expoentes dos quatro geradores são precisamente a base do reticulado \(L\) da seção 3. Portanto \(V_1,V_2,V_3,V_4\) geram \(R^\times\) módulo sua torção.

## 5. Passagem a \(\operatorname{Wh}(C_{15})\)

Para grupos cíclicos finitos, o teorema de Bass–Milnor–Serre dá
\[
SK_1(\mathbb Z[C_n])=0.
\]
Pelo teorema de Higman, o subgrupo de torção de \(\mathbb Z[C_n]^\times\) é \(\{\pm C_n\}\). Consequentemente,
\[
\operatorname{Wh}(C_{15})
=K_1(R)/\{\pm C_{15}\}
\cong R^\times/\{\pm C_{15}\}.
\]
Logo
\[
\boxed{
([V_1],[V_2],[V_3],[V_4])
}
\]
é uma base integral de \(\operatorname{Wh}(C_{15})\cong\mathbb Z^4\).

## 6. Coordenadas da unidade residual

A unidade integral residual da AH.7.436 satisfaz
\[
U_4=\eta_4-N,\qquad
F_3^{(4)}=t^3U_4,
\]
com \(N=1+t+\cdots+t^{14}\). A multiplicação cíclica exata dos representantes fornece
\[
\boxed{U_4=V_2^2V_4^{-3}.}
\]
Como \(t^3\in C_{15}\) é torsão e desaparece no quociente de Whitehead,
\[
[F_3^{(4)}]=[U_4]=2[V_2]-3[V_4].
\]
Assim, na base integral acima,
\[
\boxed{
[F_3^{(4)}]=(0,2,0,-3),\qquad
[F_3^{(4)}]^{-1}=(0,-2,0,3).
}
\]
O vetor não nulo confirma a não trivialidade e a ordem infinita estabelecidas na AH.7.432, agora com coordenadas integrais explícitas.

## 7. Verificação e classificação

O verificador \`verificadores/ah7446_c15_whitehead_integral_basis.py\`:
1. constrói a matriz integral de avaliação e confirma \(\det M=30375\);
2. verifica que os quatro polinômios têm as avaliações ciclotômicas especificadas;
3. verifica os quatro inversos por multiplicação cíclica em \(R\);
4. verifica \(|\det L|=8\);
5. verifica \(U_4=V_2^2V_4^{-3}\);
6. imprime as coordenadas de \([F_3^{(4)}]\) e de seu inverso.

**Classificação:** a base integral de \(\operatorname{Wh}(C_{15})\) e as coordenadas da unidade residual são determinadas, condicionadas às descrições de unidades e aos teoremas clássicos citados, todos explicitados nesta etapa. A execução local do verificador e a CI remota devem ser registradas separadamente; a aprovação da CI não substitui a prova algébrica da geração do reticulado.

## 8. Limites remanescentes

A etapa resolve a base integral e a coordenada de \(F_3^{(4)}\). Permanecem como tarefas distintas:
- comparar todos os multiplicadores admissíveis \(a=1,4,11,14\) e suas torções;
- interpretar geometricamente as coordenadas na classificação de autoequivalências dos espaços lens;
- reconciliar a exposição editorial e a publicação pública do capítulo 30;
- concluir a síntese histórica e bibliográfica sem alegações de originalidade.

Não se faz alegação de originalidade ou prioridade.
