# Etapa 583-CZ.3-AH.7.332 — prova por seis casos da classificação de incidência

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** classificação exaustiva AH.7.331.

## 1. Estrutura dos dois subconjuntos cobertores

Identifique os três geradores não redundantes por (1,2,3). A família dos subconjuntos cobertores é crescente: se (K) cobre os três elementos residuais, todo superconjunto de (K) também cobre.

Se exatamente dois dos oito subconjuntos cobrem, eles necessariamente são
\[
\{1,2\},\quad\{1,2,3\}
\]
após uma permutação dos geradores. De fato, o menor subconjunto cobertor não pode ter cardinalidade zero ou um, pois isso produziria pelo menos quatro cobertores; logo tem cardinalidade dois, e seu único superconjunto próprio é o conjunto total.

## 2. Forma dos três conjuntos de incidência

Para cada elemento residual (x_j), seja (D_j\subseteq\{1,2,3\}) o conjunto de geradores que o contêm.

Como ({1,2}) cobre, cada (D_j) intersecta ({1,2}). Assim,
\[
D_j\in\{1,2,12,13,23,123\}.
\]
Como ({1,3}) não cobre, algum elemento tem (D_j=\{2\}). Como ({2,3}) não cobre, algum elemento tem (D_j=\{1\}).

Permutando os três elementos residuais, podemos fixar
\[
D_1=\{1\},\qquad D_2=\{2\},
\]
e o terceiro conjunto (D_3) tem exatamente seis possibilidades:
\[
\{1\},\{2\},\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}.
\]

## 3. Tabela explícita dos seis casos

As seis escolhas essenciais são ordenadas por
\[
K=\varnothing,\{1\},\{2\},\{3\},\{1,3\},\{2,3\}.
\]
A tabela apresenta os rótulos (R(K)=\{x_j:K\cap D_j=\varnothing\}), codificados por máscaras de três bits na ordem (x_1,x_2,x_3).

| (D_3) | Rótulos na ordem acima | Distintos |
|---|---|---:|
| ({1}) | 7, 2, 5, 7, 2, 5 | 3 |
| ({2}) | 7, 6, 1, 7, 6, 1 | 3 |
| ({1,2}) | 7, 2, 1, 7, 2, 1 | 3 |
| ({1,3}) | 7, 2, 5, 3, 2, 1 | 5 |
| ({2,3}) | 7, 6, 1, 3, 2, 1 | 5 |
| ({1,2,3}) | 7, 2, 1, 3, 2, 1 | 4 |

Em todos os casos há no máximo cinco rótulos distintos. Isso dá uma prova combinatória por seis casos do limite obtido computacionalmente em AH.7.331.

## 4. Contagem das 90 configurações

Para um par cobertor fixado ({1,2}), cada uma das três posições pode receber um dos seis conjuntos permitidos, e é necessário que apareçam pelo menos uma vez ({1}) e ({2}). Por inclusão-exclusão:
\[
6^3-2\cdot5^3+4^3=30.
\]
Há três escolhas para o par cobertor único, totalizando (3\cdot30=90), em concordância com AH.7.331.

## 5. Conclusão e escopo

**Lema:** para três elementos residuais e três geradores não redundantes, se exatamente seis dos oito subconjuntos dos geradores são essenciais (equivalentemente, exatamente dois cobrem os três elementos sem o gerador redundante), então há no máximo cinco rótulos residuais distintos.

A demonstração é combinatória e exaustiva em seis casos, sem depender de busca aleatória. O lema formaliza o resultado AH.7.331.

A hipótese de exatamente seis subconjuntos essenciais é crucial. A etapa não demonstra que todo componente relevante de qualquer família admissível satisfaça essa hipótese, nem trata por si só a unicidade da fatia externa e todas as fibras da família de dez geradores. Portanto, o limite global do problema permanece aberto.

## 6. Verificação

O verificador `scripts/verify_stage583cz3ah7_332_symbolic_case_proof.py` confere a estrutura do par cobertor, as seis linhas de rótulos, a contagem por inclusão-exclusão e a concordância com a classificação AH.7.331. Três testes cobrem a tabela, a contagem e as duas configurações que atingem cinco rótulos.

**Estado:** prova finita por seis casos registrada; CI pendente.

## 7. CI, correção e homologação

A primeira execução [50035695244](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50035695244) executou o verificador principal com sucesso, mas os testes revelaram que a importação do verificador AH.7.331 dependia do diretório de execução. A importação foi corrigida para carregar o arquivo irmão por caminho absoluto relativo a `__file__`.

A execução posterior [50035723799](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50035723799) concluiu com sucesso: verificador e três testes passaram.

**AH.7.332 homologada pela CI.**
