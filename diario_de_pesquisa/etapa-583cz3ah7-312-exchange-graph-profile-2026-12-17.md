# Etapa 583-CZ.3-AH.7.312 — perfil completo do grafo de trocas e da fibra superior

**Data:** 17/12/2026  
**Branch:** main  
**Base:** testemunha mínima 6×6 da AH.311.

## 1. Objetivo

A AH.311 encontrou quatro coberturas i-essenciais formando um ciclo C4. Esta etapa audita toda a fibra superior e o grafo completo de trocas, para separar o ciclo essencial da topologia global do espaço de coberturas.

A família, em máscaras no universo de seis elementos, é:
\[
(B_1,\ldots,B_6)=(16,8,32,27,33,61).
\]
A fibra dupla inferior é Y=57, com representantes 19 e 23. O índice redundante é i=3, I=23, e Z=59.

## 2. Fibra superior completa

A enumeração de todos os 64 subconjuntos dos índices mostra:
\[
\boxed{\Phi^{-1}(Z)=
\{12,13,14,15,24,25,26,27,28,29,30,31\}.}
\]
Todos esses representantes usam a mesma e única fatia externa J=8 (índice de gerador 4). Assim, a decomposição por fatias da AH.307 é particularmente rígida nesta testemunha: a fibra inteira de Z coincide com a fatia externa única, com doze coberturas internas.

As doze coberturas internas são:
\[
\mathcal K_J=
\{4,5,6,7,16,17,18,19,20,21,22,23\}.
\]

## 3. Grafo completo de trocas

No grafo induzido por \(\mathcal K_J\), dois vértices são adjacentes quando diferem em exatamente um índice.

Resultado exato:
- 12 vértices;
- 20 arestas;
- grafo conexo;
- oito vértices de grau 3;
- quatro vértices de grau 4.

O número ciclomático do grafo completo é:
\[
\beta_1=|E|-|V|+1=20-12+1=\boxed{9}.
\]
Portanto o espaço total de coberturas tem muito mais ciclos do que o subgrafo essencial.

## 4. Subgrafo i-essencial

Como na AH.311:
\[
\mathcal E_J=\{4,5,6,7\}.
\]
As únicas arestas induzidas são:
\[
(4,5),(4,6),(5,7),(6,7).
\]
Cada vértice tem grau exatamente dois. Logo:
\[
\boxed{\beta_1(\mathcal E_J)=4-4+1=1,}
\]
e o subgrafo essencial é exatamente um C4, sem diagonais.

A distinção é importante: o grafo completo tem ciclo-rank 9, mas a seleção essencial tem ciclo-rank 1. O C4 essencial é uma estrutura específica dentro de uma região muito mais rica de trocas.

## 5. Perfil global de multiplicidades

A enumeração de todas as fibras da aplicação \(\Phi\) fornece:
| Tamanho da fibra | Número de uniões |
|---:|---:|
| 1 | 8 |
| 2 | 4 |
| 4 | 1 |
| 12 | 1 |
| 16 | 2 |

A soma ponderada é 64, como deve ocorrer porque existem 64 subconjuntos de índices.

A energia de colisões e o déficit:
\[
D=4,\qquad P=492,\qquad P-D=488.
\]
A fibra Z de tamanho 12 contribui 99 para P; as duas fibras de tamanho 16 contribuem 195 cada; a fibra de tamanho 4 contribui 3. Portanto:
\[
P=99+195+195+3=492.
\]

## 6. Conclusões e limites

**Demonstrado por enumeração exata da testemunha:** a fibra superior inteira; unicidade da fatia externa; grafo completo com 12 vértices e 20 arestas; grafo essencial induzido C4; ciclo-rank 9 do grafo completo e 1 do essencial; histograma de fibras e valores P,D.

**Interpretação:** o ciclo essencial não é explicado por escassez de coberturas: ele está imerso em um grafo de trocas conectado e com nove ciclos independentes. A seleção i-essencial retém apenas um desses ciclos.

**Não demonstrado:** que C4 essencial implique fibra superior de tamanho 12, ou P−D grande em toda família. Esses números pertencem à testemunha específica e não são um teorema universal.

## 7. Artefatos

- Verificador: scripts/verify_stage583cz3ah7_312_exchange_graph_profile.py
- Testes: scripts/tests/test_stage583cz3ah7_312_exchange_graph_profile.py
- Workflow: .github/workflows/verify-stage583cz3ah7-312.yml

## 8. Próxima etapa AH.7.313

Investigar se o ciclo essencial pode ser isolado do restante do grafo de trocas:
1. procurar outras famílias 6×6 com C4 essencial e diferentes valores de n_Z;
2. procurar C4 essencial com grau externo mínimo e máximo;
3. testar se o subgrafo essencial pode ter dois ciclos ou vértices de grau maior que dois;
4. determinar quais propriedades da fibra dupla inferior e da cobertura externa controlam a topologia essencial.

A conjectura de Hall/P≥D permanece aberta.
