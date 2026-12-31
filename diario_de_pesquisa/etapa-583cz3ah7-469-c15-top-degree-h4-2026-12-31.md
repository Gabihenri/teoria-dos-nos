# Etapa 583-CZ.3-AH.7.469-C15 — estabilização do termo superior e \(H^4\)

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7469_c15_top_degree_h4.py\`

## 1. O último alvo possível em grau total quatro

A AH.7.468 mostrou que, até grau total quatro, o único termo não nulo na linha total quatro é
\[
E_3^{0,4}=2\mathbb Z\cong\mathbb Z.
\]
Para concluir que esse termo chega a \(E_\infty\), é necessário examinar todos os diferenciais que podem sair dele. Já sabemos pela AH.7.467 que \(d_3^{0,4}\) tem alvo nulo \(E_3^{3,2}=0\). Resta verificar \(d_4^{0,4}\) e \(d_5^{0,4}\).

## 2. Anulação de \(E_3^{4,1}\)

Pela periodicidade de dois da cohomologia de \(C_2\), o mapa
\[
d_2^{4,1}:E_2^{4,1}\longrightarrow E_2^{6,0}
\]
é identificado com o mapa \(d_2^{2,1}\), que é sobrejetivo nos três modelos (AH.7.461). Os grupos têm ordens:
\[
|E_2^{4,1}|=(4,2,2),\qquad |E_2^{6,0}|=(2,2,2).
\]
Logo os núcleos têm ordens \((2,1,1)\). A AH.7.468 calculou a imagem de
\[
d_2^{2,2}:E_2^{2,2}\longrightarrow E_2^{4,1}
\]
com as mesmas ordens \((2,1,1)\). Como \(d_2^2=0\), essa imagem está contida no núcleo de \(d_2^{4,1}\); pela igualdade das ordens, os subgrupos coincidem. Portanto
\[
\boxed{E_3^{4,1}=0}
\]
nos três modelos.

Assim \(d_4^{0,4}\) também é nulo. Para \(d_5^{0,4}\), o alvo é \(E_5^{5,0}\), que é nulo porque \(E_2^{5,0}=H^5(C_2;\mathbb Z)=0\). Para \(r\geq6\), o bidegrau de destino tem segunda coordenada negativa, logo não há alvo.

## 3. Estabilização e cohomologia de grau quatro

Não há diferenciais entrando em \(E_r^{0,4}\), pois isso exigiria primeira coordenada negativa na fonte. Os diferenciais de saída \(d_3,d_4,d_5\) são nulos pelos argumentos anteriores e não existem alvos para \(r\geq6\). Consequentemente
\[
E_\infty^{0,4}=E_3^{0,4}=2\mathbb Z\cong\mathbb Z.
\]

A AH.7.468 mostrou que todos os outros termos de grau total quatro são nulos. Portanto a filtração de \(H^4(M_i;\mathbb Z)\) possui apenas esse quociente graduado não nulo, e obtemos
\[
\boxed{H^4(M_1;\mathbb Z)\cong
H^4(M_2;\mathbb Z)\cong
H^4(M_3;\mathbb Z)\cong\mathbb Z.}
\]
O resultado concorda com a orientabilidade das três variedades compactas de dimensão quatro, mas aqui foi obtido diretamente pela sequência de Cartan–Leray.

**Demonstrado:** \(E_3^{4,1}=0\), anulação de todos os diferenciais possíveis que saem de \(E_3^{0,4}\), estabilização \(E_\infty^{0,4}=2\mathbb Z\) e \(H^4(M_i;\mathbb Z)\cong\mathbb Z\).

**Em aberto:** os grupos \(H^1,H^2,H^3\) como extensões integrais e o anel de cohomologia integral, incluindo produtos envolvendo classes de torção.
