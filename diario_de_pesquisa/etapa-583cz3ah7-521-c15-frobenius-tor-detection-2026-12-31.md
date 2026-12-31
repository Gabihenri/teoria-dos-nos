# Etapa 583-CZ.3-AH.7.521-C15 — detecção da imagem de Frobenius nos ciclos Tor da UCT

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7521_c15_frobenius_tor_detection.py`

## 1. Objetivo

A AH.512 identificou o quadrado de classes de grau um com (Sq^1) e determinou o núcleo global. A AH.516 construiu ciclos bar explícitos para a contribuição (operatorname{Tor}(H_1(M_i;mathbb Z),mathbb F_2)). Aqui cruzamos diretamente esses dois resultados: avaliamos os quadrados dos caracteres da base AH.514 nos ciclos Tor, sem inferir uma base completa de (H_2(M_i;mathbb F_2)).

## 2. Cálculo

Para cada caráter (chiin H^1(M_i;mathbb F_2)), o cociclo cup normalizado é
[
c_{chi,chi}(g,h)=chi(g)chi(h).
]
Como (chi) tem grau um, o quadrado de Frobenius coincide com a operação de Steenrod:
[
chi^2=Sq^1(chi).
]
A matriz de avaliação tem linhas indexadas pelos ciclos Tor de AH.516 e colunas pelos caracteres da base AH.514. Todas as entradas são calculadas no complexo bar normalizado, reduzidas em (mathbb F_2).

## 3. Resultados

As matrizes obtidas são:
[
A_{M_1}=egin{pmatrix}0&0&1&0\0&0&0&1end{pmatrix},quad
A_{M_2}=egin{pmatrix}0&0&1end{pmatrix},quad
A_{M_3}=egin{pmatrix}0&0&1end{pmatrix}.
]
Seus postos são (2,1,1), respectivamente. Esses valores coincidem com os postos globais de (Sq^1:H^1(M_i;mathbb F_2)	o H^2(M_i;mathbb F_2)) determinados em AH.508.

## 4. Consequência

Seja (E_i:H^1(M_i;mathbb F_2)	omathbb F_2^{r_i}) o mapa de avaliações nos ciclos Tor, com (r_i=2,1,1). Como (chi^2=Sq^1(chi)), temos
[
ker Sq^1subseteqker E_i.
]
AH.508 dá (operatorname{rank}Sq^1=r_i), e o cálculo atual dá (operatorname{rank}E_i=r_i). Logo os dois núcleos têm a mesma dimensão e
[
ker E_i=ker Sq^1.
]
Portanto, a avaliação nos ciclos Tor detecta injetivamente a imagem de (Sq^1), isto é, as classes quadráticas de grau um que não levantam a classes integrais. As duas direções em M1 e a única direção em M2/M3 são distinguidas por esses ciclos.

## 5. Classificação e limites

**Demonstrado:** matrizes explícitas de avaliação Frobenius; postos (2,1,1); igualdade entre o núcleo do mapa de avaliação Tor e o núcleo global de (Sq^1), usando os postos globais previamente demonstrados em AH.508.

**Verificado computacionalmente:** fronteiras das cadeias bar e todas as avaliações diagonais, por aritmética exata em (mathbb F_2).

**Em aberto:** geração de todo (H_2(M_i;mathbb F_2)), produtos cup não diagonais restantes e reconstrução do anel completo. A etapa não resolve a classe de Whitehead nem a torção de Whitehead.

## 6. Fontes e dependências

AH.508 (identidade (Sq^1=ho_2eta) e postos globais), AH.512 (quadrados das classes adicionais), AH.514 (caracteres e cociclos), AH.516 (ciclos Tor bar), AH.519 (identificação (M_i=K(Gamma_i,1))) e AH.520 (auditoria cruzada das matrizes Tor).

Verificador: `verificadores/ah7521_c15_frobenius_tor_detection.py`.
