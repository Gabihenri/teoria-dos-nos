# Etapa 583-CZ.3-AH.7.531-C15 — auditoria exata das relações levantadas de classe dois

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7531_c15_full_class2_relation_audit.py`  
**Workflow:** [AH.7.531-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53056960227)

## 1. Objetivo

As etapas AH.529–530 impuseram condições necessárias e calcularam o quociente por mudanças dos levantamentos. Nesta etapa, implementamos a lei de grupo de classe dois para verificar diretamente as relações levantadas, sem reduzir previamente todas as condições a um sistema linear.

Para a forma normal \(t_1^{v_1}\cdots t_4^{v_4}z^k\), a lei usa
\[
(v,k)(w,l)=(v+w,\ k+l+f_c(v,w)),
\]
onde \(f_c\) é o cociclo bilinear determinado pela convenção \([t_i,t_j]=z^{c_{ij}}\) e pela ordenação dos geradores. A aplicação \(\varphi\) é definida por \(\varphi(t_j)=z^{b_j}t^{He_j}\).

## 2. Relações verificadas

Para cada tupla \((c,b,q)\in\mathbb F_2^{11}\), verificamos:

1. preservação dos seis comutadores das translações por \(\varphi\);
2. a relação \(\varphi^2(t_j)=t^a t_jt^{-a}\), correspondente a \(s^2=z^qt^a\);
3. a compatibilidade \(\varphi(t^a)=t^a\), necessária porque \(s\) comuta com \(s^2\).

A enumeração é exaustiva para o ansatz binário implementado: 2.048 tuplas por modelo.

## 3. Resultado

| Modelo | Tuplas examinadas | Tuplas que satisfazem a auditoria |
|---|---:|---:|
| M1 | 2.048 | 16 |
| M2 | 2.048 | 8 |
| M3 | 2.048 | 8 |

Todos os sobreviventes também satisfazem as condições necessárias de AH.529. O workflow concluiu com sucesso.

## 4. Interpretação e limites

A verificação acrescenta uma condição que não estava explicitada na auditoria linear anterior: \(\varphi(t^a)=t^a\). O filtro exato reduz o conjunto de tuplas compatíveis com as relações implementadas.

Os números 16, 8 e 8 são contagens de apresentações levantadas que passam por esta auditoria, não dimensões de espaços vetoriais nem números de classes cohomológicas. A etapa não prova que o ansatz cubra todas as extensões centrais, nem substitui uma demonstração de completude da apresentação. Também não calcula ainda o quociente final das tuplas sobreviventes por equivalência.

## 5. Próximo passo

Aplicar a ação de mudanças de levantamento aos conjuntos sobreviventes, verificar que as órbitas permanecem dentro deles e contar as órbitas distintas. Em seguida, construir cociclos bar explícitos para representantes das órbitas, para só então compará-los com os grupos de cohomologia e com a UCT.

A classe de Whitehead em C15 permanece não determinada.
