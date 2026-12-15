# Etapa 191 — Base explícita de G₃/G₄ por comutadores meridiano-longitude — 14/12/2026

## 1. Objetivo e convenções

A Etapa 190 estabeleceu:
\[
G_3/G_4\cong\mathbb Z^6.
\]
Agora identificamos seis geradores concretos dessa camada. Mantemos:
\[
[x,y]=xyx^{-1}y^{-1}
\]
no grupo e o colchete \( [A,B]=AB-BA\) na álgebra de Lie associada.

As classes líderes das longitudes preferidas, com as orientações e os basamentos já fixados, são:
\[
\ell_1=[X_2,X_3],\qquad
\ell_2=[X_3,X_1],\qquad
\ell_3=[X_1,X_2]
\]
no grau dois.

## 2. Base de Lyndon no grau três

Para a ordem \(1<2<3\), as oito palavras de Lyndon de comprimento três são:
\[
112,\ 113,\ 122,\ 123,\ 132,\ 133,\ 223,\ 233.
\]
Denotamos seus colchetes padrão por \(b_w\). Em particular:
\[
\begin{aligned}
b_{112}&=[X_1,[X_1,X_2]],&
b_{113}&=[X_1,[X_1,X_3]],\\
b_{122}&=[[X_1,X_2],X_2],&
b_{123}&=[X_1,[X_2,X_3]],\\
b_{132}&=[[X_1,X_3],X_2],&
b_{133}&=[[X_1,X_3],X_3],\\
b_{223}&=[X_2,[X_2,X_3]],&
b_{233}&=[[X_2,X_3],X_3].
\end{aligned}
\]
As relações periféricas de grau três são \(b_{123}=0\) e \(b_{132}=0\); a terceira é sua combinação linear por Jacobi. Assim, uma base do quociente é:
\[
\boxed{b_{112},b_{113},b_{122},b_{133},b_{223},b_{233}.}
\]

## 3. As seis classes mistas

Considere os seis comutadores fora da diagonal:
\[
[m_j,\lambda_i],\qquad i\ne j.
\]
No grau três, suas classes são \([X_j,\ell_i]\). A expansão na base de Lyndon fornece:
\[
\begin{array}{c|c}
\text{Classe} & \text{Representante na base sobrevivente}\\ \hline
[m_2,\lambda_1] & b_{223}\\
[m_3,\lambda_1] & -b_{233}\\
[m_1,\lambda_2] & -b_{113}\\
[m_3,\lambda_2] & b_{133}\\
[m_1,\lambda_3] & b_{112}\\
[m_2,\lambda_3] & -b_{122}
\end{array}
\]
Cada uma é exatamente um elemento da base sobrevivente, com sinal \(+1\) ou \(-1\). Portanto:
\[
\boxed{\{[m_j,\lambda_i]\mid i\ne j\}
\text{ é uma base de }G_3/G_4.}
\]
A ordem da tabela fixa a correspondência com a base acima. O resultado não é apenas uma contagem de posto: fornece seis classes periféricas concretas e independentes.

## 4. Por que os comutadores diagonais desaparecem

Em cada toro de fronteira \(T_i\), meridiano e longitude preferida comutam:
\[
[m_i,\lambda_i]=1
\]
no grupo do complemento. Consequentemente, sua classe na camada de grau três é zero. No cálculo de Lie, esses três comutadores são precisamente as relações cíclicas:
\[
[X_1,[X_2,X_3]],\quad
[X_2,[X_3,X_1]],\quad
[X_3,[X_1,X_2]],
\]
com soma zero por Jacobi. Os seis comutadores fora da diagonal permanecem e formam a base.

## 5. Verificação computacional

O script \`scripts/borromean_g3_g4_peripheral_basis.py\`:
- constrói os oito colchetes padrão de Lyndon;
- usa os termos líderes das três longitudes;
- calcula exatamente os seis colchetes \([X_j,\ell_i]\);
- confirma suas coordenadas e sinais;
- verifica que, após eliminar \(b_{123}\) e \(b_{132}\), os seis vetores restantes são os seis vetores unitários com sinais.

A aritmética é inteira e exata. A verificação computacional audita as expansões; a interpretação das longitudes e a comutação diagonal vêm da apresentação periférica/topológica já documentada.

## 6. Interpretação e limites

A camada \(G_3/G_4\), central em \(G/G_4\), pode ser descrita inteiramente por interações de ordem três entre um meridiano de uma componente e a longitude preferida de outra componente. A diagonal é anulada pela comutação dentro de cada toro periférico; as seis interações cruzadas são independentes.

Os sinais e a identificação nominal dos geradores dependem das convenções de orientação, basamento e ordenação das componentes. Uma mudança coerente dessas convenções pode trocar sinais ou permutar a base, sem alterar o fato estrutural de que as seis classes mistas formam uma base livre de posto seis.

Não se conclui que essas seis classes classifiquem o enlace completo, nem que o grupo completo seja nilpotente de classe três.

## 7. Referências

- C. Reutenauer, *Free Lie Algebras*, Oxford University Press — bases de Lyndon e bracketing padrão.
- W. Magnus, A. Karrass e D. Solitar, *Combinatorial Group Theory*, Dover — expansões de Magnus e série central inferior.
- J.-B. Meilhan, “Linking number and Milnor invariants”, https://arxiv.org/abs/1812.03319 — palavras de longitude para os borromeanos.
- Etapas 186–190 deste diário — apresentação reduzida, sistema periférico e auditoria integral dos graus dois e três.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 192 — estudar a ação por conjugação dos meridianos sobre \(G_3/G_4\), que só aparece no grau quatro, e verificar o que pode ser determinado sobre \(G_4/G_5\) a partir dos relatores periféricos e das identidades de Jacobi de peso quatro.
