# Etapa 583-CZ.3-AH.7.328 — classificação exaustiva dos vetores de evitação

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** conjunto de seis coberturas essenciais da testemunha AH.7.322.

## 1. Universo dos bloqueadores

Na testemunha, os índices internos disponíveis além do gerador redundante (i=3) são exatamente (8,9,10) (índices em numeração humana). Para um subconjunto bloqueador (D\subseteq\{8,9,10\}), define-se o vetor de evitação
\[
v(D)_K=\mathbf1_{\{K\cap D=\varnothing\}},
\qquad K\in\mathcal E,
\]
com (mathcal E=(4,132,260,388,516,772)).

A enumeração de todos os oito subconjuntos produz oito vetores distintos. Portanto, nesta configuração particular, a aplicação (D\mapsto v(D)) é injetiva.

## 2. Bloqueadores efetivos da testemunha

O cálculo direto dos geradores fornece
\[
D_8=\{10\},\qquad D_9=\{8,9\},\qquad D_{10}=\{8\}.
\]
Esses três vetores de evitação reconstroem exatamente as colunas da matriz AH.7.327 e, combinados, produzem cinco linhas distintas — os cinco rótulos residuais conhecidos.

## 3. Teste exaustivo de combinações abstratas

Foram examinadas todas as (8^3=512) atribuições ordenadas de três vetores de evitação às três posições de elementos residuais. O máximo de linhas distintas obtido é seis. Um exemplo é a escolha dos bloqueadores
\[
D_8=\{8\},\quad D_9=\{9\},\quad D_{10}=\{10\},
\]
que produz seis padrões de linha distintos sobre as seis coberturas.

Isso é um resultado negativo para uma possível obstrução simplista: **a estrutura abstrata dos vetores de evitação, isoladamente, não impede seis rótulos**.

## 4. Limitação essencial

A enumeração não impõe as condições de fibra inferior/superior, a unicidade da fatia externa, nem a exigência de que os bloqueadores sejam induzidos pelos mesmos geradores que realizam a família. Logo, o exemplo de seis padrões é apenas combinatório e não constitui uma testemunha geométrica ou uma realização admissível do problema.

A próxima etapa deve acoplar a enumeração de vetores às restrições de fibra e à incidência real dos geradores, em vez de tratar as três colunas como escolhas independentes.

## 5. Verificação

O script `scripts/verify_stage583cz3ah7_328_evasion_classification.py` enumera os oito subconjuntos bloqueadores, reconstrói os três bloqueadores reais, percorre as 512 atribuições de três vetores e confirma o máximo de seis linhas distintas. Três testes cobrem a enumeração, a reconstrução da testemunha de cinco rótulos e a existência de padrões abstratos com seis linhas.

**Estado:** classificação exaustiva concluída para o universo de três índices bloqueadores da testemunha; seis linhas abstratas possíveis; realizabilidade com restrições de fibra permanece em aberto.

## 6. CI e homologação

A execução GitHub Actions [50034632574](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50034632574) concluiu com sucesso. O enumerador exaustivo e os três testes automatizados passaram. A homologação confirma a classificação dos vetores no conjunto de seis coberturas da testemunha e o resultado abstrato de seis linhas; não homologa uma realização que satisfaça as restrições de fibra.

**AH.7.328 homologada pela CI.**
