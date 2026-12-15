# Etapa 190 — Auditoria de G₃/G₄ para os borromeanos — 14/12/2026

## 1. Objetivo

Auditar o cálculo preliminar da Etapa 183 para o terceiro quociente da série central inferior:
\[
G_3/G_4,\qquad G_1=G,\quad G_{q+1}=[G,G_q].
\]
A pergunta é se as três relações periféricas de peso três têm posto dois, como sugere Jacobi, e se o submódulo que geram é primitivo, sem produzir torção no quociente.

Convenção: \([x,y]=xyx^{-1}y^{-1}\). Escrevemos \(F=\langle m_1,m_2,m_3\rangle\) e \(G=F/N\), com os três relatores reduzidos da Etapa 186.

## 2. Termos iniciais dos relatores

Na apresentação da Etapa 186:
\[
R_i=g_i m_i g_i^{-1}m_i^{-1},
\]
com:
\[
\begin{aligned}
g_1&=m_2m_3^{-1}m_2^{-1}m_3,\\
g_2&=m_3m_1^{-1}m_3^{-1}m_1,\\
g_3&=m_1m_2^{-1}m_1^{-1}m_2.
\end{aligned}
\]
Cada \(g_i\in F_2\). No grau dois, seus termos iniciais são, respectivamente,
\[
-[X_2,X_3],\quad -[X_3,X_1],\quad -[X_1,X_2].
\]
Como \(R_i=[g_i,m_i]\), seus termos iniciais de grau três são:
\[
\begin{aligned}
r_1&=[X_1,[X_2,X_3]],\\
r_2&=[X_2,[X_3,X_1]],\\
r_3&=[X_3,[X_1,X_2]].
\end{aligned}
\]
Aqui o colchete é o da álgebra de Lie associada, isto é, \([A,B]=AB-BA\) na álgebra tensorial.

A expansão de Magnus truncada no grau três verifica diretamente que, após subtrair o termo constante 1, as partes homogêneas de graus um e dois dos \(R_i\) são nulas e que os termos homogêneos de grau três são exatamente \(r_1,r_2,r_3\).

## 3. Dimensão do espaço livre de grau três

Pelo teorema de Witt:
\[
\dim L_3(3)=\frac{3^3-3}{3}=8.
\]
Uma base integral pode ser escolhida entre os colchetes de Lyndon de comprimento três. Para a ordem \(1<2<3\), as oito palavras são:
\[
112,\ 113,\ 122,\ 123,\ 132,\ 133,\ 223,\ 233.
\]
Usamos o bracketing padrão de Lyndon. Em particular:
\[
b_{123}=[X_1,[X_2,X_3]],\qquad
b_{132}=[[X_1,X_3],X_2].
\]
A convenção padrão dá:
\[
r_1=b_{123},\qquad r_2=b_{132}.
\]
A identidade de Jacobi fornece:
\[
r_1+r_2+r_3=0,
\]
portanto \(r_3=-b_{123}-b_{132}\).

Na base de Lyndon ordenada acima, as colunas das três relações são:
\[
\begin{pmatrix}
0&0&0\\
0&0&0\\
0&0&0\\
1&0&-1\\
0&1&-1\\
0&0&0\\
0&0&0\\
0&0&0
\end{pmatrix}.
\]
Logo o submódulo de relações tem posto exatamente dois.

## 4. Ausência de torção

O menor \(2\times2\) formado pelas linhas \(123,132\) e pelas colunas \(r_1,r_2\) é:
\[
\det\begin{pmatrix}1&0\\0&1\end{pmatrix}=1.
\]
Assim, o submódulo gerado por \(r_1,r_2,r_3\) é primitivo na rede integral \(L_3(3)\). Equivalentemente, o máximo divisor comum dos menores maximais não nulos é 1; todos os fatores invariantes não nulos de Smith são 1.

Portanto:
\[
\boxed{G_3/G_4\cong\mathbb Z^6.}
\]
A identificação usa que os relatores têm peso inicial três. Conjugá-los não altera seus termos iniciais de grau três; produtos somam esses termos; comutá-los com elementos de \(F\) eleva o peso para pelo menos quatro. Portanto, no grau três, o subgrupo normal gerado pelos relatores impõe exatamente o submódulo gerado por \(r_1,r_2,r_3\), sem relações adicionais ocultas nesse grau.

## 5. Verificação computacional reproduzível

O script \`scripts/borromean_g3_g4_audit.py\` usa apenas a biblioteca padrão do Python. Ele:
1. constrói a álgebra associativa truncada até grau três;
2. calcula as expansões de Magnus dos três relatores de Wirtinger;
3. constrói os oito colchetes padrão de Lyndon;
4. verifica as identidades \(r_1=b_{123}\), \(r_2=b_{132}\) e \(r_3=-b_{123}-b_{132}\);
5. verifica Jacobi, posto dois e um menor maximal igual a 1.

A verificação é exata, com coeficientes inteiros. Ela audita o cálculo algébrico; a origem topológica da apresentação e das palavras periféricas continua sendo a derivação diagramática das etapas anteriores.

## 6. Correção de escopo e limites

O resultado \(G_3/G_4\cong\mathbb Z^6\) fica sustentado por uma base integral explícita e por um certificado de primitividade. Isso confirma o posto seis antecipado na Etapa 183 e exclui torção.

Não se conclui que \(G/G_4\) seja livre nilpotente de classe três: as relações de peso três permanecem e reduzem o grau três de oito para seis. Tampouco se conclui que os quocientes nilpotentes finitos classifiquem o enlace completo.

## 7. Referências

- W. Magnus, A. Karrass e D. Solitar, *Combinatorial Group Theory*, Dover — séries centrais inferiores e expansões de Magnus.
- C. Reutenauer, *Free Lie Algebras*, Oxford University Press — teorema de Witt e bases de Lyndon.
- M. Hall, *The Theory of Groups* — comutadores básicos e quocientes da série central inferior.
- J.-B. Meilhan, “Linking number and Milnor invariants”, https://arxiv.org/abs/1812.03319 — cálculo diagramático de referência para os borromeanos.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 191 — identificar explicitamente uma base de seis classes para \(G_3/G_4\), escrever quais combinações de comutadores de peso três sobrevivem após as duas relações independentes e localizar as imagens das longitudes nesse quociente.
