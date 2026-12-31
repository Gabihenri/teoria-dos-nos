# Etapa 583-CZ.3-AH.7.490-C15 — restrições de Poincaré sobre a sequência homológica

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7490_c15_poincare_spectral_constraints.py\`

## 1. Dados de dualidade integral

Os três modelos são variedades fechadas, orientáveis e de dimensão quatro. A dualidade integral de Poincaré fornece
\[
H_2(M_i;\mathbb Z)\cong H^2(M_i;\mathbb Z).
\]
Pelo teorema dos coeficientes universais,
\[
\operatorname{Tor}H^2(M_i;\mathbb Z)
\cong\operatorname{Tor}H_1(M_i;\mathbb Z).
\]
Usando os grupos já registrados nas etapas de classificação e de cohomologia aditiva:
\[
\operatorname{Tor}H_2(M_1)= (\mathbb Z/2)^2,\quad
\operatorname{Tor}H_2(M_2)=\operatorname{Tor}H_2(M_3)=\mathbb Z/2.
\]

## 2. Comparação com AH.488

A forma normal de Smith corrigida de AH.488 dá:
\[
E^3_{0,2}\cong
\begin{cases}
\mathbb Z^2\oplus(\mathbb Z/2)^2,&M1,\\
\mathbb Z^2\oplus\mathbb Z/2,&M2,\\
\mathbb Z^2\oplus\mathbb Z/2,&M3.
\end{cases}
\]
O subgrupo de torção desse termo já tem exatamente a ordem exigida por Poincaré. Como \(E^\infty_{0,2}\) é um subgrupo filtrado de \(H_2\), uma diferencial posterior não pode quotientar esse subgrupo por uma classe de torção não nula sem violar a ordem de torção determinada por dualidade. Além disso, o quociente \(E^\infty_{1,1}\) não pode acrescentar torção a \(H_2\).

## 3. Diagnóstico da hipótese AH.489

A hipótese de que \(d_2:E^2_{3,0}\to E^2_{1,1}\) envia o gerador à classe afim não nula deixa \(E^3_{1,1}\cong\mathbb Z/2\) em M1. Se essa classe sobrevivesse, a extensão filtrada acrescentaria torção além da permitida por Poincaré. A hipótese, portanto, não pode ser aceita sem uma diferencial posterior ou uma correção em um dos termos anteriores. Em M2/M3, a mesma hipótese zeraria \(E^3_{1,1}\), mas a identificação da diferencial continua sem demonstração em cadeias.

**Conclusão rigorosa:** a dualidade fornece restrições necessárias; não calcula por si só os mapas espectrais. A fórmula da AH.489 não está homologada e deve permanecer condicional. A AH.488 tem de ser revalidada com a correção dos invariantes de Smith, especialmente M3.

## 4. Em aberto

1. Derivar \(d_2:E^2_{3,0}\to E^2_{1,1}\) por resolução explícita.
2. Determinar \(d_3:E^3_{3,0}\to E^3_{0,2}\) em nível de cadeias.
3. Reconciliar a filtragem espectral com a dualidade integral, sem usar Poincaré como substituto de cálculo diferencial.

**Demonstrado nesta etapa:** as restrições de torção impostas por UCT e dualidade, e sua comparação com os grupos registrados. Não se declara calculada a homologia integral total.
