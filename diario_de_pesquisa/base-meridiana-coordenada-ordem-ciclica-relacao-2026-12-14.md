# Base meridiana coordenada: caminhos, ordem cíclica e relação — 14/12/2026

**Classificação:** construção topológica explícita por convenção; consequência de apresentação padrão de esfera puncturada. Não é uma identificação dos arcos cinzentos da Figura 12(b) com geradores.

## 1. Pontos e ordem cíclica

Usamos a identificação de Lewark–Zibrowius:
\[
P=\{\pm e^{\pm i\pi/4}\}\subset S^1,
\]
com o puncture especial no extremo superior esquerdo
\[
p_*=-e^{-i\pi/4}.
\]
Nossa numeração dos demais pontos é
\[
p_1=e^{i\pi/4},\quad p_2=e^{-i\pi/4},\quad p_3=-e^{i\pi/4}.
\]
Na orientação positiva usual do plano complexo, a ordem cíclica anti-horária é
\[
p_1,\ p_*,\ p_3,\ p_2.
\]
A ordem não coincide com a lista numérica (p_1,p_2,p_3); isso importa ao escrever a relação entre meridianos.

## 2. Árvore de caminhos-base

Fixamos (x_0=0). Para cada puncture (p_j), escolhemos o segmento radial
\[
r_j(t)=t p_j,\qquad 0\leq t<1,
\]
e analogamente (r_*(t)=tp_*). Os quatro caminhos são disjuntos dois a dois fora do ponto-base. Para definir laços propriamente, truncamos cada raio em um pequeno círculo (C_j) em torno do puncture correspondente, sem tocar os outros círculos.

Seja (c_j) uma volta positiva (anti-horária na carta complexa orientada) em (C_j). Definimos
\[
m_j=r_j*c_j*r_j^{-1},\qquad
m_*=r_* * c_* * r_*^{-1}.
\]
Aqui (*) entre caminhos significa concatenação; não confundir com o puncture especial.

## 3. Relação e base livre

Com a convenção de composição escolhida para que a ordem dos fatores siga a ordem cíclica acima, a apresentação padrão é
\[
\pi_1(S^2\setminus P,x_0)
=\langle m_1,m_*,m_3,m_2\mid
m_1m_*m_3m_2=1\rangle.
\]
Consequentemente,
\[
m_*=m_1^{-1}m_2^{-1}m_3^{-1}
\]
com a convenção de produto acima. Assim, podemos tomar
\[
\boxed{\pi_1(S^2\setminus P,x_0)\cong
F(m_1,m_2,m_3).}
\]
A inversão da convenção de concatenação ou da orientação da esfera inverte/ordena diferentemente a relação. O conteúdo invariável é que há quatro meridianos periféricos com uma única relação esférica e o grupo é livre de posto três. A ordem escrita acima é parte explícita da convenção deste registro.

## 4. Figura própria

Foi adicionada ao repositório uma figura esquemática:
[figuras/base-meridiana-esfera-puncturada.svg](../figuras/base-meridiana-esfera-puncturada.svg).

Ela mostra os quatro punctures, o ponto-base, os quatro raios e os meridianos. É um esquema de nossa escolha de base, não uma reconstrução dos arcos parametrizadores cinzentos nem do quiver da Figura 12(b). As setas dos círculos são esquemáticas; a orientação matemática é definida no texto como positiva na carta complexa.

## 5. O que ainda não foi obtido

Não atribuímos palavras a \(\alpha_1,\alpha_2\). O artigo não usa esses símbolos para os arcos cinzentos. A construção acima só permite escrever palavras de laços que sejam efetivamente especificados como caminhos fechados baseados em (x_0). Os arcos parametrizadores têm extremidades em (p_*); para convertê-los em laços seria necessário escolher truncamentos e caminhos de conexão, escolha que não é determinada pelo artigo.

O próximo passo será interpretar a parametrização como um sistema de cortes/arcos e distinguir:
1. os componentes do complemento dos arcos;
2. os caminhos admissíveis entre pontos de interseção;
3. as classes de laços que surgem apenas após escolher conexões ao ponto-base;
4. os caminhos no quiver embutido, que determinam os rótulos algébricos (b_\alpha\).

A informação da Figura 12(b) sobre homotopia relativa à parametrização pertence ao item 4 e não se reduz automaticamente ao grupo livre meridiano.

## 6. Fonte

L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *J. reine angew. Math.* 816 (2024), 241–296, DOI 10.1515/crelle-2024-0061. Para a localização dos quatro punctures e a identificação do especial, seção 5.2, p. 272; para a parametrização e o quiver, Figura 12(b), p. 271; para o recobrimento duplo ramificado e o levantamento vertical/horizontal, seção 6.3, p. 281.

Estudo em andamento; sem alegação de originalidade/prioridade; bibliografia preliminar. A base, o ponto-base, a numeração e a convenção de produto são escolhas explícitas deste estudo.
