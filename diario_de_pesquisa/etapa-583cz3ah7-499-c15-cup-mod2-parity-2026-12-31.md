# Etapa 583-CZ.3-AH.7.499-C15 — paridade das avaliações bar e obstrução de Bockstein

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7499_c15_cup_mod2_parity.py\`

## 1. Avaliações em ciclos bar genuínos

Usamos os seis ciclos de comutadores corrigidos na AH.484. As avaliações integrais do cociclo \(c(u,v)=\varphi(u)\psi(v)\) são:
- M1: \((6,0,2,-6,0,2)\);
- M2: \((6,0,6,-4,0,4)\);
- M3: \((-6,0,-6,4,2,-4)\).

Todas são pares. Portanto, a redução do produto tem avaliação zero módulo dois nesses seis ciclos específicos. Não se conclui que a classe global seja zero em \(H^2(M_i;\mathbb F_2)\), pois não foi provado que esses ciclos geram \(H_2(M_i;\mathbb F_2)\).

## 2. Bockstein de \(x_1x_2\)

Se \(x,y\in H^1(M_i;\mathbb Z)\) são os geradores integrais, as suas reduções \(\bar x,\bar y\) satisfazem \(Sq^1(\bar x)=\rho(x^2)=0\) e \(Sq^1(\bar y)=\rho(y^2)=0\), pela AH.472. Pela fórmula de Cartan:
\[
Sq^1(\bar x\smile\bar y)
=Sq^1(\bar x)\smile\bar y+\bar x\smile Sq^1(\bar y)=0.
\]
Como \(Sq^1\) coincide com o Bockstein mod dois, o produto não é obstruído a levantar-se integralmente. Isso é compatível com a classe integral \(x\smile y\) já construída; não identifica sua componente torsional.

## 3. Limites

**Demonstrado:** paridade zero das seis avaliações bar por modelo; anulação de \(Sq^1(\bar x\bar y)\) por Cartan e pelos quadrados nulos de AH.472.

**Em aberto:** completar os ciclos para uma base/geradores de \(H_2(M_i;\mathbb F_2)\), calcular a classe global módulo dois e identificar a coordenada torsional integral.
