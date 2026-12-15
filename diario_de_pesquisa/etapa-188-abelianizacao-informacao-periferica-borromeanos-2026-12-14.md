# Etapa 188 — Abelianização e informação periférica dos borromeanos — 14/12/2026

## 1. Objetivo

Determinar as imagens homológicas dos meridianos e das longitudes preferidas, distinguir a longitude preferida de uma longitude associada a outro enquadramento e relacionar a abelianização com a informação nilpotente já obtida.

Escrevemos \(X_B=S^3\setminus\operatorname{Int}N(B)\) para o exterior dos borromeanos e \(G=\pi_1(X_B)\).

## 2. Abelianização do grupo do enlace

Para um enlace orientado com \(r\) componentes, Alexander duality (ou a apresentação de Wirtinger abelianizada) dá:
\[
H_1(X_L;\mathbb Z)\cong\mathbb Z^r,
\]
livremente gerado pelas classes dos meridianos \([m_1],\ldots,[m_r]\). Como \(H_1(X_L;\mathbb Z)\cong G/[G,G]\), temos, no caso dos borromeanos:
\[
G/G_2\cong\mathbb Z^3,\qquad G_2=[G,G].
\]
As três classes meridianas são uma base, não apenas um conjunto gerador.

## 3. Imagem homológica de uma longitude

Se \(\lambda_i\) é a longitude preferida da componente \(K_i\), sua imagem em \(H_1(X_L;\mathbb Z)\) é:
\[
[\lambda_i]=\sum_{j\ne i}\operatorname{lk}(K_i,K_j)[m_j].
\]
A longitude preferida é o paralelo de \(K_i\) com número de enlace próprio zero; os coeficientes dos outros meridianos são os números de enlace com as demais componentes.

Nos borromeanos:
\[
\operatorname{lk}(K_i,K_j)=0\quad(i\ne j).
\]
Logo:
\[
[\lambda_1]=[\lambda_2]=[\lambda_3]=0
\quad\text{em }H_1(X_B;\mathbb Z).
\]
Equivalentemente:
\[
\lambda_i\in G_2,\qquad i=1,2,3.
\]
A conclusão vale para as longitudes preferidas. Não se deve estendê-la automaticamente a um paralelo com enquadramento arbitrário.

## 4. Longitude preferida e enquadramento

No toro de fronteira \(T_i=\partial N(K_i)\), a classe do meridiano \(\mu_i\) e a classe da longitude preferida \(\lambda_i\) formam uma base de \(H_1(T_i;\mathbb Z)\cong\mathbb Z^2\). Um paralelo que percorre a componente uma vez pode ser escrito, em homologia do toro, como:
\[
[\lambda_i^{(f)}]=[\lambda_i]+f[\mu_i],
\qquad f\in\mathbb Z.
\]
Aqui \(f\) é o número inteiro de torções adicionais do enquadramento, segundo a convenção escolhida. Como o grupo fundamental do toro é abeliano, a mesma relação pode ser escrita multiplicativamente:
\[
\lambda_i^{(f)}=\lambda_i\mu_i^f
\]
para as classes periféricas baseadas, com caminhos de base fixados.

No complemento dos borromeanos:
\[
[\lambda_i^{(f)}]=f[m_i]\in H_1(X_B;\mathbb Z).
\]
Portanto, somente o enquadramento zero produz a longitude preferida de imagem homológica nula. Uma mudança de enquadramento não é inócua: ela acrescenta \(f\) vezes o meridiano na abelianização.

Terminologia: nesta pesquisa, “longitude” sem qualificador significa **longitude preferida** (zero-linking). “Longitude enquadrada” ou “paralelo enquadrado” designa a curva obtida após especificar o inteiro \(f\). Evitamos usar “longitude não enquadrada” como se fosse uma segunda curva canônica: a curva preferida já é definida pelo enquadramento zero.

## 5. O que a abelianização perde — e o quociente seguinte recupera

A abelianização não distingue o enlace borromeano do unlink de três componentes: ambos têm grupo abelianizado \(\mathbb Z^3\), e as longitudes preferidas têm imagem zero nesse quociente.

Mas isso não significa que as longitudes sejam trivializadas no grupo original. As etapas anteriores calcularam, com as convenções de orientação e basamento fixadas:
\[
\begin{aligned}
\lambda_1&\equiv[m_2,m_3]\pmod{G_3},\\
\lambda_2&\equiv[m_3,m_1]\pmod{G_3},\\
\lambda_3&\equiv[m_1,m_2]\pmod{G_3},
\end{aligned}
\]
onde \(G_3=[G,G_2]\) e \([x,y]=xyx^{-1}y^{-1}\). Essas são classes em \(G_2/G_3\), não igualdades literais de palavras no grupo livre.

Assim, a informação das longitudes dos borromeanos está invisível em \(G/G_2\), mas aparece no primeiro nível comutador \(G_2/G_3\). É precisamente o tipo de informação que a abelianização descarta.

## 6. Verificação computacional

O script \`scripts/borromean_abelianization.py\` representa as classes homológicas por vetores inteiros na base meridiana. Ele verifica:
- que a matriz de enlace dos borromeanos é nula;
- que as imagens das três longitudes preferidas são os vetores nulos;
- que os três meridianos são a base padrão de \(\mathbb Z^3\);
- que adicionar enquadramento \(f\) à longitude da componente \(i\) acrescenta exatamente \(f[m_i]\), para valores de teste positivos, negativos e zero.

É uma verificação aritmética exata das fórmulas homológicas. Não é uma prova independente de que os números de enlace dos borromeanos sejam zero; esse fato vem da análise diagramática já estabelecida.

## 7. Resultado e limites

**Demonstrado:**
1. \(G/G_2\cong\mathbb Z^3\), com base meridiana.
2. As longitudes preferidas têm imagem nula porque os números de enlace par a par são zero.
3. Um enquadramento \(f\) acrescenta \(f[m_i]\) à imagem homológica do paralelo.
4. A informação das longitudes preferidas reaparece em \(G_2/G_3\), conforme os cálculos das Etapas 182–183.

**Não demonstrado aqui:** uma classificação do enlace a partir de um quociente nilpotente finito. Os dados de um único nível não devem ser tratados como classificação completa.

## 8. Referências

- V. G. Kurlin, “Peripherally Specified Homomorphs of Link Groups”, Lema 2.2, para a base meridiana de \(H_1\) e a fórmula homológica das longitudes: https://kurlin.org/projects/homomorphs_link_groups.pdf.
- Adrien Rodau, “Multivariable Signatures, Genus Bounds and ...”, Lema 5.8, para a interpretação dos coeficientes das longitudes como números de enlace: https://ora.ox.ac.uk/objects/uuid:78ef4ee8-23fd-4f3e-8f4f-1a8e04c5abbe.
- J.-B. Meilhan, “Linking number and Milnor invariants”, para o cálculo diagramático dos borromeanos: https://arxiv.org/abs/1812.03319.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 189 — examinar \(G_2/G_3\) com mais precisão: base, independência das classes comutadoras, relações de Jacobi e o significado das três classes de longitude nesse módulo para o grupo dos borromeanos.
