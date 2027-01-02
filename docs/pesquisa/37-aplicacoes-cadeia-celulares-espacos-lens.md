# 37. Aplicações de cadeia celulares para espaços lens

**Estado:** síntese editorial de trabalho criada a partir do plano do Volume I e de resultados técnicos já registrados nos capítulos 19–20 e nas etapas AH.7.401–403. Não havia documento numerado 37 em \`docs/pesquisa/\`.

## 37.1. Objetivo e convenções

Uma equivalência homotópica entre espaços lens induz um homomorfismo entre grupos fundamentais e, depois de escolher levantamentos, um mapa entre complexos de cadeias livres sobre anéis de grupo. O cálculo de torção depende de todas essas escolhas: geradores de grupos cíclicos, identificação dos anéis, bases celulares, orientações e convenção de torção.

Este capítulo fixa um exemplo concreto:
\[
f:L(7,1)\longrightarrow L(7,2),
\]
com o homomorfismo induzido \(g\mapsto(g')^2\). O objetivo é registrar o mapa de cadeias e verificar as identidades de cadeia. O cálculo da torção do cone é assunto do capítulo técnico AH.7.403 e do capítulo 20; não se deve inferi-lo apenas da existência do mapa.

Adotamos
\[
\Lambda=\mathbb Z[t]/(t^7-1),\qquad
N=1+t+\cdots+t^6.
\]
No domínio, identificamos o gerador \(g\) com \(t^2\); no contradomínio, \(g'\) com \(t\). Esta diferença de identificação é essencial.

## 37.2. Complexos celulares universais

Uma estrutura CW padrão de um espaço lens tridimensional tem uma célula em cada dimensão. Para as convenções escolhidas, os complexos celulares levantados ao recobrimento universal são complexos de módulos livres de posto um em cada grau:
\[
0\longrightarrow\Lambda
\xrightarrow{\partial_3=t^2-1}
\Lambda
\xrightarrow{\partial_2=N}
\Lambda
\xrightarrow{\partial_1=t^2-1}
\Lambda\longrightarrow0
\]
para \(L(7,1)\), sob a identificação do domínio, e
\[
0\longrightarrow\Lambda
\xrightarrow{\partial'_3=t-1}
\Lambda
\xrightarrow{\partial'_2=N}
\Lambda
\xrightarrow{\partial'_1=t^4-1}
\Lambda\longrightarrow0
\]
para \(L(7,2)\).

As composições são nulas:
\[
(t^2-1)N=N(t^2-1)=0,\quad
(t-1)N=N(t^4-1)=0
\]
em \(\Lambda\), pois \(t^7=1\) e \(N(t^k-1)=0\) para todo inteiro \(k\). Essas identidades verificam que os objetos escritos são complexos de cadeias.

A ordem dos módulos é \(C_3,C_2,C_1,C_0\). Cada módulo tem a base celular levantada escolhida; mudar orientações ou levantamentos altera as matrizes por unidades e mudanças de base, que precisam ser rastreadas em qualquer cálculo de torção.

## 37.3. Mapa celular e componentes

O teorema clássico de Davis–Kirk sobre mapas entre espaços lens fornece uma equivalência homotópica quando os parâmetros satisfazem a congruência apropriada. Neste caso,
\[
2^2\cdot2=8\equiv1\pmod7,
\]
e o mapa induz \(g\mapsto(g')^2\). A construção celular e a escolha de grau \(+1\) são fundamentadas na referência, não reivindicadas como novo teorema.

Com as identificações de anéis acima, uma escolha explícita das componentes do mapa levantado é
\[
F_0=1,\qquad
F_1=1+t^4+t+t^5,\qquad F_2=F_1,
\]
\[
F_3=t-t^3+t^5.
\]
O mapa de cadeias é dado por multiplicação por \(F_i\) em cada grau. O componente superior tem augmentação
\[
\varepsilon(F_3)=1-1+1=1,
\]
compatível com o grau \(+1\) na convenção adotada.

## 37.4. Verificação das identidades de cadeia

Para que \(F=(F_0,F_1,F_2,F_3)\) seja um mapa de cadeias, devemos verificar
\[
\partial'_iF_i=F_{i-1}\partial_i
\quad (i=1,2,3).
\]

**Grau 1.** A identidade necessária é
\[
(t^4-1)F_1=t^2-1.
\]
Ela segue da expansão de \(F_1=1+t^4+t+t^5\) e da redução módulo \(t^7-1\).

**Grau 2.** Como \(F_2=F_1\), temos
\[
NF_2=NF_1=4N.
\]
De fato, \(N t^j=N\) em \(\Lambda\), e \(F_1\) tem quatro monômios. Portanto
\[
\partial'_2F_2=NF_2=F_1N=F_1\partial_2.
\]

**Grau 3.** A identidade é
\[
(t-1)F_3=(t^2-1)F_2.
\]
Ela também decorre da expressão
\[
F_3=(1+t)F_2-N,
\]
pois \((t-1)N=0\) e \((t-1)(1+t)=t^2-1\).

Assim, as três identidades de cadeia são satisfeitas em \(\Lambda\). A verificação é algébrica e exata; não depende de aproximações numéricas.

## 37.5. O que a verificação estabelece

As identidades demonstram que as componentes escolhidas definem um mapa entre os complexos celulares apresentados. A compatibilidade da augmentação superior com o grau \(+1\) também está explícita. A existência da equivalência homotópica topológica, porém, usa o teorema de Davis–Kirk e sua construção, não apenas as três equações algébricas isoladas.

É importante distinguir:

1. **Mapa de cadeias:** consequência das identidades verificadas.
2. **Realização por mapa celular e equivalência homotópica:** sustentada pelo teorema clássico e pela construção documentada na etapa AH.7.401.
3. **Torção de Whitehead:** requer formar o cone do mapa com bases e sinais compatíveis, depois reduzir o cone por cancelamentos elementares. Não é determinada apenas pela augmentação de \(F_3\).

O capítulo técnico AH.7.403 registra o cone específico, os cancelamentos e a classe de torção na convenção de Davis–Kirk. O capítulo 20 fornece o quadro geral de torção dos espaços lens. Este capítulo não substitui essas auditorias.

## 37.6. Exemplo de mudança de convenções

Se o anel do domínio fosse identificado por \(g\mapsto t\), em vez de \(g\mapsto t^2\), as diferenciais e as fórmulas para \(F_i\) teriam outra aparência. Não seria legítimo copiar as mesmas expressões sem transportar a ação do grupo fundamental e os mapas dos anéis.

Da mesma forma, trocar a convenção de torção por sua inversa altera a classe multiplicativa representada pelo cone. Uma comparação só é válida depois de declarar a convenção usada em ambos os lados.

## 37.7. Limites e problemas abertos

- As fórmulas explícitas deste capítulo tratam apenas do exemplo \(L(7,1)\to L(7,2)\) e do multiplicador \(2\).
- Não classificam todos os mapas entre espaços lens nem todas as equivalências homotópicas.
- Não calculam, por si sós, a torção de qualquer mapa: o cone e as bases precisam ser construídos.
- Não produzem uma base integral geral de \(Wh(C_7)\) nem resolvem as questões de \(C_{15}\).
- Para estender o procedimento a \(L(p,q)\to L(p,q')\), devem ser rederivadas as identificações dos anéis, diferenciais e componentes, e verificadas as equações correspondentes.

## 37.8. Proveniência e classificação epistemológica

Este capítulo foi criado porque a matriz editorial reserva o tema “Aplicações de cadeia celulares para espaços lens”, mas não havia fonte numerada 37. As fontes internas principais são:

- Capítulo 19: convenções e classificação dos espaços lens.
- Capítulo 20: complexo celular padrão e torção de Reidemeister.
- Diário AH.7.401: mapa celular explícito \(L(7,1)\to L(7,2)\), componentes \(F_1,F_2,F_3\) e identidades de cadeia.
- Diário AH.7.403: cone e cálculo da torção, citados como desenvolvimento separado.

**Demonstrado aqui:** as três identidades de cadeia para as componentes exibidas, e a consequência de que elas definem um mapa entre os complexos fixados.

**Teorema externo:** existência da equivalência homotópica no caso escolhido, conforme Davis–Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6, Teorema 11.35 e equações (11.8)–(11.10).

**Verificado computacionalmente:** as identidades de cadeia foram conferidas por aritmética exata no registro AH.7.401; este capítulo não alega nova execução de CI.

**Condicional:** a interpretação topológica depende das convenções e do teorema de realização citados.

**Em aberto:** extensão a famílias gerais, comparação de convenções em modelos celulares distintos e cálculo de torções de outras equivalências.

### Referência

- James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6, “Torsion and lens spaces”, Teorema 11.35 e equações (11.8)–(11.10).
