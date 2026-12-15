# Etapa 189 — O quociente G₂/G₃ e as classes comutadoras dos borromeanos — 14/12/2026

## 1. Objetivo e convenções

Seja \(G=\pi_1(X_B)\) o grupo do complemento dos borromeanos. Sua série central inferior é:
\[
G_1=G,\qquad G_2=[G,G],\qquad G_3=[G,G_2].
\]
Usamos \([x,y]=xyx^{-1}y^{-1}\). O objetivo é determinar \(G_2/G_3\), estabelecer uma base e localizar as três longitudes preferidas nesse módulo.

## 2. O módulo de grau dois do grupo livre

Considere \(F=\langle m_1,m_2,m_3\rangle\), grupo livre de posto três. O quociente \(F_2/F_3\) é abeliano e livre de posto três. Uma base básica, com a convenção de comutador adotada, é:
\[
c_{12}=[m_1,m_2],\qquad
c_{13}=[m_1,m_3],\qquad
c_{23}=[m_2,m_3].
\]
Em grau dois, os comutadores são bilineares:
\[
[m_i^a,m_j^b]\equiv[m_i,m_j]^{ab}\pmod{F_3},
\]
e antissimétricos:
\[
[m_j,m_i]\equiv[m_i,m_j]^{-1}\pmod{F_3}.
\]
Essas identidades são entendidas no módulo abeliano \(F_2/F_3\), não como identidades gerais de palavras no grupo livre.

## 3. Por que as relações dos borromeanos não impõem relações de grau dois

A apresentação reduzida da Etapa 186 tem relatores:
\[
R_i=g_i m_i g_i^{-1}m_i^{-1},
\]
onde:
\[
\begin{aligned}
g_1&=m_2m_3^{-1}m_2^{-1}m_3=[m_2,m_3^{-1}],\\
g_2&=m_3m_1^{-1}m_3^{-1}m_1=[m_3,m_1^{-1}],\\
g_3&=m_1m_2^{-1}m_1^{-1}m_2=[m_1,m_2^{-1}].
\end{aligned}
\]
Logo cada \(g_i\in F_2\), e cada relator \(R_i=[g_i,m_i]\) pertence a \([F_2,F]=F_3\). O subgrupo normal \(N\) gerado pelos relatores está, portanto, contido em \(F_3\).

Como \(G=F/N\), temos:
\[
G/G_3\cong F/(NF_3)\cong F/F_3.
\]
Consequentemente:
\[
\boxed{G_2/G_3\cong F_2/F_3\cong\mathbb Z^3.}
\]
Isso prova que as três classes básicas são independentes e que não há relação adicional de grau dois introduzida pela apresentação do grupo dos borromeanos.

## 4. Coordenadas das três longitudes

As palavras periféricas fixadas na Etapa 185 são:
\[
\begin{aligned}
\lambda_1&=m_3^{-1}m_2m_3m_2^{-1},\\
\lambda_2&=m_1^{-1}m_3m_1m_3^{-1},\\
\lambda_3&=m_2^{-1}m_1m_2m_1^{-1}.
\end{aligned}
\]
No módulo \(F_2/F_3\):
\[
\begin{aligned}
\lambda_1&\equiv[m_2,m_3]=c_{23},\\
\lambda_2&\equiv[m_3,m_1]=-[c_{13}]=-c_{13},\\
\lambda_3&\equiv[m_1,m_2]=c_{12}.
\end{aligned}
\]
A notação aditiva na segunda linha significa o inverso da classe \(c_{13}\). Assim, na ordem da base \((c_{12},c_{13},c_{23})\), as coordenadas são:
\[
[\lambda_1]=(0,0,1),\quad
[\lambda_2]=(0,-1,0),\quad
[\lambda_3]=(1,0,0).
\]
A matriz cujas colunas são esses vetores tem determinante \(-1\). Portanto, as três classes de longitude também formam uma base de \(G_2/G_3\).

## 5. Verificação pela expansão de Magnus

Até grau dois, a expansão de Magnus é:
\[
E(m_i)=1+X_i,\qquad
E(m_i^{-1})=1-X_i+X_i^2+O(3).
\]
Substituindo as palavras explícitas, obtemos:
\[
\begin{aligned}
E(\lambda_1)&=1+X_2X_3-X_3X_2+O(3),\\
E(\lambda_2)&=1+X_3X_1-X_1X_3+O(3),\\
E(\lambda_3)&=1+X_1X_2-X_2X_1+O(3).
\end{aligned}
\]
Os coeficientes concordam com as coordenadas anteriores. O script \`scripts/borromean_g2_g3.py\` calcula as expansões com coeficientes inteiros, extrai as três coordenadas e verifica que a matriz tem determinante \(-1\).

A expansão de Magnus é usada aqui como verificação algébrica do cálculo de palavras. A independência também decorre diretamente da identificação \(G_2/G_3\cong F_2/F_3\) e da base clássica de comutadores básicos.

## 6. Relação com Jacobi e com o grau três

Não há uma relação de Jacobi não trivial entre os três geradores de grau dois que reduza seu posto: a identidade de Jacobi para três geradores aparece em grau três, envolvendo expressões como:
\[
[m_1,[m_2,m_3]]+
[m_2,[m_3,m_1]]+
[m_3,[m_1,m_2]]=0
\]
na álgebra de Lie graduada associada, escrita aditivamente.

Isso é compatível com a Etapa 183, que estudou relações de peso três e a camada \(G_3/G_4\). Não devemos transportar uma relação de grau três para \(G_2/G_3\): os graus são módulos distintos.

## 7. Conclusões e limites

**Demonstrado:**
1. Os relatores da apresentação reduzida pertencem a \(F_3\).
2. Assim, \(G/G_3\cong F/F_3\) e \(G_2/G_3\cong\mathbb Z^3\).
3. Os comutadores \(c_{12},c_{13},c_{23}\) formam uma base.
4. As três longitudes preferidas representam, nessa base, os vetores \((0,0,1)\), \((0,-1,0)\) e \((1,0,0)\), logo também formam uma base.

**Limite:** esse resultado descreve o primeiro módulo comutador e as classes das longitudes nele. Não é uma classificação do enlace por si só, nem afirma que o grupo completo seja nilpotente de classe dois.

## 8. Referências

- W. Magnus, A. Karrass e D. Solitar, *Combinatorial Group Theory*, Dover, capítulos sobre grupos livres, série central inferior e expansão de Magnus.
- M. Hall, *The Theory of Groups*, seção sobre comutadores básicos e quocientes da série central inferior.
- J.-B. Meilhan, “Linking number and Milnor invariants”, para as palavras de longitude do exemplo dos borromeanos: https://arxiv.org/abs/1812.03319.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 190 — passar ao grau três: examinar \(G_3/G_4\), distinguir a álgebra de Lie livre de posto três do quociente imposto pelos relatores periféricos e auditar a contagem de posto seis obtida na Etapa 183.
