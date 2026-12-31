# Etapa 583-CZ.3-AH.7.466-C15 — anulação estrutural de dois alvos de \(d_3\)

**Data:** 31/12/2026  
**Sequência:** Cartan–Leray \(E_r^{p,q}\) para a ação livre afim de \(C_2\) em \(T^4\).  
**Verificador:** \`verificadores/ah7466_c15_d3_zero_targets.py\`

## 1. Alvos

Os diferenciais de ordem três inicialmente destacados são
\[
d_3^{0,2}:E_3^{0,2}\longrightarrow E_3^{3,0},
\qquad
d_3^{0,3}:E_3^{0,3}\longrightarrow E_3^{3,1}.
\]

## 2. Primeiro alvo

Para coeficientes triviais \(\mathbb Z\), a resolução periódica de \(C_2\) tem diferenciais cochain alternados \(0\) e multiplicação por \(2\). Consequentemente,
\[
H^3(C_2;\mathbb Z)=\ker(0)/2\mathbb Z=0.
\]
Como não há diferencial entrante que possa criar um grupo não nulo a partir de zero,
\[
E_3^{3,0}=0.
\]
Logo \(d_3^{0,2}=0\), independentemente da descrição explícita de seu domínio.

## 3. Segundo alvo

A AH.7.462-C15 calculou integralmente
\[
d_2^{1,2}:E_2^{1,2}\longrightarrow E_2^{3,1}
\]
e provou sua sobrejetividade nos três modelos. Não há diferencial \(d_2\) saindo de \(E_2^{3,1}\) para outro termo da mesma linha que altere esse cokernel na página \(E_3\). Assim,
\[
E_3^{3,1}=\operatorname{coker}d_2^{1,2}=0.
\]
Portanto \(d_3^{0,3}=0\) também por nulidade do alvo.

## 4. Conclusão

\[
\boxed{d_3^{0,2}=d_3^{0,3}=0\quad(M_1,M_2,M_3).}
\]
Essas anulações são estruturais: não dependem de uma fórmula especulativa de contração para \(d_3\). Elas não resolvem \(d_3^{0,4}:E_3^{0,4}\to E_3^{3,2}\), cujo alvo pode ser não nulo, nem os diferenciais posteriores ou extensões aditivas.

**Demonstrado:** nulidade de \(E_3^{3,0}\) e \(E_3^{3,1}\), logo nulidade dos dois diferenciais indicados.

**Em aberto:** \(d_3^{0,4}\), diferenciais superiores e extensões aditivas.
