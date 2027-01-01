# AH.7.574-C15 — redução do Bockstein integral e operação Sq¹

**Data:** 01/01/2027

## Resultado estrutural

Para uma classe \(x\in H^2(M;\mathbb F_2)\), a redução módulo dois do Bockstein integral coincide com a operação de Steenrod \(Sq^1\):
\[
\rho_2\bigl(\beta_2(x)\bigr)=Sq^1(x).
\]
Em nível de cociclos, se \(f\) é um 2-cociclo com valores em \(\mathbb F_2\), e \(\widetilde f\) é seu levantamento inteiro canônico, o representante integral é
\[
B_f=\frac{\delta\widetilde f}{2},
\]
e a redução \(B_f\bmod 2\) representa \(Sq^1[f]\).

Pelos grupos integrais já estabelecidos em AH.470, \(H^3(M;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^r\), com \(r=2,1,1\). Portanto, a redução é injetiva no subgrupo \(H^3(M;\mathbb Z)[2]\): um elemento de ordem dois não pode pertencer a \(2H^3\), pois não há torção de ordem quatro. Assim,
\[
\ker\beta_2=\ker Sq^1
\]
nos três modelos.

## Consequência

O problema de encontrar as coordenadas do núcleo de \(\beta_2\) na base AH.567 pode ser reformulado como o cálculo da matriz de \(Sq^1:H^2(M;\mathbb F_2)\to H^3(M;\mathbb F_2)\). A etapa não fornece essa matriz nem uma base explícita do núcleo; apenas estabelece a equivalência exata dos núcleos e a ponte cochain-level para o cálculo.

## Verificador e limite

\`verificadores/ah7574_c15_bockstein_sq1_identity.py\` verifica a construção dos representantes integrais AH.572 e suas identidades de cociclo em amostras determinísticas. A identidade \(\rho_2\beta_2=Sq^1\) é a identidade padrão da sequência de coeficientes; a CI testa a implementação dos representantes, não substitui uma construção completa de cadeia finita.

A etapa não resolve o pareamento de ligação nem a torção de Whitehead. Homologação pendente da CI.
