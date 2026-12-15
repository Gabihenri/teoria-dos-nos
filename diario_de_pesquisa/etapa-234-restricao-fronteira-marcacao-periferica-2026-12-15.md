# Etapa 234 — Restrição à fronteira e marcação periférica — 15/12/2026

## 1. Objetivo

Preparar a identificação das três classes meridianas no modelo semissimplicial das Etapas 229 e 232, sem atribuir nomes topológicos a geradores arbitrários de cohomologia.

## 2. Dados já estabelecidos

A Etapa 229 construiu as três componentes da fronteira como superfícies trianguladas fechadas:
\[
T=T_1\sqcup T_2\sqcup T_3\cong T^2\sqcup T^2\sqcup T^2.
\]
As contagens são \((F,E,V)=(4,6,2),(4,6,2),(24,36,12)\). O próprio relatório alerta que a ordem computacional das três componentes ainda não é uma identificação dos rótulos geométricos das componentes do enlace.

A Etapa 232 construiu o núcleo compacto como conjunto semissimplicial de flags, com fronteira semissimplicial de contagens \((f_0,f_1,f_2)=(96,288,192)\). A fronteira é compatível com a subdivisão baricêntrica das 32 faces triangulares de truncamento.

## 3. Restrição em cochains

Se \(i:T\hookrightarrow \overline M\) é a inclusão da fronteira no núcleo compacto, a restrição de cochains é o pullback
\[
i^\#:C^k(\overline M;\mathbb Z)\longrightarrow C^k(T;\mathbb Z),
\qquad
(i^\#\varphi)(\tau)=\varphi(i_\#\tau).
\]
Como \(i_\#\) comuta com as fronteiras, \(i^\#\) comuta com os cobordos. Portanto induz
\[
i^*:H^1(\overline M;\mathbb Z)\longrightarrow
H^1(T;\mathbb Z)\cong\mathbb Z^6.
\]

Esta é a aplicação correta para comparar classes do interior com dados periféricos. Ela não escolhe, por si só, uma base meridiano–longitude em cada toro.

## 4. Obstrução de marcação periférica

Um toro abstrato tem \(H_1(T_j;\mathbb Z)\cong\mathbb Z^2\), mas a escolha de uma base ordenada de ciclos não identifica automaticamente o meridiano geométrico do enlace. Para isso precisamos de curvas periféricas marcadas e orientadas, transportadas da triangulação ideal para a triangulação da fronteira truncada.

A informação disponível no relatório da Etapa 229 determina as três superfícies e suas colagens, mas explicitamente registra que a ordem computacional das componentes não está identificada com os rótulos geométricos do enlace. O script do núcleo semissimplicial registra a fronteira como subcomplexo, mas não registra ainda ciclos periféricos orientados nem a correspondência entre cada toro e o componente geométrico.

Assim, ainda não é legítimo:
- escolher três geradores de \(H^1(\overline M;\mathbb Z)\) e chamá-los de classes meridianas;
- inferir a marcação a partir apenas de \(b_1=3\);
- usar o benchmark de Massey da Etapa 226 como se fosse um cálculo em cochains deste modelo.

## 5. Próximo trabalho concreto

A próxima etapa deverá recuperar a marcação periférica a partir da triangulação ideal original e dos mapas de emparelhamento:
1. identificar cada classe de vértice ideal com a componente geométrica correspondente;
2. construir ciclos edge-path na triangulação de cada toro cuspídeo;
3. identificar, com orientação, o ciclo meridiano e um ciclo longitudinal independente;
4. transportar esses ciclos pela subdivisão por flags;
5. construir a matriz da inclusão de cadeias da fronteira e a matriz de restrição em cochains;
6. resolver os cociclos integrais no núcleo e comparar suas restrições com as classes periféricas marcadas.

Só depois disso serão avaliados os produtos cup das classes meridianas e procuradas cochains primitivas para o Massey triplo.

## 6. Classificação do resultado

**Resultado teórico:** a aplicação de restrição \(i^*\) está definida e sua compatibilidade com o cobordo decorre da naturalidade do complexo de cochains.

**Resultado computacional:** nenhum novo cálculo de matriz, geradores meridianos ou produto cup foi executado nesta etapa. Não há script novo porque os dados de ciclos periféricos necessários ainda não estão no repositório e criar um script que os inventasse produziria uma falsa conclusão.

**Obstáculo aberto:** recuperar a marcação periférica orientada e sua correspondência com os três componentes geométricos do enlace.

Nenhuma alegação de novidade é feita.
