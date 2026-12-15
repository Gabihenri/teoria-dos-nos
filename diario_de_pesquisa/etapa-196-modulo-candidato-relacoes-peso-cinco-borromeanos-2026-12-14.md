# Etapa 196 — Módulo candidato de relações de peso cinco — 14/12/2026

## 1. Objetivo

Construímos uma família sistemática de relações homogêneas de grau cinco a partir dos termos líderes de graus três e quatro já calculados. A meta é medir seu posto e sua estrutura integral, sem confundir essa família com o ideal inicial completo do fecho normal.

Mantemos a ordem \(1<2<3\), o colchete associativo \([A,B]=AB-BA\) e a base de Lyndon padrão.

## 2. Famílias de relações

Os termos líderes dos três relatores satisfazem \(r_3=-r_1-r_2\). Tomamos:
\[
r_1=[X_1,[X_2,X_3]],\qquad
r_2=[X_2,[X_3,X_1]].
\]
Uma base de \(L_2(3)\) é:
\[
u_{12}=[X_1,X_2],\quad
u_{13}=[X_1,X_3],\quad
u_{23}=[X_2,X_3].
\]
A família de grau cinco do primeiro tipo é:
\[
[u_{ab},r_i],\qquad ab\in\{12,13,23\},\quad i\in\{1,2\}.
\]
São seis vetores.

Para o segundo tipo, usamos as seis relações de grau quatro:
\[
s_{j,i}=[X_j,r_i],\qquad j\in\{1,2,3\},\quad i\in\{1,2\}.
\]
Tomamos os dezoito colchetes:
\[
[X_k,s_{j,i}],\qquad k,j\in\{1,2,3\},\quad i\in\{1,2\}.
\]
A matriz total possui 24 colunas e 48 linhas, uma para cada palavra de Lyndon de comprimento cinco.

## 3. Resultado linear e integral

A aritmética exata fornece:
\[
\boxed{\operatorname{rank}_{\mathbb Q} M=18.}
\]
Logo, há seis dependências racionais entre os 24 geradores candidatos.

Além disso, identificamos um menor \(18\times18\) com determinante \(+1\). Isso implica que a rede gerada por essas colunas é primitiva no grupo abeliano livre ambiente \(\mathbb Z^{48}\): o quociente de \(\mathbb Z^{48}\) por esse módulo candidato não tem torção.

O menor usa as colunas, na ordenação do script:
\[
0,1,\ldots,11,14,15,16,17,22,23,
\]
e as linhas correspondentes às palavras:
\[
\begin{gathered}
11123,11132,11232,11233,11322,11323,\\
12123,12132,12313,12322,12323,12332,\\
12333,13132,13222,13223,13232,13233.
\end{gathered}
\]

## 4. Relação levantada na Etapa 195

Reconstruímos a palavra exata \(Q\) da Etapa 195. Seu termo inicial de grau cinco foi convertido para a base de Lyndon e comparado com a matriz acima.

A relação pertence ao módulo candidato por uma combinação inteira. Para as 18 colunas independentes selecionadas, os coeficientes são:
\[
(1,0,0,1,-1,0,0,0,0,1,0,0,-1,-1,1,0,0,0).
\]
A igualdade foi conferida em todas as 48 coordenadas, não apenas nas linhas do menor.

Portanto, a relação de peso cinco da Etapa 195 não aumenta o posto da família candidata.

## 5. Verificação reproduzível

O script \`scripts/borromean_g5_candidate_module.py\`:
1. enumera as 48 palavras de Lyndon de comprimento cinco;
2. constrói os seis vetores \([L_2,r_i]\);
3. constrói os dezoito vetores \([X_k,s_{j,i}]\);
4. calcula coordenadas integrais na base de Lyndon;
5. calcula o posto por eliminação exata sobre \(\mathbb Q\);
6. verifica o menor unimodular de ordem 18;
7. reconstrói \(Q\) da Etapa 195 e confere sua expressão inteira nas colunas selecionadas.

O script usa somente a biblioteca padrão do Python e aritmética inteira/racional exata.

## 6. Limite matemático essencial

O resultado é sobre o módulo gerado pelas famílias especificadas, não sobre todo o ideal inicial do fecho normal. Ainda falta provar que toda relação inicial de peso cinco surge dessas duas famílias e das elevações de syzygies já consideradas.

Em particular, uma combinação de conjugados e relatores cujos termos de graus três e quatro se cancelem pode produzir uma nova direção de grau cinco que não esteja automaticamente na família listada. A relação da Etapa 195 foi testada e é redundante em relação a ela, mas isso não resolve todas as possíveis syzygies.

Assim, não concluímos:
\[
\operatorname{rank}(G_5/G_6)=48-18.
\]
Esse valor seria válido somente depois de provar a completude do módulo de relações de peso cinco. Também não afirmamos que \(G_5/G_6\) seja livre.

## 7. Conclusão

Resultado fechado:
- módulo candidato: posto 18;
- módulo candidato: rede primitiva;
- relação da Etapa 195: pertence integralmente ao módulo candidato;
- ideal inicial completo em peso cinco: ainda não classificado;
- \(G_5/G_6\): permanece em aberto.

## 8. Referências

- C. Reutenauer, *Free Lie Algebras* — bases de Lyndon e álgebra de Lie livre.
- W. Magnus, A. Karrass e D. Solitar, *Combinatorial Group Theory* — expansões de Magnus e grupos apresentados.
- Etapas 186 e 190–195 deste diário — apresentação periférica, relações graduadas e levantamento explícito de Jacobi.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 197 — analisar o módulo de syzygies da apresentação filtrada: determinar todas as dependências entre os 24 geradores candidatos e estudar quais combinações podem levantar novas relações iniciais de peso cinco. A prova de completude deve vir antes de qualquer conclusão sobre \(G_5/G_6\).
