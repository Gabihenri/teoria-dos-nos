# AH.7.572-C15 — representantes explícitos de Bockstein em grau três

**Data:** 01/01/2027

## Objetivo

A AH.571 classificou abstratamente o pareamento perfeito entre \(\operatorname{Tor}H^2\) e \(\operatorname{Tor}H^3\), mas não forneceu cociclos globais para a parte torsional de \(H^3\). A AH.572 constrói representantes explícitos de cociclos integrais de grau três a partir da base global de \(H^2(-;\mathbb F_2)\) homologada em AH.567–568.

## Construção

Seja \(f:G\times G\to\mathbb F_2\) um cociclo normalizado de grau dois. Tome seu levantamento canônico \(\widetilde f:G\times G\to\{0,1\}\subset\mathbb Z\). Como \(f\) é cociclo módulo dois, o cobordo integral \(\delta\widetilde f\) tem valores pares. Define-se
\[
B_f(g,h,k)=\frac{
\widetilde f(h,k)-\widetilde f(gh,k)
+\widetilde f(g,hk)-\widetilde f(g,h)}{2}.
\]
Esta é precisamente a cocadeia integral do Bockstein associado à sequência
\[
0\longrightarrow\mathbb Z\xrightarrow{\times2}\mathbb Z
\longrightarrow\mathbb F_2\longrightarrow0.
\]

## Verificação estrutural

A paridade do numerador decorre da identidade de cociclo de \(f\) em \(\mathbb F_2\). A identidade
\[
\delta B_f=\tfrac12\delta^2\widetilde f=0
\]
mostra que \(B_f\) é um cociclo integral de grau três. Como \(f\) é normalizado, \(B_f\) também é normalizado.

Aplicando a construção a cada vetor da base AH.567, obtemos:
- M1: seis fórmulas explícitas de cociclos integrais em grau três;
- M2: quatro fórmulas;
- M3: quatro fórmulas.

O verificador testa paridade, normalização e a identidade de cociclo em amostras determinísticas de elementos e tuplas. A prova geral da identidade decorre de \(\delta^2=0\), não da amostragem.

## Limite cohomológico

A construção de cociclos não prova que cada classe \(B_f\) seja não nula ou independente em \(H^3(G;\mathbb Z)\). A UCT prevê que a imagem do Bockstein tenha posto 2 em M1 e 1 em M2/M3, mas identificar as combinações exatas da base AH.567 que formam essa imagem exige avaliar as classes em ciclos integrais de grau três ou construir uma redução Smith/Hermite de um complexo de cadeias suficiente.

Portanto, a etapa produz representantes globais e deixa explicitamente aberta a determinação do núcleo e da imagem em coordenadas. Não se declara construída a base dual geométrica do pareamento de ligação.

## Verificador

\`verificadores/ah7572_c15_integral_bockstein_3cocycles.py\`.

## Homologação

Pendente da CI AH.572.
