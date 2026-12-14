# Ação de D₀ sobre as duas famílias de arcos da parametrização — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cálculo linear confirmado pela leitura da Figura 13(d); identificação topológica final dos arcos no quociente ainda requer fixar a convenção de deck e endpoints.

## 1. Leitura geométrica decisiva da Figura 13(d)

A inspeção em alta resolução da Figura 13(d), p. 1498 de *Thin links and Conway spheres*, permite distinguir no levantamento duas famílias de faixas pontilhadas:
- faixas horizontais;
- faixas verticais.

Elas são as pré-imagens das duas regiões/arcos da parametrização por dois arcos pontilhados descrita no §5.1. O artigo declara que a parametrização é levantada ao recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), e que os arcos terminam nos vértices dos quadrados especiais (texto do §6.1, p. 1500).

A figura é uma ilustração do tangle \(P_{2,-3}\); para a ação abstrata da matriz, usamos a descrição do §5.3: a matriz \(\begin{pmatrix}q&r\\p&s\end{pmatrix}\) age no mapping class group e leva retas de slope zero a retas de slope \(p/q\).

## 2. Cálculo da imagem das famílias

Para a matriz investigada
\[
D_0=\begin{pmatrix}1&2\\0&1\end{pmatrix},
\qquad D_0(x,y)=(x+2y,y),
\]
uma linha horizontal \(H_c=\{(x,c):x\in\mathbb R\}\) satisfaz
\[
D_0(H_c)=H_c,
\]
como conjunto: a restrição é apenas a translação \(x\mapsto x+2c\).

Uma linha vertical \(V_c=\{(c,y):y\in\mathbb R\}\) é enviada à linha
\[
D_0(V_c)=\{(c+2y,y):y\in\mathbb R\},
\]
cuja equação nas coordenadas de chegada \((X,Y)\) é
\[
X-2Y=c.
\]
Portanto, a família vertical é inclinada; não permanece a família vertical da parametrização fixa.

A inversa confirma a assimetria:
\[
D_0^{-1}(X,Y)=(X-2Y,Y).
\]
Assim, a pré-imagem de uma horizontal é horizontal, enquanto a imagem direta da família vertical é oblíqua.

## 3. Consequência para os dois arcos pontilhados

A leitura do levantamento mostra que a parametrização não deve ser tratada como se ambos os arcos fossem fixados por \(D_0\). No nível dos suportes lineares:
- o membro horizontal é preservado como conjunto;
- o membro vertical é enviado a um representante inclinado.

Isso já impede usar a frase “a matriz preserva a rede, logo preserva a parametrização fixa”. A rede de punctures pode ser preservada sem que o sistema escolhido de arcos parametrizadores seja preservado.

Há uma ressalva topológica importante: os arcos da esfera são arcos pontilhados com endpoints em vértices de quadrados, e não simplesmente linhas completas. Para concluir se o arco vertical transformado é isotópico ao arco original, ou qual classe relativa ele representa, ainda é necessário:
1. selecionar um lift específico de cada arco e nomear seus endpoints;
2. calcular o deslocamento dos endpoints e a classe do caminho transformado;
3. comparar caminhos relativos no recobrimento, permitindo apenas as transformações de deck realmente correspondentes ao mesmo arco no quociente.

Não afirmamos aqui que os arcos são trocados, nem que o arco inclinado é não isotópico ao original. O cálculo mostra a imagem do suporte linear e delimita a questão topológica restante.

## 4. Implicação para a graduação de Khovanov

Como os geradores são as interseções da multicurva com os arcos parametrizadores, a bijeção de geradores não pode ser obtida apenas pela ação da matriz sobre a curva. É necessário transportar também o sistema de arcos, ou então comparar a curva transformada com os arcos fixos.

Somente após essa identificação será legítimo associar os pontos de interseção e calcular domínios. A fórmula de graduação disponível é
\[
\delta(x')-\delta(x)=-2e(\varphi),
\]
para um domínio de conexão \(\varphi\), conforme Corolário 6.4 do artigo. Ela não determina, por si só, o shift global.

## 5. Fonte primária

A. Kotelskiy, L. Watson e C. Zibrowius, *Thin links and Conway spheres*, Compositio Mathematica 160 (2024), 1467–1524, DOI 10.1112/S0010437X24007152.

- Figura 13(c–d), p. 1498: parametrização e levantamento das duas famílias de faixas.
- §5.1: dois arcos pontilhados como parametrização de \(S^2_{4,*}\).
- §5.3, p. 1500: ação da matriz \(\begin{pmatrix}q&r\\p&s\end{pmatrix}\), com \(qs-pr=1\), e interpretação de slopes.
- §6.1, p. 1500: endpoints dos arcos nos vértices dos quadrados especiais.
- Corolário 6.4, p. 1501: fórmula para a diferença de graduação \(\delta\).

PDF: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7E6B29AF00C22F45123EED9AE7F1EEA8/S0010437X24007152a.pdf/thin-links-and-conway-spheres.pdf

## Conclusão

O cálculo novo é assimétrico e explícito: \(D_0\) preserva a família horizontal de suportes, mas inclina a família vertical. Portanto, não temos uma preservação ponto a ponto da parametrização fixa por dois arcos. O efeito topológico exato no quociente e a consequência na bijeção dos geradores de \(s_2(0)\) continuam em aberto. Nenhum shift graduado foi inferido.
