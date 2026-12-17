# Derivação por skein da família residual de torções do trevo

**Data:** 17/12/2026  
**Escopo:** derivar a recorrência Jones da família anti-paralela e documentar os diagramas PD concretos disponíveis.  
**Status:** derivação algébrica da recorrência estabelecida a partir do movimento local descrito na auditoria externa; cinco realizações diagramáticas têm verificação Jones exata independente externa. A transcrição PD e o cálculo Jones ainda não foram reproduzidos por este repositório.

## 1. Convenção

Usamos a normalização do manuscrito Carmi–Cohen:
\[
x=t^{1/2},\qquad p=x-x^{-1},\qquad V_U=1,
\]
com a relação de skein orientada
\[
x^{-2}V_+-x^2V_-=pV_0.
\]
A família é escolhida com a quiralidade que dá o trevo-base
\[
V_1=x^2+x^6-x^8.
\]

## 2. Estado inicial e suavização

No diagrama-base \(K_1\), trocar o crossing-semente produz o unknot \(K_{-1}\), logo \(V_{-1}=1\). Seja \(H\) o polinômio Jones da suavização orientada desse crossing. A relação de skein dá
\[
pH=x^{-2}V_1-x^2V_{-1}.
\]
Substituindo:
\[
pH=(1+x^4-x^6)-x^2
=1-x^2+x^4-x^6.
\]
Como \(p=x-x^{-1}\), a fatoração exata é
\[
\boxed{H=-x-x^5}.
\]

Esta etapa fixa a normalização e a suavização; não há liberdade posterior para escolher sinal ou deslocamento monomial.

## 3. Passo recursivo

Seja \(K_L\) a família obtida substituindo o crossing-semente por um bloco de \(L\) crossings de mesmo sinal, com \(L\) ímpar e orientação anti-paralela. No diagrama local descrito na auditoria:
- trocar um crossing do bloco faz aparecer um cancelamento Reidemeister II de dois crossings, deixando \(K_{L-2}\);
- suavizar orientadamente esse crossing deixa os crossings restantes do bloco como curls removíveis por Reidemeister I, e a mesma suavização \(H\) do caso-base.

Portanto, para \(L\geq3\),
\[
x^{-2}V_L-x^2V_{L-2}=pH.
\]
Multiplicando por \(x^2\):
\[
V_L=x^4V_{L-2}+x^2pH.
\]
E
\[
x^2pH=x^2(x-x^{-1})(-x-x^5)
=x^2-x^4+x^6-x^8.
\]
Assim,
\[
\boxed{V_L=x^4V_{L-2}+x^2-x^4+x^6-x^8,\quad L\geq3\text{ ímpar}.}
\]

A mesma fórmula também vale formalmente em \(L=1\) se se usar \(V_{-1}=1\), pois
\[
x^4V_{-1}+x^2-x^4+x^6-x^8
=x^2+x^6-x^8=V_1.
\]

## 4. Forma fechada e grau JVP

Para \(L=2m+1\), a iteração dá
\[
V_L=x^{4m}(x^2+x^6-x^8)
+(x^2-x^4+x^6-x^8)\sum_{j=0}^{m-1}x^{4j}.
\]
O maior expoente é \(4m+8=2L+6\), com coeficiente \(-1\), e a segunda parcela tem grau no máximo \(4m+4\). Logo o termo de maior expoente é único:
\[
-x^{2L+6}.
\]

Na base livre \(\mathbb Z[p]\{1,x\}\), temos \(x^2=px+1\). Se
\[
x^n=A_n(p)+xB_n(p),
\]
então
\[
(A_{n+1},B_{n+1})=(B_n,A_n+pB_n).
\]
Com \(A_1=0,B_1=1\), \(B_n\) é monômio-mônico de grau \(n-1\), enquanto \(\deg A_n\leq n-2\). Como todos os expoentes de \(V_L\) são positivos e o maior monômio é único, segue
\[
\boxed{\deg_pV_L=2L+5,\qquad b_{2L+5}(K_L)=-1.}
\]
Em particular, \(L=23\) dá \(\deg_pV_{23}=51\) e \(f_{51}=(0,-1)^T\).

## 5. Diagramas concretos e proveniência

Uma auditoria externa construiu, para \(L=1,3,5,7,23\), os diagramas
\[
\operatorname{mirror}\left(
\operatorname{numerator\_closure}
\bigl(\operatorname{RationalTangle}(2L+1,2)\bigr)
\right),
\]
com fração racional \((2L+1)/2=[L,2]\). Spherogram gerou os diagramas e Regina calculou os polinômios Jones exatos. Os cinco casos têm \(L+2\) crossings, uma componente e coincidência exata com a recorrência. Para \(L=23\), o PD tem 25 crossings e uma componente.

O conjunto de PDs de um índice, polinômios calculados e metadados de proveniência foi preservado em:
- data/residual_twist_trefoil_pd_external_checks.json.

A fonte externa e os detalhes da convenção estão em:
- https://github.com/barnettcaleb1/jones-unknot-research/blob/main/archive/work/paper/carmi-cohen-obstruction/diagram-check-notes.md
- https://github.com/barnettcaleb1/jones-unknot-research/blob/main/archive/work/paper/carmi-cohen-obstruction/diagram-check.py
- https://github.com/barnettcaleb1/jones-unknot-research/blob/main/archive/work/paper/carmi-cohen-obstruction/diagram-check.json

**Independência e limites:** esses cálculos foram realizados pelo projeto externo, não foram executados por este repositório. Nosso verificador novo checa a incidência combinatória dos PDs, contagem de componentes e coincidência entre os coeficientes externos registrados e a recorrência já implementada; ele não recalcula o Jones a partir do PD. A derivação geral acima usa a descrição local de troca/suavização e RII/R1 registrada na auditoria externa. A reprodução independente da transcrição geométrica completa permanece aberta.

## 6. Relação com a objeção a Carmi–Cohen

Para o trevo pré-plantio, \(n=3,\ell=1\), logo \(B_{\rm host}=3n+\ell-1=9\), \(\widehat B=20\). A conclusão de Lemma 5.8 daria anulação residual para \(r\geq23\), sob (C1)–(C4) uniformes. A família acima tem \(f_{51}\neq0\) em \(L=23\).

Portanto, uma vez confirmada a identificação do diagrama marcado com o vértice correspondente do cubo residual \(Q_\rho\), a incompatibilidade do pacote intermediário é efetiva. A auditoria externa sustenta que essa identificação corresponde à família \([L,2]\), mas este repositório ainda não construiu independentemente o mapa local de portos da máquina de Carmi–Cohen para essa família. Não declarar isoladamente G2 como falsa: a incompatibilidade atinge o pacote universal conjunto e não localiza, sozinha, a cláusula geométrica que falha.

## 7. Verificação computacional deste repositório

- scripts/verify_residual_twist_degree_obstruction.py: aritmética exata da recorrência, base JVP e agora as identidades de skein do caso-base e do passo recursivo.
- scripts/verify_residual_twist_pd_fixtures.py: valida incidência PD, \(L+2\) crossings, uma componente e correspondência com os coeficientes Jones externos registrados.
- scripts/tests/test_residual_twist_degree_obstruction.py e scripts/tests/test_residual_twist_pd_fixtures.py: testes automatizados.
- data/residual_twist_trefoil_pd_external_checks.json: dados PD externos com proveniência explícita.

Os testes não convertem dados externos em uma prova geométrica independente. A CI atesta somente as verificações codificadas.

## Referências

1. A. Carmi e E. Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, especialmente §§5.1–5.6: https://arxiv.org/abs/2606.22410.
2. C. Barnett, *Carmi–Cohen obstruction: exact claim and dependency review*, 03/11/2026: https://github.com/barnettcaleb1/jones-unknot-research/blob/main/archive/work/paper/carmi-cohen-obstruction/claim-review.md.
3. C. Barnett, *Bounded actual-diagram check*, dados e código indicados na seção 5.
