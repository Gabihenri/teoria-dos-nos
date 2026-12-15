# Etapa 198 — Levantamentos filtrados das syzygies de Jacobi — 14/12/2026

## 1. Objetivo

Na Etapa 197, as seis dependências da matriz homogênea de peso cinco foram identificadas com as identidades de Jacobi. Agora levantamos cada uma para palavras do grupo livre e calculamos suas expansões de Magnus até grau seis.

A pergunta é se algum desses seis levantamentos produz uma relação inicial nova em peso cinco.

## 2. Levantamento em palavras do grupo

Fixamos o comutador de grupo:
\[
[a,b]=aba^{-1}b^{-1}.
\]
Para \(1\leq a<b\leq3\) e \(i\in\{1,2\}\), definimos:
\[
\begin{aligned}
T_1(a,b,i)&=[[m_a,m_b],R_i],\\
T_2(a,b,i)&=[m_a,[m_b,R_i]],\\
T_3(a,b,i)&=[m_b,[m_a,R_i]],\\
U_{a,b,i}&=T_1(a,b,i)\,T_2(a,b,i)^{-1}\,T_3(a,b,i).
\end{aligned}
\]
Cada \(U_{a,b,i}\) pertence ao fecho normal \(N\) dos relatores. De fato, \(R_i\in N\), e \(N\) é normal; logo os comutadores que contêm \(R_i\), inclusive os comutadores aninhados acima, pertencem a \(N\).

No graduado associado, os termos líderes de \(T_1,T_2,T_3\) são, respectivamente:
\[
[[X_a,X_b],r_i],\quad
[X_a,[X_b,r_i]],\quad
[X_b,[X_a,r_i]].
\]
A identidade de Jacobi cancela a combinação com sinais \(+,-,+\). O cálculo de Magnus verifica esse cancelamento diretamente nas palavras exatas.

## 3. Resultado exato até grau seis

Para os seis pares \((a,b,i)\), a expansão de \(E(U_{a,b,i})-1\) não tem monômios de graus um a cinco. O primeiro termo não nulo aparece no grau seis.

| \((a,b)\) | Relator | Suporte em grau seis | Maior módulo de coeficiente | Norma \(L^1\) |
|---|---:|---:|---:|---:|
| (1,2) | \(R_1\) | 50 | 2 | 60 |
| (1,2) | \(R_2\) | 50 | 2 | 60 |
| (1,3) | \(R_1\) | 50 | 2 | 60 |
| (1,3) | \(R_2\) | 48 | 1 | 48 |
| (2,3) | \(R_1\) | 48 | 1 | 48 |
| (2,3) | \(R_2\) | 50 | 2 | 60 |

“Suporte” é o número de palavras associativas de comprimento seis com coeficiente não nulo. A norma \(L^1\) é a soma dos módulos dos coeficientes. Em todos os seis casos o termo de grau seis é não nulo.

Portanto, os seis levantamentos explícitos das syzygies de Jacobi não produzem novas relações iniciais de peso cinco. Para essas seis syzygies específicas, o resíduo começa em peso seis.

## 4. Auditoria adicional do núcleo integral da Etapa 197

A matriz candidata da Etapa 196 tem 24 colunas e posto 18. A matriz formada apenas pelas últimas 18 colunas (índices 6 a 23) também tem posto 18.

Isso fornece uma prova direta da geração integral do núcleo pelas seis syzygies exibidas na Etapa 197: dada uma relação inteira entre as 24 colunas, subtraímos as seis syzygies com coeficientes iguais às coordenadas nas primeiras seis colunas. O resíduo fica suportado somente nas últimas 18 colunas; como essas colunas são independentes sobre \(\mathbb Q\), o resíduo é zero. Os coeficientes usados são inteiros, logo não aparece índice finito oculto.

Essa verificação fortalece a afirmação sobre o núcleo da matriz homogênea. Ela não resolve o módulo de syzygies filtradas dos relatores exatos em toda a sua generalidade.

## 5. A dependência global \(r_1+r_2+r_3=0\)

Há uma dependência adicional em nível dos três termos líderes de grau três:
\[
r_1+r_2+r_3=0.
\]
Seu levantamento por \(R_1R_2R_3\) tem termo de grau quatro não nulo. A Etapa 195 construiu corretores no fecho normal que cancelam esse termo e deixam \(Q^{(5)}\).

A Etapa 196 mostrou que \(Q^{(5)}\) pertence ao módulo candidato de posto 18. Assim, essa dependência global também não acrescenta uma direção independente de peso cinco dentro dos cálculos realizados.

## 6. Limites

Os resultados desta etapa fecham os levantamentos explícitos das seis syzygies de Jacobi da matriz candidata e reexaminam a dependência global usada na Etapa 195.

Ainda não provamos que essas sejam todas as syzygies relevantes da apresentação filtrada. Para uma conclusão sobre \(G_5/G_6\), precisamos controlar todas as combinações de conjugados dos relatores cujos termos iniciais de pesos três e quatro se cancelem, inclusive combinações que não sejam geradas pelas seis identidades de Jacobi escolhidas e pela dependência global.

Logo, não declaramos:
\[
G_5/G_6\cong\mathbb Z^{30},
\]
nem qualquer outro posto ou estrutura de torção para esse quociente.

## 7. Verificação computacional

O script \`scripts/borromean_g5_filtered_syzygies.py\` usa palavras livres e expansões de Magnus com coeficientes inteiros, truncadas no grau seis. Ele:
1. reconstrói os relatores exatos da Etapa 186;
2. forma os seis levantamentos \(U_{a,b,i}\);
3. verifica que os graus um a cinco desaparecem;
4. confirma que os seis termos de grau seis são não nulos;
5. informa o suporte, o maior módulo de coeficiente e a norma \(L^1\) de cada termo.

O cálculo foi executado com aritmética inteira exata. Ele verifica as seis palavras construídas, não substitui uma classificação de todas as syzygies filtradas.

## 8. Conclusão

Resultado demonstrado para os levantamentos construídos:
- as seis syzygies homogêneas de Jacobi admitem levantamentos explícitos no fecho normal;
- todos esses levantamentos têm ordem inicial seis;
- nenhum deles acrescenta uma relação inicial de peso cinco;
- a relação global \(Q^{(5)}\) da Etapa 195 está no módulo candidato de peso cinco;
- o módulo completo de relações iniciais em peso cinco continua sem prova de completude.

## 9. Próxima etapa

Etapa 199 — formular o problema como cálculo de bases de Gröbner não comutativas / completamento de uma apresentação filtrada: gerar consequências por multiplicação e conjugação, reduzir ambiguidades e verificar se aparecem novos elementos iniciais de peso cinco. O objetivo é transformar a lista de candidatos em um certificado de completude, ou encontrar um contraexemplo explícito.
