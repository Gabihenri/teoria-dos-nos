# Etapa 583-CZ.3-AH.7.293 — auditoria exata do bloco de um par C4 em 4×4

**Data:** 17/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Pergunta e tentativa de emparelhamento

Fixem-se dois geradores \(A,B\) com \(|A\cap B|\ge2\). Uma ideia natural seria emparelhar as quatro escolhas locais
\[
T,\quad T\cup A,\quad T\cup B,\quad T\cup A\cup B
\]
por uma colisão de suas uniões.

A ideia falha em geral: para \(T=\varnothing\), se \(A\) e \(B\) são incomparáveis e não vazios, as quatro uniões podem ser distintas:
\[
\varnothing,\ A,\ B,\ A\cup B.
\]
Logo, a presença de \(C_4\) por si só não cria uma colisão dentro desse bloco de quatro escolhas.

## 2. Contraexemplo explícito conectado

No universo \(L=\{1,2,3,4\}\), considere
\[
A=\{1,2,3\},\quad B=\{1,2,4\},\quad
C=\{3,4\},\quad D=\{1,4\}.
\]
O grafo de sobreposição é conectado, a união cobre \(L\), e \(A\cap B=\{1,2\}\), portanto há um \(C_4\) no grafo de incidência.

As quatro uniões locais de \(A,B\), com \(T=\varnothing\), são distintas. Entretanto, o semirreticulado completo tem
\[
\mu(A,B,C,D)=7.
\]
O exemplo refuta a versão local ingênua, mas não refuta a conjectura global \(\mu\le 2^{m-1}\).

## 3. Censo exato 4×4

Foi enumerada toda família de quatro geradores não vazios distintos sobre quatro elementos, sem ordenar os geradores. O total bruto é \(\binom{15}{4}=1365\). Foram retidas as famílias cuja união cobre o universo e cujo grafo de sobreposição é conectado.

Resultados:
| Quantidade | Resultado |
|---|---:|
| Famílias conectadas e coberturas | 1.094 |
| Dentre elas, famílias com \(C_4\) | 887 |
| Com \(C_4\) e bloco vazio de quatro uniões distintas para algum par | 375 |
| Máximo de \(\mu\) entre todas as famílias com \(C_4\) | 8 |
| Máximo de \(\mu\) entre as 375 famílias com bloco local de quatro uniões distintas | 7 |

Assim, em dimensão 4, a desigualdade conjecturada \(\mu\le 2^{m-1}=8\) vale para todas as 887 famílias conectadas com \(C_4\) examinadas. Além disso, o subgrupo que mais diretamente derrota o emparelhamento local tem máximo estrito 7.

Este é um censo exato finito de famílias com geradores distintos; não abrange multiconjuntos com repetições. Não deve ser confundido com o censo 6×6 anterior, que tratou multiconjuntos.

## 4. Implementação reproduzível

- \`scripts/verify_stage583cz3ah7_293_m4_c4_pair_block_audit.py\`
- \`scripts/tests/test_stage583cz3ah7_293_m4_c4_pair_block_audit.py\`
- \`.github/workflows/verify-stage583cz3ah7-293.yml\`

O script calcula a conectividade, o indicador \(C_4\), o número exato de uniões e a existência de um bloco local com quatro imagens distintas. As asserções verificam as contagens e o contraexemplo explícito.

## 5. Consequência para a estratégia

O emparelhamento não pode ser feito isoladamente no bloco de escolhas de \(A,B\). O censo sugere uma possibilidade mais refinada: quando o bloco local tem quatro imagens distintas, as colisões necessárias para reduzir \(\mu\) podem surgir ao incorporar os geradores restantes. O limite 7 observado na subclasse 4×4 é compatível com essa leitura, mas não demonstra um mecanismo geral.

Próxima tentativa: classificar as fibras de \(\Phi(S)=\bigcup_{i\in S}B_i\) por sua interseção com os dois índices do par C4, e medir quais padrões de escolhas dos outros geradores forçam colisões cruzadas entre blocos diferentes.

## 6. Estado científico

**Refutado:** argumento de que todo par \(A,B\) com interseção de tamanho pelo menos 2 gera automaticamente uma colisão entre as quatro escolhas locais para \(T=\varnothing\).

**Verificado computacionalmente:** censo 4×4 de famílias distintas, conectadas e cobridoras; máximo 8 entre famílias com \(C_4\); máximo 7 na subclasse com bloco local de quatro imagens distintas.

**Em aberto:** prova geral de \(C_4>0\Rightarrow\mu\le2^{m-1}\), especialmente com geradores repetidos, e classificação das colisões cruzadas.

## 7. CI e homologação

A execução inicial \`50014932081\` foi disparada pelo commit que introduziu o workflow, antes da atualização das expectativas no script e no teste; por isso, executou a versão intermediária do censo. A revisão do log identificou a divergência de contagem total de famílias conectadas/cobridoras, e o código foi corrigido para \(1094\).

A execução posterior [\`50015001012\`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50015001012) foi concluída com sucesso no commit \`cf4c7cdf1d6bc38e30cf131c909fef146e21947f\`: censo exato e testes unitários aprovados. A CI valida a enumeração finita e o contraexemplo local, não a conjectura geral.
