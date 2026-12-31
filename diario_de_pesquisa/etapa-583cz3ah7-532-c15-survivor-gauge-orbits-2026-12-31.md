# Etapa 583-CZ.3-AH.7.532-C15 — órbitas de equivalência das apresentações sobreviventes

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7532_c15_survivor_gauge_orbits.py`  
**Workflow:** [AH.7.532-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53057085468)

## 1. Método

Partimos das tuplas \((c,b,q)\in\mathbb F_2^{11}\) que passaram pela auditoria exata AH.531. Aplicamos todas as 16 mudanças possíveis \(u\in\mathbb F_2^4\) dos levantamentos das quatro translações:
\[
c'_{ij}=c_{ij},\quad
b'_j=b_j+u_j+(H^Tu)_j,\quad
q'=q+a\cdot u.
\]
Para cada representante, formamos a órbita, verificamos que ela permanece dentro do conjunto de tuplas que satisfazem as relações e confirmamos que as órbitas particionam exatamente esse conjunto.

## 2. Resultado

| Modelo | Tuplas válidas | Tamanho das órbitas | Órbitas distintas |
|---|---:|---|---:|
| M1 | 16 | oito órbitas de tamanho 2 | **8** |
| M2 | 8 | duas órbitas de tamanho 4 | **2** |
| M3 | 8 | duas órbitas de tamanho 4 | **2** |

A soma dos tamanhos das órbitas reproduz o número de tuplas válidas em cada modelo. O workflow terminou com sucesso.

## 3. Interpretação

Dentro do ansatz implementado e da equivalência por mudanças dos levantamentos das translações, restam 8, 2 e 2 órbitas de apresentações, respectivamente.

Essas contagens não são dimensões de \(H^2\) e não são uma classificação de todas as extensões centrais. A equivalência usada aqui é a ação específica dos levantamentos dos geradores; não se demonstrou que todas as equivalências possíveis entre extensões estejam capturadas por ela. Também não se construíram ainda cociclos bar globais para os representantes.

## 4. Próximo passo

Escolher representantes explícitos de cada órbita, construir os cociclos bar correspondentes e verificar diretamente a identidade de cociclo e as equivalências entre eles. A comparação com a UCT deve ocorrer apenas depois dessa construção.

A classe de Whitehead em C15 permanece não determinada.
