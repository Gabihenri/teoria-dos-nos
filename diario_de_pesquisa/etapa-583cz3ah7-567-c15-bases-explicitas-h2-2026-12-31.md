# AH.7.567-C15 — equações lineares exatas e bases explícitas de \(H^2(\Gamma_i;\mathbb F_2)\)

**Data:** 31/12/2026

## Objetivo

Depois da bijeção estrutural AH.566, obter representantes explícitos de uma base de \(H^2\) em termos dos parâmetros de extensão \((c,b,q)\). O objetivo não é apenas confirmar a dimensão, mas dar formas normais verificáveis para as classes.

Usamos a ordem de coordenadas
\[
(c_{01},c_{02},c_{03},c_{12},c_{13},c_{23},b_0,b_1,b_2,b_3,q).
\]
A classificação AH.566 identifica o quociente do espaço de tuplas válidas pela imagem das mudanças de levantamento com \(H^2(\Gamma_i;\mathbb F_2)\).

## 1. Espaço de tuplas válidas

A enumeração exata das \(2^{11}\) tuplas, seguida de eliminação gaussiana sobre \(\mathbb F_2\), mostra que o conjunto válido é um subespaço linear, caracterizado pelas seguintes equações independentes:

- **M1:** \(c_{02}=c_{12}=c_{23}=b_2=0\). Dimensão 7.
- **M2:** \(c_{12}=c_{13}=c_{23}=b_1=0\) e \(c_{01}+c_{02}+b_2=0\). Dimensão 6.
- **M3:** \(c_{12}=0\), \(c_{01}+c_{13}=0\), \(c_{02}+c_{23}=0\), \(b_1=0\) e \(c_{01}+c_{02}+b_2=0\). Dimensão 6.

As equações são suficientes: o verificador confirma que, entre as 2048 tuplas de cada modelo, exatamente as soluções desse sistema são as que satisfazem as relações completas de AH.531.

## 2. Subespaço de gauge

A ação de mudança de levantamento tem imagem:

- **M1:** \(\langle q\rangle\), posto 1.
- **M2:** \(\langle q,b_0\rangle\), posto 2.
- **M3:** \(\langle q,b_0+b_3\rangle\), posto 2.

O quociente tem dimensões 6, 4 e 4, respectivamente. Pela AH.566, essas dimensões são as dimensões de \(H^2(\Gamma_i;\mathbb F_2)\).

## 3. Bases explícitas de classes

Uma escolha conveniente de complemento ao subespaço de gauge fornece:

- **M1:** \([b_3],[b_1],[b_0],[c_{13}],[c_{02}],[c_{01}]\).
- **M2:** \([b_3],[c_{03}],[c_{02}+b_2],[c_{01}+b_2]\).
- **M3:** \([b_3],[c_{03}],[c_{02}+c_{23}+b_2],[c_{01}+c_{13}+b_2]\).

Cada vetor listado representa a classe de extensão cujos parâmetros têm valor 1 nas coordenadas indicadas e 0 nas demais. Os colchetes denotam a classe de cohomologia, não uma classe de Whitehead. Essas bases são escolhas de coordenadas, não bases canônicas nem afirmações de naturalidade entre modelos.

Pela construção da AH.566, cada representante determina um 2-cociclo normalizado: é o fator de seção da lei associativa em \(N_c\times C_2\), para a seção \(t^v s^\epsilon\). Portanto os vetores de base acima têm representantes cociclos globais no grupo \(\Gamma_i\).

## 4. Relação com a UCT

As dimensões coincidem com AH.473:
\[
\dim H^2(M_1;\mathbb F_2)=6,\qquad
\dim H^2(M_2;\mathbb F_2)=\dim H^2(M_3;\mathbb F_2)=4.
\]
A base explícita ainda não foi identificada com uma decomposição específica entre a imagem da redução integral e a imagem do Bockstein. Essa comparação exige calcular os cociclos em uma base cochain-level compatível com os geradores usados nas etapas de UCT.

## Classificação

- **Demonstrado por álgebra linear exata:** sistemas de equações que caracterizam todas as tuplas válidas, postos das ações de gauge e bases dos quocientes.
- **Verificado computacionalmente:** equivalência entre as soluções dos sistemas lineares e o predicado relacional completo, independência dos representantes e dimensões 6/4/4.
- **Em aberto:** identificação dessas bases com os geradores UCT/Bockstein, matriz de mudança para uma base cohomológica geométrica e produtos cup entre os representantes.
- **Fora do escopo:** a torção de Whitehead em \(C_{15}\), que permanece não resolvida.

## Homologação

**Homologada:** CI `53063813698` (job `164314911586`) concluída com `success` no commit `5d781f4b65036523b05d2f17b1d8c8a4d8f843e3`. O log confirmou as dimensões 7/6/6 do espaço de tuplas válidas, postos de gauge 1/2/2 e dimensões 6/4/4 dos quocientes; confirmou também os sistemas lineares exatos e os representantes das bases indicadas. A identificação dos quocientes com (H^2) decorre da AH.566.
