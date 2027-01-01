# AH.7.565-C15 — núcleo exato da ação de mudança de levantamento e estabilizadores de gauge

**Data:** 31/12/2026

## Ponto de partida

AH.7.532 particionou as tuplas admissíveis do ansatz finito por mudanças dos levantamentos dos quatro geradores de translação. AH.7.564 reexecutou essa partição junto às auditorias de estabilizadores com os kernels saturados corrigidos. A presente etapa não reabre essas contagens: identifica estruturalmente o núcleo da ação que as produz.

## Ação e homomorfismo

Para \(u\in\mathbb F_2^4\), a mudança de levantamento atua por
\[
c'=c,\qquad b'=b+(I+H^T)u,\qquad q'=q+a^Tu.
\]
Logo a variação dos parâmetros é o homomorfismo linear
\[
\Delta_{H,a}:\mathbb F_2^4\longrightarrow\mathbb F_2^5,\qquad
u\longmapsto ((I+H^T)u,a^Tu).
\]
A composição de duas mudanças corresponde à soma dos vetores \(u\), de modo que esta é uma ação do grupo aditivo \(\mathbb F_2^4\). O estabilizador de qualquer tupla é precisamente \(\ker\Delta_{H,a}\), independente de \(c,b,q\).

## Cálculo exato

Reduzindo as matrizes \(H\) e os vetores \(a\) módulo 2, obtém-se:

- **M1:** \(I+H^T=0\) e \(a^Tu=u_3\). Assim \(\ker\Delta=\{u:u_3=0\}\), de dimensão 3, com base \(e_1,e_2,e_4\) na indexação de coordenadas \(1,\ldots,4\). O estabilizador tem ordem 8 e cada órbita tem ordem 2.
- **M2:** as equações independentes são \(u_2=0\) e \(u_3=0\). O núcleo tem dimensão 2, base \(e_1,e_4\), ordem 4; cada órbita tem ordem 4.
- **M3:** as linhas de \(I+H^T\) repetem a condição \(u_3=0\), e \(a^Tu=u_2\). O núcleo é o mesmo de M2: dimensão 2, base \(e_1,e_4\), ordem 4; cada órbita tem ordem 4.

Aqui \(e_i\) designa o vetor canônico na coordenada \(i\). A base e as dimensões são verificadas por eliminação gaussiana sobre \(\mathbb F_2\) e enumeração dos 16 vetores de \(u\).

## Consequência para as órbitas já enumeradas

A CI AH.564 contou 128 tuplas admissíveis em M1 e 64 em cada um de M2 e M3. Pelo teorema órbita-estabilizador e pelo núcleo calculado acima:
\[
\#(\text{órbitas M1})=128/2=64,\qquad
\#(\text{órbitas M2})=\#(\text{órbitas M3})=64/4=16.
\]
Isso reproduz as contagens de AH.532 e AH.564 e explica por que os tamanhos são constantes dentro de cada modelo. Também mostra que os estabilizadores da ação de mudança de levantamento são distintos entre M1 e M2/M3, enquanto M2 e M3 têm o mesmo núcleo após a identificação de coordenadas usada no transporte.

## Verificador e classificação

Verificador: \`verificadores/ah7565_c15_gauge_action_kernel.py\`.

- **Demonstrado algebricamente:** a fórmula da ação é linear em \(u\), e seu estabilizador é \(\ker\Delta_{H,a}\).
- **Verificado computacionalmente:** postos, bases dos núcleos, estabilizadores de todas as tuplas admissíveis e contagens de órbitas.
- **Escopo:** apenas a ação finita de mudanças de levantamento no ansatz de apresentações centrais de classe dois.
- **Não concluído:** identificação das órbitas com classes de \(H^2\), completude do ansatz, equivalência integral de extensões centrais completas, ou determinação de \(\operatorname{Wh}(C_{15})\).

A torção de Whitehead em \(C_{15}\) continua não resolvida. A equivalência M2–M3 permanece limitada ao par integral \((H,a)\) e ao transporte auditado dentro do ansatz finito; não se declara equivalência integral global.

## Homologação

**Homologada computacionalmente no escopo declarado:** a CI `53063154828` (job `164312754156`) terminou com `success`, executando o verificador no commit `c055b1f8e6fae43906206043fa3288e432603e3c`. O log confirma postos 1, 2 e 2; núcleos de ordens 8, 4 e 4; tamanhos de órbita 2, 4 e 4; e partições completas de 128, 64 e 64 tuplas em 64, 16 e 16 órbitas. Os núcleos calculados coincidem para M2 e M3. A homologação cobre somente a ação finita de mudança de levantamento no ansatz de classe dois; não identifica órbitas com classes de `H²`, não prova completude do ansatz e não resolve `Wh(C15)`.
