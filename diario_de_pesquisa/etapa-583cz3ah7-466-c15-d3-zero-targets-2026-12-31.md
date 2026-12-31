# Etapa 583-CZ.3-AH.7.466-C15 — anulação estrutural de dois alvos de \(d_3\)

**Data:** 31/12/2026  
**Sequência:** Cartan–Leray \(E_r^{p,q}\) para a ação livre afim de \(C_2\) em \(T^4\).  
**Verificador:** \`verificadores/ah7466_c15_d3_zero_targets.py\`

## 1. Alvos

Estudamos
\[
d_3^{0,2}:E_3^{0,2}\longrightarrow E_3^{3,0},
\qquad
d_3^{0,3}:E_3^{0,3}\longrightarrow E_3^{3,1}.
\]

## 2. Primeiro alvo

Na resolução periódica de \(C_2\), com coeficientes triviais \(\mathbb Z\), os diferenciais cochain alternam entre \(0\) e multiplicação por \(2\):
\[
\delta^0=0,\quad\delta^1=2,\quad\delta^2=0,\quad\delta^3=2.
\]
Logo
\[
H^3(C_2;\mathbb Z)=\ker(2)/\operatorname{im}(0)=0.
\]
Assim \(E_2^{3,0}=0\), e necessariamente \(E_3^{3,0}=0\). Portanto \(d_3^{0,2}=0\).

## 3. Segundo alvo

A AH.7.462-C15 calculou integralmente
\[
d_2^{1,2}:E_2^{1,2}\longrightarrow E_2^{3,1}
\]
e provou sua sobrejetividade nos três modelos. O diferencial seguinte saindo de \(E_2^{3,1}\) tem alvo \(E_2^{5,0}=H^5(C_2;\mathbb Z)=0\). Consequentemente
\[
E_3^{3,1}=\operatorname{coker}d_2^{1,2}=0.
\]
Portanto \(d_3^{0,3}=0\) também por nulidade do alvo.

## 4. Conclusão e limites

\[
\boxed{d_3^{0,2}=d_3^{0,3}=0\quad(M_1,M_2,M_3).}
\]
As anulações são estruturais e não dependem de extrapolar a fórmula de contração de \(d_2\) para \(d_3\). Elas não resolvem
\[
d_3^{0,4}:E_3^{0,4}\longrightarrow E_3^{3,2},
\]
cujo alvo pode ser não nulo, nem os diferenciais superiores ou extensões aditivas.

**Demonstrado:** nulidade de \(E_3^{3,0}\) e \(E_3^{3,1}\), e dos dois diferenciais indicados.

**Em aberto:** \(d_3^{0,4}\), diferenciais superiores e extensões aditivas.


## Complemento AH.7.467-C15 — terceiro alvo

A etapa AH.7.467 calculou a saída \(d_2^{3,2}:E_2^{3,2}\to E_2^{5,1}\), que é sobrejetiva por periodicidade e pelo cálculo de \(d_2^{1,2}\). Assim \(E_3^{3,2}=0\) e também \(d_3^{0,4}=0\) por nulidade do alvo. A lacuna de saída que impedia essa conclusão foi fechada; a AH.7.466, isoladamente, não havia determinado esse alvo.
