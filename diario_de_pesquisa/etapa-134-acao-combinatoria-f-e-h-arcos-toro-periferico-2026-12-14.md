# Etapa 134 — Ação combinatória de f e h nos arcos do toro periférico — 14/12/2026

## 1. Pergunta

A Etapa 133 deduziu, no modelo afim, que \(f^2\) é uma translação de ordem dois na direção longitudinal. Esta etapa verifica essa conclusão diretamente na triangulação ideal de dois tetraedros de Kang–Rubinstein e calcula a permutação de todos os tipos de arco sob \(f^2\) e \(h\).

## 2. Dados primários

Kang–Rubinstein, §5, Figuras 6–9 e Tabela 1, estabelecem:
\[
D_4=\langle f,h\mid f^4=h^2=1,\ hfh^{-1}=f^{-1}\rangle.
\]
Na numeração dos oito vértices ideais da Figura 6:
\[
f=(1234)(5876),\qquad h=(15)(26)(37)(48).
\]

Os autores identificam os tipos de arco da Figura 8 e dão a ação de \(f,h\) na Tabela 1. A convenção é: a letra indica a face que contém o arco normal e o índice indica o vértice cortado pelo arco.

A tabela tem dois blocos, um para os tipos associados ao tetraedro \(T\) e outro para \(T'\). Transcrevemos abaixo as imagens de \(f\) e \(h\), mantendo os rótulos originais.

Fonte primária:
- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, pp. 253–254, Figuras 6–9 e Tabela 1. https://arxiv.org/abs/math/0410541

## 3. Ação de f² nos 24 tipos de arco

Compondo duas vezes a linha de \(f\) da Tabela 1, obtemos:
\[
\begin{aligned}
&A_1\leftrightarrow B_3,\quad A_2\leftrightarrow B_4,\quad
A_4\leftrightarrow B_2,\\
&C_1\leftrightarrow D_3,\quad C_2\leftrightarrow D_4,\quad
C_3\leftrightarrow D_1,\\
&A_5\leftrightarrow B_7,\quad A_6\leftrightarrow B_8,\quad
A_8\leftrightarrow B_6,\\
&C_5\leftrightarrow D_7,\quad C_7\leftrightarrow D_5,\quad
C_8\leftrightarrow D_6.
\end{aligned}
\]
São 12 transposições, sem tipo de arco fixo. A ação é involutiva, como deve ocorrer para \(f^2\).

## 4. Verificação independente na curva longitudinal

Kang–Rubinstein escolhem a curva
\[
L=A_1C_5B_3D_7
\]
como representante da longitude, com classe homológica \((0,1)\). Pela permutação calculada:
\[
f^2(L)=B_3D_7A_1C_5.
\]
O lado direito é a mesma curva, com a sequência de quatro arcos deslocada ciclicamente em duas posições.

Como \(f^2\) tem ordem dois e atua sem fixar os tipos de arco dessa subdivisão, sua restrição a \(L\) é a involução livre da curva: o quociente de \(L\) por essa ação tem grau dois. Isso é compatível com a meia-volta longitudinal obtida na Etapa 133.

A identificação de \(L\) como longitude e de \(f^2(L)=L\) também fornece uma verificação combinatória de que a translação periférica ocorre ao longo da direção longitudinal, e não de uma direção transversal à curva \(L\).

## 5. Ação de h nos tipos de arco

A composição direta das duas linhas de \(h\) na Tabela 1 dá:
\[
\begin{aligned}
&A_1\leftrightarrow A_5,\quad A_2\leftrightarrow A_6,\quad
A_4\leftrightarrow A_8,\\
&B_2\leftrightarrow B_6,\quad B_3\leftrightarrow B_7,\quad
B_4\leftrightarrow B_8,\\
&C_1\leftrightarrow D_5,\quad C_2\leftrightarrow D_6,\quad
C_3\leftrightarrow D_7,\\
&D_1\leftrightarrow C_5,\quad D_3\leftrightarrow C_7,\quad
D_4\leftrightarrow C_8.
\end{aligned}
\]
Nenhum dos 24 rótulos de arco é preservado individualmente por \(h\).

A mesma fonte informa que a longitude \(L=A_1C_5B_3D_7\) é enviada por \(h\) à curva \(A_5D_1B_7C_3\), que percorre a longitude com orientação oposta. Também informa que o meridiano representado por \(M=A_4\) é enviado a \(A_8\), com orientação oposta. Portanto, \(h\) atua por \(-1\) nos dois geradores homológicos periféricos, confirmando \(h_*=-I\).

## 6. O que a tabela prova e o que não prova

A Tabela 1 fornece uma ação combinatória real sobre os tipos de arcos normais da triangulação. Ela permite:
- calcular a permutação de \(f^2\) em todos os 24 tipos;
- verificar que a curva longitudinal escolhida é preservada setwise por \(f^2\);
- verificar que \(h\) reverte as classes de meridiano e longitude;
- confirmar que \(f^2\) e \(h\) comutam nos tipos de arco, conforme a relação de grupo.

Mas os rótulos \(A_i,B_i,C_i,D_i\) são tipos de arcos em faces dos tetraedros, não os quatro pontos fixos da involução na torus cusp. A tabela não identifica os pontos fixos como vértices ou pontos nomeados da subdivisão, nem fornece uma correspondência com os quatro extremos da esfera do tangle quociente.

Em particular, “nenhum tipo de arco é fixado” não significa que \(h\) não tenha pontos fixos no toro: pontos fixos podem estar no interior de células ou depender das identificações de fronteira entre as faces. A análise da localização dos quatro pontos exige reconstruir explicitamente o toro cusp como complexo celular e as identificações das faces.

## 7. Cuidado com a identificação da involução

Kang–Rubinstein usam \(h\) como um dos geradores da apresentação diedral do grupo de simetrias e fornecem sua ação na triangulação. O artigo não identifica essa escolha, por si só, com uma das duas classes de inversões fortes nomeadas por Snape nem com a involução específica usada na entrada \(T_{4_1}\) de KWZ/kht++.

Assim, o resultado desta etapa é válido para a simetria \(h\) da triangulação de Kang–Rubinstein. A identificação com uma strong inversion específica permanece uma etapa separada.

## 8. Resultado e classificação

- **Fato publicado:** a apresentação diedral, as permutações dos oito vértices e a Tabela 1 de ações de \(f,h\) nos tipos de arco.
- **Cálculo direto:** \(f^2\) troca os 24 tipos de arco em 12 pares explicitados acima.
- **Verificação:** \(f^2\) preserva setwise a curva longitudinal \(L\), deslocando ciclicamente sua sequência de quatro arcos em duas posições.
- **Fato publicado e confirmado:** \(h\) reverte meridiano e longitude, logo sua ação homológica é \(-I\).
- **Não determinado:** localização combinatória exata dos quatro pontos fixos de \(h\) no toro cusp.
- **Não determinado:** emparelhamento dos quatro pontos fixos pelos dois arcos fixos da inversão no exterior do nó.
- **Não determinado:** identificação de \(h\) com a strong inversion específica usada por KWZ/kht++.
- **Sem alegação de originalidade ou prioridade.**

## 9. Próximo passo

A Etapa 135 deve reconstruir o complexo celular do toro periférico a partir das oito faces truncadas e das identificações de face da Figura 6. Sobre esse complexo, será necessário construir o mapa pontual induzido por \(h\), localizar seus quatro pontos fixos e determinar como \(f^2\) os emparelha. Só então poderemos traduzir a ação para os extremos do tangle.

## 10. Referências

- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5, pp. 253–255, Figuras 6–9 e Tabela 1. https://arxiv.org/abs/math/0410541
- M. Snape, *Homological Invariants of Strongly Invertible Knots*, University of Glasgow, 2018, §§1.1–1.2. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), §7.6. https://doi.org/10.1112/S0010437X24007152
- Diário de pesquisa, Etapas 131–133.
