# Etapa 583-CZ.3-AH.7.530-C15 — quociente por mudanças dos levantamentos

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7530_c15_central_lift_gauge_quotient.py`  
**Workflow:** [AH.7.530-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53056777147)

## 1. Ação de equivalência

No ansatz de AH.529, os levantamentos dos geradores podem ser alterados por
\[
t_i'=z^{u_i}t_i,\qquad s'=z^r s,
\]
com \(u_i,r\in\mathbb F_2\). Como \(z\) é central e \(z^2=1\), a escolha de \(r\) não altera os parâmetros. Já \(u=(u_1,\ldots,u_4)\) induz
\[
c'_{ij}=c_{ij},\qquad
b'_j=b_j+u_j+(H^Tu)_j,\qquad
q'=q+a\cdot u.
\]
Assim, a ação é linear e tem posto computável sobre \(\mathbb F_2\).

## 2. Verificação

O verificador constrói a matriz da ação, confirma que cada vetor de mudança preserva as dez restrições de AH.529 e calcula seu posto. O quociente do espaço linear de soluções pelo subespaço de mudanças tem dimensão
\[
11-\operatorname{rank}(R)-\operatorname{rank}(G),
\]
onde \(R\) é a matriz das restrições e \(G\) a matriz da ação.

## 3. Resultados

| Modelo | Posto das restrições | Dimensão bruta | Posto da ação | Dimensão do quociente |
|---|---:|---:|---:|---:|
| M1 | 3 | 8 | 1 | 7 |
| M2 | 4 | 7 | 2 | 5 |
| M3 | 4 | 7 | 2 | 5 |

O workflow concluiu com sucesso e os logs registram esses valores.

## 4. Limite de interpretação

As dimensões 7, 5 e 5 classificam apenas os parâmetros do ansatz específico de extensões centrais de classe dois, sujeitos às condições necessárias já implementadas e à equivalência por mudanças de levantamento dos geradores. Não são dimensões de \(H^2(\Gamma;\mathbb F_2)\) e não provam completude da classificação de extensões centrais. Ainda faltam a verificação de todas as relações da apresentação, a demonstração de suficiência do ansatz e a construção/identificação dos cociclos bar globais.

A classe de Whitehead em C15 continua não determinada.

## 5. Próximo passo

Completar a apresentação levantada e testar relações de consistência ainda não incorporadas, em particular a relação \(s^2=t^a z^q\) com os comutadores e as relações de translação. Em seguida, produzir cociclos explícitos para os parâmetros sobreviventes e compará-los com a UCT e os produtos cup previamente estudados.
