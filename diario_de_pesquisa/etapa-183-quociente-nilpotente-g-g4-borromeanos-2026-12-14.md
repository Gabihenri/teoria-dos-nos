# Etapa 183 — O quociente nilpotente \(G/G_4\) dos borromeanos — 14/12/2026

## 1. Objetivo e convenções

Estudar a passagem do quociente de classe dois \(G/G_3\) para o quociente de classe três \(G/G_4\), com
\[
G=\pi_1(S^3\setminus L),\qquad L=B_1\cup B_2\cup B_3.
\]
A série central inferior é \(G_1=G\), \(G_{q+1}=[G,G_q]\). O comutador é
\[
[x,y]=xyx^{-1}y^{-1}.
\]
Seja \(F=F(m_1,m_2,m_3)\) o grupo livre dos meridianos escolhidos.

A apresentação de Milnor para \(G/G_q\) será usada na forma
\[
G/G_q\cong
\langle m_1,m_2,m_3\mid [m_i,\ell_i],F_q\rangle,
\]
onde \(\ell_i\) representa a longitude preferida no quociente considerado. Para \(q=4\), basta conhecer cada longitude módulo \(F_4\); os relatores \([m_i,\ell_i]\) são considerados módulo \(F_4\).

## 2. O que os resultados anteriores fornecem

Os números de enlace par a par dos borromeanos são zero, então cada longitude pertence à segunda etapa da série central:
\[
\lambda_i\in G_2.
\]
A Etapa 182 estabeleceu, no quociente de classe dois, a forma cíclica das classes das longitudes. Com uma escolha coerente de orientação, ordenação e basamento, podemos escrever seus termos líderes como
\[
\begin{aligned}
\ell_1&\equiv [m_2,m_3]\pmod{F_3},\\
\ell_2&\equiv [m_3,m_1]\pmod{F_3},\\
\ell_3&\equiv [m_1,m_2]\pmod{F_3}.
\end{aligned}
\]
Se uma convenção global diferente inverter algum sinal, a relação de comutação correspondente continua impondo o mesmo anulamento no grau três. A identificação exata dos sinais exige manter a mesma escolha de basamento e orientação em todas as componentes.

## 3. Relações de peso três

Como \(\ell_i\in F_2\), os reladores \([m_i,\ell_i]\) têm peso pelo menos três. Modulo \(F_4\), somente o termo de peso dois da longitude contribui. No anel de Lie graduado associado à série central inferior, as relações líderes são:
\[
\begin{aligned}
r_1&=[X_1,[X_2,X_3]],\\
r_2&=[X_2,[X_3,X_1]],\\
r_3&=[X_3,[X_1,X_2]].
\end{aligned}
\]
Aqui o colchete é o comutador de Lie \([A,B]=AB-BA\) na álgebra associativa não comutativa.

Pela identidade de Jacobi,
\[
[X_1,[X_2,X_3]]+
[X_2,[X_3,X_1]]+
[X_3,[X_1,X_2]]=0.
\]
Portanto, as três relações cíclicas não são independentes: seu espaço de relações tem dimensão dois.

## 4. Cálculo de posto no grau três

A parte homogênea de grau três da álgebra de Lie livre sobre três geradores tem posto dado pela fórmula de Witt:
\[
\operatorname{rank} L_3(3)
=\frac{1}{3}(3^3-3)=8.
\]
As relações cíclicas acima geram um subgrupo de posto dois. Logo, o quociente graduado de grau três tem posto
\[
\operatorname{rank}(G_3/G_4)=8-2=6,
\]
sob a apresentação nilpotente de Milnor e as classes de longitude usadas nesta etapa.

O script scripts/borromean_class3_relations.py verifica em aritmética exata:
- a identidade cíclica de Jacobi;
- o posto racional dois das três relações;
- que o máximo divisor comum dos menores \(2\times2\) das duas primeiras colunas é um, confirmando que a rede de relações de grau três é primitiva e não introduz torção;
- o posto oito da parte de grau três da álgebra de Lie livre, pela fórmula de Witt;
- o posto seis do quociente.

A verificação computacional confirma o cálculo linear das relações líderes. A identificação topológica das longitudes continua dependente da apresentação e das convenções previamente auditadas.

## 5. Perfil dos primeiros quocientes graduados

Os resultados até o grau três ficam:
\[
\begin{array}{c|c|c}
\text{grau}&\text{objeto}&\text{posto}\\
1&G_1/G_2&3\\
2&G_2/G_3&3\\
3&G_3/G_4&6
\end{array}
\]
O quociente \(G/G_4\) é nilpotente de classe no máximo três e tem, nesta descrição, abelianização de posto três, camada de grau dois de posto três e camada de grau três de posto seis.

A diferença em relação a \(G/G_3\) é que os comutadores de peso dois deixam de ser centrais: seus comutadores com meridianos podem sobreviver na camada de peso três, sujeitos às duas relações independentes acima.

## 6. Limites e ressalvas

1. O resultado de posto seis é uma conclusão sobre o grau três do quociente nilpotente apresentado, não uma descrição completa do grupo \(G\).
2. Não se deve inferir que \(G/G_4\) seja livre nilpotente de classe três: as duas relações independentes de peso três o distinguem do grupo livre nilpotente correspondente.
3. O posto seis depende de usar as três classes cíclicas de longitude dos borromeanos. A Etapa 179 calculou uma longitude explicitamente; as outras duas são obtidas pela simetria cíclica do enlace, após compatibilizar as convenções. Uma auditoria diagramática componente a componente ainda pode fortalecer essa parte.
4. A prova de que a rede de relações é primitiva foi verificada por menores inteiros no modelo da álgebra associativa; isso não substitui a demonstração da apresentação topológica.
5. Não se reivindica originalidade ou prioridade. Bibliografia preliminar e não exaustiva.

## 7. Referências

- C. W. Davis, M. Nagel, P. Orson e M. Powell, “Surface Systems and Triple Linking Numbers”, *Indiana University Mathematics Journal* 69 (2020), 2505–2546, Teorema 6.1, apresentação de Milnor para quocientes da série central inferior. https://www.maths.gla.ac.uk/~mpowell/Milnor-invariants-pub.pdf
- J.-B. Meilhan, “Linking number and Milnor invariants”, arXiv:1812.03319, seção 3 e Exemplo 3.6. https://arxiv.org/abs/1812.03319
- W. Magnus, A. Karrass e D. Solitar, *Combinatorial Group Theory*, Dover, 1976, capítulos sobre séries centrais e grupos livres.
- P. Hall, *The Theory of Groups*, Macmillan, 1959, para comutadores e séries centrais.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 184 — auditoria componente a componente das três longitudes dos borromeanos no mesmo sistema de basamento, verificando os sinais das relações de peso três e a compatibilidade com a identidade de Jacobi.
