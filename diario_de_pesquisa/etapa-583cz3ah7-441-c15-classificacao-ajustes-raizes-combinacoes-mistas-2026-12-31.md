# Etapa 583-CZ.3-AH.7.441-C15 — classificação dos ajustes por raízes da unidade nas combinações mistas

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`  
**Verificador:** \`verificadores/ah7441_c15_root_twisted_mixed_lattice.py\`

> **Desambiguação editorial:** o código AH.7.441 já aparece em registros anteriores do repositório. Este registro usa o qualificador C15 e não altera os documentos anteriores.

## 1. Pergunta e escopo

A AH.7.440-C15 determinou o reticulado de expoentes para o alvo normalizado
\[
(1,1,1,\eta_2^a\eta_4^b u_5^c)
\]
na decomposição racional de \(\mathbb Q[C_{15}]\) por condutores \(1,3,5,15\). O reticulado sem ajustes independentes de raízes foi
\[
\langle(4,0,0),(2,0,4),(0,1,0)\rangle,
\]
de índice 16.

Nesta etapa permitimos, em cada um dos quatro componentes, uma raiz da unidade arbitrária. O objetivo é classificar exatamente os expoentes \((a,b,c)\) para os quais existe alguma escolha de raízes que produza um levantamento integral em \(R=\mathbb Z[C_{15}]\). Não se confunde esse problema com a imagem completa de \(K_1(R)\).

A direção \(\eta_4\) continua independente: \(U_4=\eta_4-N\) é unidade integral. Basta classificar \((a,c)\).

## 2. Redução finita justificada

Da AH.7.440-C15, os levantamentos de \(\eta_2^4\), \(u_5^8\) e seus inversos são unidades de \(R\). Portanto a existência de levantamento após ajustes por raízes depende apenas de
\[
a\pmod4,\qquad c\pmod8.
\]
Há 32 classes de expoentes a examinar.

Em cada componente de condutor \(d\in\{1,3,5,15\}\), o grupo de raízes é \(\mu_{2d}\), de cardinalidade \(2d\). O número de escolhas independentes é
\[
2\cdot6\cdot10\cdot30=3600.
\]
Assim, a enumeração completa contém \(32\cdot3600=115200\) alvos.

Para cada alvo, a matriz de avaliação ciclotômica é racionalmente invertida. Sua determinante é \(30375=3^5 5^3\). Multiplicando a inversa por esse determinante, a integralidade é testada apenas por congruências inteiras, sem aritmética de ponto flutuante.

## 3. Resultado exato da enumeração

Os únicos resíduos \((a,c)\in\mathbb Z/4\times\mathbb Z/8\) para os quais algum ajuste por raízes admite levantamento integral são
\[
\boxed{(0,0),\ (1,6),\ (2,4),\ (3,2).}
\]
Para cada um desses quatro resíduos há exatamente 30 escolhas de raízes que funcionam. Para os outros 28 resíduos, nenhuma das 3600 escolhas funciona.

As 30 escolhas admissíveis têm uma descrição uniforme. Existe \(\epsilon\in\{\pm1\}\) e \(k\in\mathbb Z/15\) tais que a tupla de raízes é
\[
\boxed{
\left(
\epsilon,\,
\epsilon\zeta_3^{\,k},\,
\epsilon\zeta_5^{\,k},\,
\epsilon(-1)^a\zeta_{15}^{\,k}
\right).
}
\]
Em outras palavras, são as 15 potências diagonais de \(t\), com sinal global, multiplicadas pelo ajuste adicional de sinal no componente de condutor 15 quando \(a\) é ímpar. A unicidade do representante racional garante que a lista enumera os alvos e não apenas alguns representantes possíveis.

A condição sobre os expoentes é
\[
\boxed{c+2a\equiv0\pmod8.}
\]
Logo o reticulado no plano \((a,c)\) é
\[
L_{\rm twist}=\langle(1,6),(0,8)\rangle,
\qquad
[\mathbb Z^2:L_{\rm twist}]=8.
\]
Incluindo a direção livre \(b\), o reticulado de expoentes é
\[
\boxed{
\langle(1,0,6),(0,1,0),(0,0,8)\rangle
\subset\mathbb Z^3,
}
\]
de índice 8.

## 4. Levantamentos unitários explícitos

Para os quatro resíduos admissíveis, escolhemos o ajuste canônico
\[
(1,1,1,(-1)^a\eta_2^a u_5^c).
\]
Os representantes integrais de grau menor que 15, na base \(1,t,\ldots,t^{14}\), são:

\[
\begin{aligned}
P_{0,0}(t)={}&1,\\
P_{1,6}(t)={}&-13-8t-2t^2-4t^3-3t^4+7t^5+11t^6\\
&+6t^7+6t^8+11t^9+7t^{10}-3t^{11}\\
&-4t^{12}-2t^{13}-8t^{14},\\
P_{2,4}(t)={}&17+12t+6t^2+5t^3+t^4-8t^5-13t^6\\
&-11t^7-11t^8-13t^9-8t^{10}+t^{11}\\
&+5t^{12}+6t^{13}+12t^{14},\\
P_{3,2}(t)={}&-23-19t-11t^2-5t^3+2t^4+12t^5\\
&+17t^6+16t^7+16t^8+17t^9+12t^{10}\\
&+2t^{11}-5t^{12}-11t^{13}-19t^{14}.
\end{aligned}
\]

Os inversos integrais correspondentes são:

\[
\begin{aligned}
P_{0,0}^{-1}:&\ (1,0,0,0,0,0,0,0,0,0,0,0,0,0,0),\\
P_{1,6}^{-1}:&\ (-55,53,-50,45,-36,28,-17,5,5,-17,28,-36,45,-50,53),\\
P_{2,4}^{-1}:&\ (479,-468,437,-387,320,-239,148,-50,-50,148,-239,320,-387,437,-468),\\
P_{3,2}^{-1}:&\ (-4181,4090,-3820,3383,-2798,2091,-1292,437,437,-1292,2091,-2798,3383,-3820,4090).
\end{aligned}
\]
Cada vetor é interpretado como coeficientes em \(1,t,\ldots,t^{14}\). A multiplicação cíclica módulo \(t^{15}-1\) verifica, em cada um dos quatro casos,
\[
P_{a,c}(t)P_{a,c}^{-1}(t)=1.
\]
Portanto os levantamentos canônicos não são apenas integrais: são unidades de \(R\). Os outros 29 ajustes de cada classe obtêm-se multiplicando por \(\epsilon t^k\), que também é unidade.

## 5. Conclusão e relação com AH.7.440-C15

O ajuste independente por raízes amplia o reticulado de índice 16 da AH.7.440-C15 para um reticulado de índice 8. A nova classe de expoentes \((1,6)\), por exemplo, não admite o levantamento normalizado puro, mas admite o levantamento unitário após trocar o sinal apenas no componente de condutor 15. O mesmo ocorre com \((3,2)\).

O resultado classifica completamente, para a família de unidades \(\eta_2^a\eta_4^b u_5^c\), a existência de levantamento integral após ajustes independentes por raízes da unidade. Como os representantes admissíveis e seus inversos foram exibidos, a existência coincide aqui com a existência de levantamento unitário.

## 6. Classificação epistemológica e limites

- **Álgebra exata:** mapa de avaliação com determinante 30375; integralidade decidida por divisibilidade inteira após multiplicar pela matriz adjunta.
- **Enumeração exaustiva finita:** 115200 alvos, abrangendo os 32 resíduos de expoentes e todas as 3600 escolhas independentes de raízes.
- **Verificação de unidade:** quatro representantes canônicos e seus inversos multiplicam-se exatamente a 1 em \(R\).
- **Conclusão:** reticulado ajustado \(L_{\rm twist}=\langle(1,6),(0,8)\rangle\), índice 8, e sua extensão por \(b\).
- **Ainda não demonstrado:** que esse reticulado seja a imagem completa de \(K_1(R)\) em uma decomposição global; sua relação exata com as colagens internas de Milnor; coordenadas da torção residual em uma base integral de \(\operatorname{Wh}(C_{15})\); identificação da imagem da fronteira externa.
- **CI remota:** workflow específico adicionado; a aprovação deve ser confirmada no GitHub Actions antes de homologar a execução remota.

Não se faz alegação de originalidade ou prioridade.


## Nota de escopo — AH.7.445-C15

A classificação desta etapa é exata para a família \((\eta_2,\eta_4,u_5)\), que não é a base integral completa de \(E(K^+)/\{\pm1\}\). A AH.7.443-C15 corrigiu a base para \((\xi_2,\xi_4,u_5)\), e a AH.7.445-C15 estendeu a enumeração a essa base: o reticulado antigo é a sub-rede de índice 2 da rede de levantamentos completa na base real corrigida.
