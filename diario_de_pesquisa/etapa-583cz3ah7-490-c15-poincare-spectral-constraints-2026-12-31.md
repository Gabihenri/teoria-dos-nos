# Etapa 583-CZ.3-AH.7.490-C15 — comparação com Poincaré e ressalva sobre extensões

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7490_c15_poincare_spectral_constraints.py\`

## 1. Torção exigida por dualidade e UCT

Para as variedades fechadas orientáveis de dimensão quatro:
\[
H_2(M_i;\mathbb Z)\cong H^2(M_i;\mathbb Z),
\qquad
\operatorname{Tor}H^2(M_i;\mathbb Z)
\cong\operatorname{Tor}H_1(M_i;\mathbb Z).
\]
Com a abelianização registrada, os tipos de torção exigidos são \((\mathbb Z/2)^2\) em M1 e \(\mathbb Z/2\) em M2/M3.

## 2. Comparação com \(E^3_{0,2}\)

O cokernel candidato calculado em AH.488 tem subgrupos de torção com os mesmos tipos abstratos. Isso é uma comparação numérica entre uma página espectral ainda sujeita a diferenciais e a torção do grupo total.

## 3. Correção lógica importante

Não se pode concluir que \(d_3\) seja zero apenas porque \(E^3_{0,2}\) tem a mesma ordem de torção que \(H_2\). O termo \(E^\infty_{0,2}\) é um subgrupo da filtração de \(H_2\), mas uma diferencial posterior pode reduzir sua torção; o quociente \(E^\infty_{1,1}\) pode então participar da extensão final. Uma extensão de um grupo com parte livre por um quociente finito pode absorver esse quociente na rede livre, sem acrescentar torção ao grupo total. Portanto, nem a igualdade das ordens nem Poincaré/UCT determinam isoladamente \(d_2,d_3\) ou a extensão.

Também não há, por esse argumento, contradição necessária na hipótese condicional da AH.489. Ela continua sem prova em nível de cadeias, mas a dualidade não a refuta por si só.

**Demonstrado:** os tipos de torção de \(H_1\) por abelianização, os tipos exigidos em \(H_2\) por UCT/dualidade e a comparação com o termo candidato \(E^3_{0,2}\).

**Em aberto:** diferenciais espectrais e extensão final. O verificador confirma apenas a comparação de tipos, não os mapas.
