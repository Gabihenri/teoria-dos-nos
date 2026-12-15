# Etapa 213 — Redundância exata dos relatores por Hall–Witt — 15/12/2026

## 1. Resultado

A apresentação diagramática de três relatores da Etapa 186 reduz-se exatamente a uma apresentação de dois relatores. A relação que faltava não é consequência de uma comparação de termos iniciais: é consequência exata da identidade de Hall–Witt.

Usamos em todo o texto
\[
[u,v]=uvu^{-1}v^{-1}.
\]

## 2. Identificação dos meridianos

Faça a identificação
\[
a=m_2,\qquad b=m_1,\qquad c=m_3.
\]
Os três relatores da Etapa 186 são
\[
R_2=[[m_3,m_1^{-1}],m_2],\quad
R_1=[[m_2,m_3^{-1}],m_1],\quad
R_3=[[m_1,m_2^{-1}],m_3].
\]

Como \([u,v]^{-1}=[v,u]\), obtemos as identidades exatas no grupo livre:
\[
\begin{aligned}
R_2&=[a,[c,b^{-1}]]^{-1},\\
R_1&=[b,[a,c^{-1}]]^{-1},\\
R_3&=[c,[b,a^{-1}]]^{-1}.
\end{aligned}
\]
Não há conjugação adicional nem passagem a quociente nessa identificação.

## 3. Apresentação com dois relatores

Ben Aribi, Friedl e Herrmann, na prova da Proposição 6.2, dão a apresentação do grupo dos Borromeanos
\[
G=\langle a,b,c\mid
r=[a,[c,b^{-1}]],\ s=[b,[a,c^{-1}]]\rangle,
\]
e observam que, entre \(r,s\) e
\[
t=[c,[b,a^{-1}]],
\]
qualquer um dos três relatores é consequência dos outros dois. A justificativa indicada é a identidade de Hall–Witt, após a conjugação cíclica apropriada. Cada relator exprime a comutação entre o meridiano de uma componente e a longitude correspondente.

Pelas identidades da Seção 2, o conjunto \(\{R_2,R_1,R_3\}\) é, salvo inversão individual, exatamente \(\{r,s,t\}\). Logo, a apresentação da Etapa 186 é equivalente, sem mudar os geradores, a
\[
\boxed{
G=\langle m_2,m_1,m_3\mid
[m_2,[m_3,m_1^{-1}]],
[m_1,[m_2,m_3^{-1}]]
\rangle.
}
\]
O relator \(R_3\) é redundante na clausura normal de \(R_1,R_2\). Esta é uma equivalência exata de apresentações de grupos.

## 4. Compatibilidade com a apresentação mild de Suciu–Wang

A apresentação de Suciu–Wang, Exemplo 7.7, é escrita
\[
\langle x,y,z\mid
r_1=[x,[y,z]],\quad r_2=[z,[y,x]]\rangle.
\]
Aqui os colchetes na apresentação de grupo denotam comutadores de grupo; seus termos iniciais de Magnus são os colchetes da álgebra de Lie.

Para a apresentação da Seção 3, ponha \(A,B,C\) para as classes de Magnus de \(a,b,c\). Os termos iniciais de peso três são
\[
\operatorname{in}(r)=[A,[B,C]],\qquad
\operatorname{in}(s)=[B,[C,A]].
\]
A identidade de Jacobi dá
\[
[B,[C,A]]=[z,[y,x]]-[x,[y,z]]
\]
sob \(x=A,y=B,z=C\). Portanto, a segunda relação inicial é \(r_2-r_1\). A transformação de geradores do módulo de relações é unimodular sobre \(\mathbb Z\); os dois pares geram o mesmo ideal de Lie integral.

Assim, a apresentação diagramática reduzida tem exatamente os dois relatores de grupo exigidos, e seu ideal inicial integral é o ideal mild de Suciu–Wang. Isso fecha a ponte lógica usada nas Etapas 210–211: a apresentação de dois relatores é a do próprio grupo dos Borromeanos, não apenas uma apresentação de um grupo associado ou uma coincidência no graduado.

## 5. Classificação das afirmações

**Demonstrado por identidades de palavras livres:** a identificação de \(R_2,R_1,R_3\) com os inversos de \(r,s,t\), sob \((a,b,c)=(m_2,m_1,m_3)\).

**Resultado de grupo utilizado:** Hall–Witt implica que qualquer um de \(r,s,t\) é consequência dos outros dois; a fonte citada afirma isso explicitamente para os Borromeanos.

**Consequência:** a apresentação de três relatores da Etapa 186 pode ser reduzida a dois relatores exatos. A mildness e a classificação das camadas da série central inferior ficam conectadas à apresentação diagramática, não apenas ao ideal inicial.

**Limite:** esta etapa não calcula novas informações periféricas além de identificar os três relatores como as relações meridiano-longitude já presentes na apresentação. As palavras das longitudes continuam dependentes dos basamentos fixados nas etapas 179–188.

## 6. Auditoria computacional

O script `scripts/borromean_hall_witt_redundancy.py` representa palavras no grupo livre por sequências de letras com expoentes \(\pm1\), reduz cancelamentos adjacentes e verifica:
1. as três fatorações de \(R_2,R_1,R_3\);
2. as identidades exatas \(R_2=r^{-1}\), \(R_1=s^{-1}\), \(R_3=t^{-1}\);
3. a permutação cíclica dos relatores;
4. a mudança unimodular \((r_1,r_2)\mapsto(r_1,r_2-r_1)\) no módulo de relações de Lie.

O script verifica manipulação exata de palavras e a álgebra linear integral. A redundância do terceiro relator decorre de Hall–Witt e da apresentação publicada, não de uma busca numérica por produtos de conjugados.

## 7. Referências

- F. Ben Aribi, S. Friedl e G. Herrmann, “The leading coefficient of the \(L^2\)-Alexander torsion”, *Annales de l’Institut Fourier* 72 (2022), no. 5, 1993–2035, Proposição 6.2 e prova; DOI: 10.5802/aif.3509. A prova apresenta \(r,s,t\), afirma a redundância cíclica e identifica as relações meridiano-longitude.
- A. I. Suciu e H. Wang, “Cup products, lower central series, and holonomy Lie algebras”, *Journal of Pure and Applied Algebra* 223 (2019), 3359–3385, Teorema 7.2 e Exemplo 7.7; arXiv:1701.07768.
- D. J. Robinson, *A Course in the Theory of Groups*, 2nd ed., Springer, §5.1, para cálculo de comutadores e identidade de Hall–Witt.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 214 — auditar de ponta a ponta a aplicação de mildness à apresentação agora identificada: conferir a ordem monomial, os termos líderes dos dois relatores exatos, ausência de sobreposições, a transformação unimodular dos termos iniciais e a fórmula de Hilbert. O objetivo é deixar um certificado autocontido, independente de qualquer ambiguidade de convenção.
