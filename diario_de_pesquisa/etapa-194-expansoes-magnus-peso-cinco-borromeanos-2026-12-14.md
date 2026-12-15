# Etapa 194 — Expansões de Magnus exatas até peso cinco — 14/12/2026

## 1. Objetivo e convenções

Partimos da apresentação de três meridianos e três relatores da Etapa 186. Fixamos:
\[
E(m_i)=1+X_i,\qquad
E(m_i^{-1})=1-X_i+X_i^2-X_i^3+X_i^4-X_i^5+O(6).
\]
A multiplicação é no anel de séries formais não comutativas, truncado após grau cinco.

Escrevemos os relatores na ordem cíclica:
\[
R_i=g_i m_i g_i^{-1}m_i^{-1},
\]
onde
\[
\begin{aligned}
g_1&=m_2m_3^{-1}m_2^{-1}m_3,\\
g_2&=m_3m_1^{-1}m_3^{-1}m_1,\\
g_3&=m_1m_2^{-1}m_1^{-1}m_2.
\end{aligned}
\]
Essas palavras são exatamente os relatores reduzidos da Etapa 186, reagrupados como comutadores \(g_i m_i g_i^{-1}m_i^{-1}\).

## 2. Termos homogêneos de grau três

A expansão exata fornece:
\[
\begin{aligned}
R_1^{(3)}&=X_1X_2X_3-X_1X_3X_2-X_2X_3X_1+X_3X_2X_1,\\
R_2^{(3)}&=X_2X_3X_1-X_2X_1X_3-X_3X_1X_2+X_1X_3X_2,\\
R_3^{(3)}&=X_3X_1X_2-X_3X_2X_1-X_1X_2X_3+X_2X_1X_3.
\end{aligned}
\]
São precisamente:
\[
R_1^{(3)}=[X_1,[X_2,X_3]],\quad
R_2^{(3)}=[X_2,[X_3,X_1]],\quad
R_3^{(3)}=[X_3,[X_1,X_2]].
\]
Logo, a parte de grau três de \(R_1+R_2+R_3\), entendida como soma de polinômios homogêneos, é zero por Jacobi. Isso não significa que o produto de grupo \(R_1R_2R_3\) seja a palavra identidade.

## 3. Correções homogêneas de graus quatro e cinco

Cada relator tem 12 monômios não nulos no grau quatro e 30 no grau cinco; todos os coeficientes calculados são \(+1\) ou \(-1\). A expansão de \(R_1\) no grau quatro é:
\[
\begin{aligned}
R_1^{(4)}={}&-X_1X_2X_3X_1-X_1X_2X_3X_2
+X_1X_3X_2X_1+X_1X_3X_2X_2\\
&-X_1X_3X_2X_3+X_1X_3X_3X_2
-X_3X_2X_1X_1+X_3X_2X_3X_1\\
&-X_3X_2X_2X_1-X_3X_3X_2X_1
+X_2X_3X_1X_1+X_2X_3X_2X_1.
\end{aligned}
\]
A parte \(R_1^{(5)}\) tem 30 monômios; sua lista completa de palavras e coeficientes é impressa pelo script. As partes \(R_2^{(d)}\) e \(R_3^{(d)}\), para \(d=3,4,5\), são obtidas das partes anteriores pela permutação cíclica \(1\mapsto2\mapsto3\mapsto1\). O script verifica essa igualdade termo a termo, sem aproximação numérica.

Esses termos superiores não podem ser descartados quando se levantam dependências entre os termos iniciais dos relatores.

## 4. Produto dos relatores e levantamento da relação de Jacobi

Calculamos também \(E(R_1R_2R_3)\) até grau cinco. O termo homogêneo de grau três desaparece. O termo de grau quatro coincide exatamente com:
\[
-[X_1,R_2^{(3)}]+[X_2,R_1^{(3)}]
+[X_2,R_2^{(3)}]-[X_3,R_1^{(3)}].
\]
Assim, a dependência de Jacobi dos termos líderes produz uma relação de peso quatro, como já registrado na Etapa 192.

O produto \(R_1R_2R_3\) tem 66 monômios não nulos no termo homogêneo de grau cinco. Esse termo não é, por si só, uma nova relação inicial de peso cinco: antes de concluir isso, é necessário subtrair uma combinação apropriada de conjugados e produtos de relatores cujo termo inicial de grau quatro seja o acima. O resultado dessa eliminação é uma das tarefas centrais da etapa seguinte.

## 5. Verificação computacional

O script \`scripts/borromean_g5_magnus_expansion.py\`:
- constrói as palavras livres exatas \(R_i\) e suas inversas;
- calcula as expansões de Magnus até grau cinco com coeficientes inteiros;
- confirma os três termos iniciais de grau três;
- confirma 12 termos de grau quatro e 30 de grau cinco em cada relator;
- verifica a simetria cíclica dos três relatores em todos os graus calculados;
- calcula o produto \(R_1R_2R_3\), confirma o cancelamento de grau três e confere a fórmula de seu termo de grau quatro;
- imprime integralmente as partes homogêneas de grau cinco.

O cálculo é exato em \(\mathbb Z\). Ele verifica as expansões das palavras escolhidas; não determina sozinho o módulo inicial de todo o fecho normal dos relatores.

## 6. Conclusão e limites

Resultado fechado desta etapa: as expansões exatas dos relatores até grau cinco foram calculadas e auditadas, com simetria cíclica e levantamento de Jacobi conferidos.

Ainda não determinamos o submódulo completo de relações iniciais em grau cinco. Portanto:
\[
\boxed{\text{O posto e a estrutura de torção de }G_5/G_6
\text{ permanecem em aberto.}}
\]

Não confundimos a lista de termos homogêneos de um conjunto de relatores com uma apresentação completa do quociente graduado: o fecho normal e suas syzygies precisam ser tratados.

## 7. Referências

- W. Magnus, A. Karrass e D. Solitar, *Combinatorial Group Theory* — expansão de Magnus e grupos apresentados.
- C. Reutenauer, *Free Lie Algebras* — estrutura graduada e bases de Lie livres.
- Etapas 186, 192 e 193 deste diário — apresentação reduzida, relações de peso quatro e preparação do grau cinco.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 195 — eliminar explicitamente o termo de peso quatro do produto \(R_1R_2R_3\) por conjugados dos relatores, extrair o termo inicial de peso cinco resultante e compará-lo com as relações geradas por \([L_2,r_i]\) e pelos colchetes das relações de peso quatro.
