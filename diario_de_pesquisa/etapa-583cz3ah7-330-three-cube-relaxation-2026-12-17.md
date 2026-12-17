# Etapa 583-CZ.3-AH.7.330 — auditoria da relaxação combinatória no cubo tridimensional

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** obstrução local AH.7.329 e estrutura de três geradores bloqueadores.

## 1. Modelo relaxado

Representam-se os subconjuntos dos três geradores não redundantes pelos oito vértices do cubo booleano (Q_3). Sejam:
- (F_0\subseteq Q_3): vértices correspondentes a coberturas internas que não usam o gerador redundante;
- (F_1\subseteq Q_3): vértices cujas extensões pelo gerador redundante são coberturas;
- (E=F_1\setminus F_0): vértices essenciais.

Para um elemento residual, seu conjunto bloqueador (D\subseteq\{1,2,3\}) precisa intersectar cada (K\in F_0). Essa é a condição necessária de transversalidade herdada das coberturas sem o gerador redundante. Exigimos (F_0\neq\varnothing), (|E|=6) e (D\neq\varnothing).

Este modelo deliberadamente não codifica a realização pelos conjuntos (B_j), a unicidade da fatia externa, nem as demais relações de fibras.

## 2. Enumeração exaustiva

Foram examinados:
- 224 pares ((F_0,F_1)) com (F_0\neq\varnothing) e (|F_1\setminus F_0|=6);
- 182 pares com ao menos um bloqueador admissível;
- 23.378 atribuições ordenadas de três bloqueadores.

Distribuição do número de linhas/rótulos distintos:

| Rótulos | Atribuições |
|---:|---:|
| 1 | 14 |
| 2 | 1.416 |
| 3 | 8.712 |
| 4 | 9.264 |
| 5 | 3.600 |
| 6 | 372 |

O máximo é seis. Logo, a transversalidade das coberturas sem o gerador redundante, mesmo combinada com seis vértices essenciais no cubo (Q_3), não é suficiente para provar o limite cinco.

## 3. Contraexemplo abstrato explícito

Um exemplo da relaxação é:
\[
F_0=\{\{1,2\}\},\qquad
E=\{\varnothing,\{1\},\{2\},\{3\},\{1,3\},\{1,2,3\}\}.
\]
Escolhendo
\[
D_1=\{1\},\quad D_2=\{2\},\quad D_3=\{2,3\},
\]
cada (D_j) intersecta a única cobertura de (F_0), e as seis linhas obtidas são distintas:
\[
111,\ 011,\ 100,\ 110,\ 010,\ 000.
\]

Este exemplo é apenas um contraexemplo à suficiência do modelo relaxado. Não foi construído como uma família de conjuntos geradores (B_j) e não satisfaz, por construção, todas as condições do problema original.

## 4. Consequência para a estratégia

A obstrução AH.7.329 depende de dados mais fortes do que a transversalidade abstrata: a geometria combinatória das fibras, a incidência dos elementos no mesmo sistema de geradores e a unicidade da fatia externa. AH.7.330 identifica exatamente que a abstração usada até aqui perdeu informação necessária.

A próxima etapa deve incorporar simultaneamente as fibras completas e as incidências elemento-gerador, em vez de permitir que os três bloqueadores sejam escolhidos independentemente.

## 5. Verificação e escopo

O script `scripts/verify_stage583cz3ah7_330_three_cube_relaxation.py` enumera os pares de famílias no cubo, todos os bloqueadores transversais e todas as atribuições ordenadas de três elementos. Três testes verificam as contagens, a distribuição e o contraexemplo explícito.

**Estado:** classificação exaustiva da relaxação combinatória; seis rótulos continuam possíveis nesse modelo abstrato. Nenhuma conclusão nova sobre o máximo global é afirmada.

## 6. CI e correção

A execução inicial [50035155927](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50035155927) executou corretamente o enumerador (23.378 atribuições; máximo seis), mas falhou na coleta do pytest porque o teste importava `scripts` como pacote, embora o repositório não o exponha como pacote Python. O teste foi corrigido para carregar o verificador por caminho com `importlib.util`.

A correção está registrada no commit `f1700c6e39c3ece2549e04261d8524e058144b0a`. **A CI após a correção ainda não foi observada; AH.7.330 permanece pendente de homologação.** O resultado matemático da enumeração foi produzido pelo script antes da etapa de testes, mas a etapa completa não está aprovada.
