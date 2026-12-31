# Etapa 583-CZ.3-AH.7.529-C15 — restrições de consistência para levantamentos centrais de classe dois

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7529_c15_class2_central_lift_constraints.py`  
**Workflow:** [AH.7.529-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53056659069)

## 1. Apresentação e ansatz

Usamos a apresentação de Bieberbach codificada pela forma normal \((v,\epsilon)\), com geradores de translação \(t_1,\ldots,t_4\) e gerador \(s\):
\[
[t_i,t_j]=1,\qquad
s t_j s^{-1}=t^{H e_j},\qquad s^2=t^a.
\]
Aqui \(H^2=I\) e \(Ha=a\), verificações satisfeitas pelos três modelos.

Consideramos apenas levantamentos centrais de classe dois, com núcleo \(\langle z\rangle\cong C_2\), da forma
\[
[t_i,t_j]=z^{c_{ij}},\quad
s t_j s^{-1}=z^{b_j}t^{H e_j},\quad
s^2=z^q t^a.
\]
Os parâmetros são seis \(c_{ij}\), quatro \(b_j\) e um \(q\), todos em \(\mathbb F_2\).

## 2. Condições necessárias

Aplicar a conjugação por \(s\) duas vezes a \(t_j\) e comparar com a conjugação por \(s^2=z^q t^a\) fornece
\[
b_j+b(H e_j)+c(a,e_j)=0.
\]
Além disso, a conjugação por \(s\) deve preservar os comutadores das translações:
\[
c(H e_i,H e_j)=c(e_i,e_j).
\]
O parâmetro \(q\) não aparece nessas relações. O verificador monta as dez equações lineares sobre \(\mathbb F_2\) e calcula o posto exato.

## 3. Resultado

| Modelo | Variáveis | Posto das restrições | Dimensão do espaço de soluções do ansatz |
|---|---:|---:|---:|
| M1 | 11 | 3 | 8 |
| M2 | 11 | 4 | 7 |
| M3 | 11 | 4 | 7 |

O workflow concluiu com sucesso.

## 4. Limites fundamentais

Estes números descrevem somente o espaço de parâmetros que satisfaz as duas famílias de condições necessárias no ansatz de classe dois. Não são dimensões de \(H^2(\Gamma;\mathbb F_2)\), nem contam classes de extensões inequivalentes: ainda é preciso impor todas as condições de apresentação, verificar que as extensões existem, e quocientar pelas mudanças de levantamento dos geradores (equivalências/gauge). Também não cobrimos extensões centrais gerais que não admitam esse ansatz.

Em particular, não associamos ainda esses parâmetros a cociclos bar globais nem afirmamos que algum deles forneça uma classe adicional independente dos produtos cup. A classe de Whitehead em C15 permanece não determinada.

## 5. Próximo passo

Derivar as transformações dos parâmetros \((c,b,q)\) sob mudanças de levantamento \(t_i\mapsto z^{u_i}t_i\), \(s\mapsto z^r s\), determinar o quociente por essa ação e completar as relações de apresentação. Só então comparar o espaço de extensões com a UCT e construir cociclos bar explícitos.
