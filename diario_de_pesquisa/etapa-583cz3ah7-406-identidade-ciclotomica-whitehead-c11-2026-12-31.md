# Etapa 583-CZ.3-AH.7.406 — expressão ciclotômica e condição residual em C11

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Objetivo

Prosseguir a etapa 405 calculando a avaliação de \(F_3\) em \(\zeta_{11}\) e identificando a restrição residual imposta pelo quadrado de Milnor. Não se presume que as unidades ciclotômicas encontradas formem, sem prova adicional, uma base fundamental de todas as unidades reais.

## 2. Identidade ciclotômica exata

Defina
\[
\zeta=\zeta_{11},\qquad \alpha_k=\zeta^k+\zeta^{-k},\quad 1\leq k\leq5.
\]
Para
\[
F_3=t-t^3+t^5-t^7+t^9,
\]
a redução em \(\mathbb Z[t]/(\Phi_{11}(t))\) fornece a identidade
\[
\boxed{F_3(\zeta)=
\zeta^5\alpha_1^{-3}\alpha_2^{-2}
\alpha_3^{-2}\alpha_4^{-2}\alpha_5^{-1}.}
\]
A identidade foi verificada exatamente no anel ciclotômico, usando inversos polinomiais módulo \(\Phi_{11}\). Além disso,
\[
\alpha_1\alpha_2\alpha_3\alpha_4\alpha_5=-1.
\]
Como \(\zeta^5\) e \(-1\) são unidades triviais no quociente de Whitehead, podemos eliminar \(\alpha_5\) e obter
\[
[F_3]=[\alpha_1]^{-2}[\alpha_2]^{-1}
[\alpha_3]^{-1}[\alpha_4]^{-1}.
\]
Consequentemente, na convenção das etapas 403–405,
\[
\boxed{\tau(f)=[\alpha_1]^2[\alpha_2][\alpha_3][\alpha_4].}
\]

## 3. Condição residual módulo 11

No quadrado de Milnor para o condutor primo 11, ponha \(\lambda=1-\zeta\). Então
\[
\mathbb Z[\zeta]/(\lambda)\cong\mathbb F_{11},
\qquad \zeta\mapsto1,\qquad \alpha_k\mapsto2.
\]
O elemento \(2\in\mathbb F_{11}^{\times}\) tem ordem \(10\). Assim, para um produto
\[
e=\alpha_1^{x_1}\alpha_2^{x_2}
\alpha_3^{x_3}\alpha_4^{x_4},
\]
a redução é \(2^{x_1+x_2+x_3+x_4}\). A compatibilidade com a componente \(\mathbb Z^\times=\{\pm1\}\) exige que esse resíduo pertença a \(\{\pm1\}\), o que equivale a
\[
x_1+x_2+x_3+x_4\equiv0\pmod5.
\]
Portanto, a classe calculada satisfaz a condição residual: seus expoentes são \((2,1,1,1)\), cuja soma é \(5\).

## 4. Coordenadas em um sub-reticulado explícito

No reticulado livre formal de expoentes de \(\alpha_1,\ldots,\alpha_4\), o subgrupo definido pela congruência de soma módulo 5 tem a base
\[
\gamma_1=\alpha_1\alpha_2^{-1},\quad
\gamma_2=\alpha_2\alpha_3^{-1},\quad
\gamma_3=\alpha_3\alpha_4^{-1},\quad
\gamma_4=\alpha_4^5.
\]
A torção tem a decomposição
\[
\boxed{\tau(f)=\gamma_1^2\gamma_2^3\gamma_3^4\gamma_4.}
\]
Logo suas coordenadas nesse sub-reticulado são \((2,3,4,1)\).

**Ressalva:** esta é uma base do reticulado de expoentes definido pela condição residual dentro do grupo gerado pelas unidades \(\alpha_1,\ldots,\alpha_4\). Ainda não foi demonstrado neste estudo que \(\alpha_1,\ldots,\alpha_4\) geram todo \(\mathcal O_{\mathbb Q(\zeta_{11}+\zeta_{11}^{-1})}^{\times}/\{\pm1\}\). Por isso, não promovemos \((2,3,4,1)\) a coordenadas em uma base integral de todo \(\operatorname{Wh}(C_{11})\).

## 5. Verificação computacional

O script \`simulacoes/torcao_whitehead_lens_11.py\` verifica agora:
- mapa de cadeias e inverso integral de \(F_3\) em \(\mathbb Z[C_{11}]\);
- identidade ciclotômica com \(\alpha_1,\ldots,\alpha_5\);
- relação \(\prod_{k=1}^5\alpha_k=-1\);
- condição residual \(2^5\equiv-1\pmod{11}\);
- decomposição das coordenadas \((2,1,1,1)\) na base \(\gamma\), resultando em \((2,3,4,1)\).

As verificações são algébricas exatas locais. Não foi executada CI remota.

## 6. Estado epistemológico e lacuna

- Identidade ciclotômica de \(F_3(\zeta_{11})\): verificada exatamente.
- Representante de \(\tau(f)\) em unidades reais ciclotômicas: obtido.
- Compatibilidade residual do quadrado de Milnor: verificada.
- Coordenadas no sub-reticulado ciclotômico explicitado: obtidas.
- Identificação desse sub-reticulado com o grupo completo de unidades reais e, portanto, com todo \(\operatorname{Wh}(C_{11})\): **pendente**.
- Fórmula geral para \(p\): **não estabelecida**.

## Referência estrutural

A decomposição usa o quadrado de Milnor e a descrição de \(K_1\) por unidades, conforme o método já documentado no capítulo 29 para \(C_7\). A extensão para \(C_{11}\) requer uma verificação independente do grupo de unidades reais e do índice das unidades ciclotômicas.
