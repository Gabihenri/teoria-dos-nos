# AH.7.710 — o join de um intervalo PL com um círculo PL é uma 3-bola PL

**Data:** 22/12/2026  
**Branch:** main

## Teorema

Se (P) é um complexo PL cuja realização é um intervalo fechado e (C) é um complexo PL cuja realização é um círculo, então
[
|P*C|cong_{mathrm{PL}} B^3.
]

Em particular, o complexo abstrato construído na AH.7.685, com (P) o caminho de seis vértices e (C) o ciclo triangular, é uma 3-bola PL.

## Prova

Todo intervalo PL é PL-homeomorfo ao cone (cS^0) sobre a esfera de dimensão zero. O ciclo triangular é uma triangulação PL de (S^1). Usando associatividade do join e a identidade (cA={ast}*A), obtemos
[
P*C
cong_{mathrm{PL}} (cS^0)*S^1
=({ast}*S^0)*S^1
cong_{mathrm{PL}} {ast}*(S^0*S^1).
]
O join (S^0*S^1) é a esfera (S^2). Portanto,
[
P*Ccong_{mathrm{PL}} {ast}*S^2
=cS^2cong_{mathrm{PL}} B^3.
]
A equivalência é PL: os joins e a associatividade são realizados simplicialmente após as identificações PL dos fatores. (square)

## Consequência para a pesquisa

A topologia abstrata do complexo join usado no modelo de arco marcado está determinada: não é apenas uma 3-variedade com fronteira esférica; é uma 3-bola PL.

Isso fecha a questão global **abstrata** da bola para essa construção combinatória.

## Limite essencial

O teorema não identifica automaticamente a realização geométrica em coordenadas racionais usada nas AH.7.682–AH.7.707 com uma realização simplicial embutida do complexo (P*C). Em particular, não prova que os tetraedros geométricos concretos formam um embedding sem interseções indevidas, nem que o mapa abstrato entre as duas cópias se estende ao homeomorfismo da região espacial concreta que contém os arcos da AH.684.

Assim, o resultado não conclui a isotopia ambiente do patch R1 e não homologa G2. A ponte entre a bola PL abstrata e a realização espacial concreta permanece como obrigação independente.

## Relação com as auditorias

- AH.7.685 fornece o modelo combinatório de 3-bola com arco marcado.
- AH.7.708 audita incidências de faces.
- AH.7.709 audita links locais de vértices e arestas.
- AH.7.710 fornece a prova global PL abstrata, independente dos testes computacionais.

## CI

A prova é matemática e não depende de CI. Os testes de software das auditorias AH.7.708–AH.7.709 são tratados separadamente.
