# Estabilidade quantitativa de tangles mistos — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** proposição demonstrada para união finita de arcos e círculos disjuntos.

## Desenvolvimento

A versão anterior cobria apenas arcos próprios com extremos marcados e colares fixos. Para incluir componentes circulares, parametrizamos cada círculo por comprimento de arco em \(\mathbb R/L\mathbb Z\), usando a distância circular
\[
d_L(s,u)=\min\{|s-u|,L-|s-u|\}.
\]

A escala local é
\[
\ell=\min\{L/2,\pi/(6\kappa)\}
\]
para \(\kappa>0\), e \(L/2\) se \(\kappa=0\). Se \(\ell<L/2\), a separação mínima \(\sigma_c\) entre pares com \(d_L\ge\ell\) controla os pares não locais. Se \(\ell=L/2\), todos os pares distintos são tratados pelo argumento local ao longo do arco paramétrico mais curto.

A mesma integração da tangente usada para arcos mostra que perturbações com erro derivativo menor que \(1/4\) não criam autointerseções locais; a cota posicional \(\sigma_c/4\) controla pares não locais.

Para a união mista, a separação inicial \(\Delta>0\) entre quaisquer componentes e o deslocamento uniforme \(\varepsilon<\Delta/2\) garantem
\[
\operatorname{dist}(C_{i,t},C_{j,t})\ge\Delta-2\varepsilon>0.
\]
A união dos círculos e dos trechos centrais dos arcos é compacta e fica inteiramente no interior da bola. Hirsch, Teorema 1.3, estende a isotopia a difeotopia ambiente de suporte compacto, que fixa a fronteira.

## Ressalvas

A prova usa componentes iniciais e finais parametrizadas de modo compatível, colares fixos nos arcos e círculos inteiramente interiores. Não cobre extremidades móveis, pontos de fronteira compartilhados ou reconexões. As cotas são suficientes, não ótimas.

## Fonte verificada

M. W. Hirsch, *Differential Topology*, Chapter 8, §1, Theorem 1.3: a isotopia de uma subvariedade compacta cujo traço fica em \(M-\partial M\) estende-se a uma difeotopia de suporte compacto. Cópia digital consultada: https://virtualmath1.stanford.edu/~ralph/math215b/Hirsch.pdf.

A fórmula de reach/thickness para curvas e o tratamento de arcos já estão documentados em Cantarella et al. (2014); este resultado não é apresentado como novidade da teoria de reach.
