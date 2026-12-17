# Etapa 583-CZ.3-AH.7.329 — vetores de evitação sob restrições das fibras

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** certificado exato AH.7.322 e classificação abstrata AH.7.328.

## 1. Restrição da fibra inferior

Os dois elementos da fibra inferior são
\[
896=\{8,9,10\},\qquad 900=\{3,8,9,10\},
\]
em máscaras de geradores. Eles diferem exatamente pelo gerador redundante (B_3). Como todo elemento residual (x\in B_3) pertence à união inferior, a representação sem (B_3) obriga
\[
D_x\neq\varnothing.
\]

## 2. Restrição de cobertura na fibra superior

A máscara interna (640), correspondente a selecionar (B_8\cup B_{10}) sem (B_3), já é uma cobertura da união superior quando combinada com a fatia externa única. Consequentemente,
\[
D_x\cap\{8,10\}\neq\varnothing.
\]
Juntas, as duas condições deixam exatamente seis conjuntos bloqueadores possíveis:
\[
\{8\},\{10\},\{8,9\},\{8,10\},\{9,10\},\{8,9,10\}.
\]

## 3. Enumeração exaustiva

As seis coberturas essenciais, após remover (B_3), correspondem a
\[
\varnothing,\{8\},\{9\},\{8,9\},\{10\},\{9,10\}.
\]
Para os três elementos de (B_3), foram examinadas todas as
\[
6^3=216
\]
atribuições ordenadas de conjuntos bloqueadores admissíveis.

Distribuição do número de rótulos distintos:

| Rótulos distintos | Atribuições |
|---:|---:|
| 2 | 6 |
| 3 | 66 |
| 4 | 90 |
| 5 | 54 |
| 6 | 0 |

O máximo é, portanto, cinco. A testemunha AH.7.322 tem bloqueadores
\[
D_8=\{10\},\quad D_9=\{8,9\},\quad D_{10}=\{8\},
\]
e atinge esse máximo.

## 4. Conclusão e escopo

**Teorema finito para o esqueleto AH.7.322:** mantendo as seis coberturas essenciais e impondo as duas consequências de fibra verificadas acima, nenhum arranjo dos três conjuntos bloqueadores pode produzir seis rótulos residuais distintos.

A conclusão é mais forte que a enumeração abstrata AH.7.328, mas seu escopo é local: vale para o esqueleto de seis coberturas e as restrições de fibra desta testemunha. Não prova que toda família admissível com (|B_i|=3) tenha no máximo cinco rótulos. O limite global (5\leq\max|\mathcal M(C)|\leq7) permanece inalterado.

## 5. Verificação

O script `scripts/verify_stage583cz3ah7_329_fibre_constrained_evasion.py` importa o certificado AH.7.322, verifica as consequências das fibras, enumera as 216 atribuições e confirma a distribuição exata. Três testes cobrem o universo admissível, o máximo e a recuperação da testemunha original.

**Estado:** obstrução finita demonstrada para o esqueleto AH.7.322; generalização para outros esqueletos permanece aberta.

## 6. CI e homologação

A execução GitHub Actions [50034894429](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50034894429) concluiu com sucesso. O enumerador das 216 atribuições e os três testes automatizados passaram.

**AH.7.329 homologada pela CI**, restrita ao esqueleto AH.7.322 e às consequências de fibra formalizadas nesta etapa.
