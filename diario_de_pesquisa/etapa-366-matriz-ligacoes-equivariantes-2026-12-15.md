# Etapa 366 — Matriz de ligações equivariantes do enlace levantado — 15/12/2026

## Objetivo

Antes de tentar reconstruir o grupo fundamental do exterior de quatro componentes, fixamos integralmente a informação de primeira ordem de ligação entre os três componentes Borromeanos e o eixo fixo.

## 1. Dados de entrada auditados

As etapas anteriores estabelecem:

- `lk(L_i,L_j)=0` para `i≠j`, pois `L_1∪L_2∪L_3` é o enlace Borromeano;
- a classe da longitude primitiva do eixo no exterior Borromeano é `(1,1,1)`;
- portanto, com as orientações compatíveis fixadas na Etapa 363, `lk(A,L_i)=1` para cada `i`;
- a ação de `C_3` permuta ciclicamente `L_1,L_2,L_3` e fixa `A`.

A ordem de componentes adotada é `(L_1,L_2,L_3,A)`.

## 2. Matriz de ligações

A matriz integral é:
```
Λ = [[0,0,0,1],
     [0,0,0,1],
     [0,0,0,1],
     [1,1,1,0]]
```

O cálculo exato fornece:
- posto 2;
- polinômio característico `x²(x²−3)`;
- autovalores `√3, −√3, 0, 0`;
- assinatura zero e nulidade dois.

## 3. Equivariância

Na base `(L1,L2,L3,A)`, a permutação cíclica é:
```
P = [[0,0,1,0],
     [1,0,0,0],
     [0,1,0,0],
     [0,0,0,1]]
```
Temos `P³=I` e `PᵀΛP=Λ`. Assim, a matriz de ligações é compatível com a ação geométrica de ordem três.

## 4. Relação com o enlace quociente

Cada componente levantado liga-se uma vez ao eixo. A simetria reúne os três componentes numa componente regular do quociente, e o número de ligação resultante é três, como calculado na Etapa 363. A classe longitudinal `(1,1,1)` também se torna `3μ_L` nos coinvariantes, em concordância com a Etapa 365.

## 5. Limitações

A matriz de ligações é um invariante de primeira ordem. Ela não determina o tipo isotópico do enlace de quatro componentes, o grupo fundamental não abeliano, os subgrupos periféricos, os invariantes de Milnor de ordem superior que envolvem o eixo, nem o tipo isotópico completo do enlace quociente.

Não inferimos nenhum tipo de enlace toroidal ou outro tipo específico a partir desta matriz.

## Reprodutibilidade

- Script: `scripts/borromean_stage366_equivariant_linking_matrix.py`
- Certificado: `certificados/borromean_stage366_equivariant_linking_matrix.json`
- Workflow: `.github/workflows/borromean-stage366.yml`

**Classificação:** matriz de ligações integral e equivariância verificadas por cálculo exato; grupo periférico e tipo isotópico permanecem em aberto.

## Verificação CI

A execução dedicada [49501616087](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49501616087) terminou com `success`. O certificado gerado e relido do branch `main` confirma a matriz integral, o posto 2, o polinômio característico `x^2(x^2-3)`, assinatura zero e invariância sob a permutação de ordem três.
