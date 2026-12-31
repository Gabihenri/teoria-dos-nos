# Etapa 583-CZ.3-AH.7.421 — mapas de posto em K₀ nos pullbacks de C15

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Escopo

Continuamos diretamente a etapa AH.7.420. Os três grupos dos anéis de colagem já estão determinados; agora calculamos as aplicações induzidas em K₀ no nível dos postos. Não recalculamos os grupos K₁, as fatorações nem os resultantes.

## 2. Lema de posto em anéis conexos

Se \(S\) é um anel comutativo conexo, o posto de um módulo projetivo finitamente gerado é localmente constante em \(\operatorname{Spec}(S)\), portanto constante. Assim existe um homomorfismo
\[
\operatorname{rk}:K_0(S)\longrightarrow\mathbb Z,
\]
e a classe do módulo livre \(S\) tem posto 1.

Os blocos \(A\) e \(B\) da etapa 407 são conexos. De fato,
\[
A=\mathbb Z\times_{\mathbb F_5}\mathbb Z[\zeta_5],
\qquad
B=\mathbb Z[\zeta_3]\times_{\mathbb F_{25}}\mathbb Z[\zeta_{15}].
\]
Os fatores laterais são domínios, logo seus únicos idempotentes são 0 e 1. Um idempotente no pullback é um par de idempotentes com a mesma imagem no anel de colagem, que é não nulo; os pares mistos (0,1) e (1,0) não podem ter imagens iguais. Restam apenas 0 e 1. Portanto \(A\) e \(B\) não têm idempotentes não triviais e são conexos.

## 3. Mapa externo em K₀

O anel externo de colagem é
\[
C_0=\mathbb F_3\times\mathbb F_{81},
\qquad K_0(C_0)=\mathbb Z^2.
\]
A redução de um projetivo de posto \(r\) sobre qualquer um dos blocos conexos \(A\) ou \(B\) tem dimensão \(r\) em cada fator de corpo de \(C_0\). Portanto, identificando os mapas por extensão de escala,
\[
K_0(A)\longrightarrow K_0(C_0),\quad x\longmapsto
(\operatorname{rk}_A x,\operatorname{rk}_A x),
\]
e analogamente
\[
K_0(B)\longrightarrow K_0(C_0),\quad y\longmapsto
(\operatorname{rk}_B y,\operatorname{rk}_B y).
\]
Na aplicação de diferença da sequência de Mayer–Vietoris,
\[
\Delta_0:K_0(A)\oplus K_0(B)\longrightarrow\mathbb Z^2,
\]
temos, assim,
\[
\boxed{\Delta_0(x,y)=
(\operatorname{rk}_A x-\operatorname{rk}_B y,\,
 \operatorname{rk}_A x-\operatorname{rk}_B y).}
\]
Como os módulos livres \(A\) e \(B\) realizam posto 1, a imagem é exatamente
\[
\boxed{\operatorname{im}\Delta_0=\mathbb Z(1,1).}
\]
Este é um cálculo completo da imagem do mapa externo em K₀, embora não seja um cálculo dos grupos \(K_0(A)\) ou \(K_0(B)\).

## 4. Mapas internos de posto

No pullback interno de \(A\), os fatores são \(\mathbb Z\) e \(\mathbb Z[\zeta_5]\), ambos domínios, e a colagem é \(\mathbb F_5\). Os mapas de K₀ para o anel de colagem são os postos:
\[
K_0(\mathbb Z)\oplus K_0(\mathbb Z[\zeta_5])
\longrightarrow K_0(\mathbb F_5)=\mathbb Z,
\quad (x,y)\longmapsto
\operatorname{rk}(x)-\operatorname{rk}(y).
\]
A imagem é \(\mathbb Z\), pois ambos os módulos livres têm posto 1.

No pullback interno de \(B\), os fatores são \(\mathbb Z[\zeta_3]\) e \(\mathbb Z[\zeta_{15}]\), também domínios, e a colagem é \(\mathbb F_{25}\). Analogamente,
\[
K_0(\mathbb Z[\zeta_3])\oplus K_0(\mathbb Z[\zeta_{15}])
\longrightarrow K_0(\mathbb F_{25})=\mathbb Z
\]
é a diferença dos postos e tem imagem \(\mathbb Z\).

Essas afirmações usam apenas postos; não pressupõem que os grupos K₀ dos anéis de inteiros sejam livres de posto 1 nem que seus grupos de classes sejam triviais.

## 5. O que a exatidão permite concluir

Para o quadrado externo, a sequência clássica termina, no trecho considerado, em
\[
K_0(R)\longrightarrow K_0(A)\oplus K_0(B)
\xrightarrow{\Delta_0}\mathbb Z^2.
\]
Como \(\operatorname{im}\Delta_0=\mathbb Z(1,1)\), o núcleo de \(\Delta_0\) é caracterizado exatamente por
\[
\operatorname{rk}_A(x)=\operatorname{rk}_B(y).
\]
Pela exatidão, a imagem de \(K_0(R)\) em \(K_0(A)\oplus K_0(B)\) é precisamente esse subgrupo de pares de classes com postos iguais.

Isso não determina \(K_0(R)\): o núcleo do mapa de restrição \(K_0(R)\to K_0(A)\oplus K_0(B)\), que é a imagem da fronteira anterior \(K_1(C_0)\to K_0(R)\), continua desconhecido. Tampouco se pode prolongar automaticamente a sequência clássica para inferir um grupo \(K_{-1}\) neste argumento.

## 6. Classificação e pendências

**Demonstrado:** conexidade dos dois blocos por idempotentes; fórmulas dos três mapas de posto; imagem diagonal \(\mathbb Z(1,1)\) no quadrado externo; imagens totais \(\mathbb Z\) nos dois quadrados internos.

**Ainda aberto:** estrutura completa de \(K_0(A)\), \(K_0(B)\), \(K_0(R)\); fronteiras \(K_1(C_i)\to K_0(P_i)\); classe de \(F_3^{(4)}\) em \(\operatorname{Wh}(C_{15})\).

Nenhum script foi alterado ou executado nesta etapa. Nenhuma CI remota foi executada.

## 7. Referência

- H. Bass, *Algebraic K-Theory*, Theorem 2.6 (Mayer–Vietoris para quadrados de Milnor), versão digital: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kbook.pdf. A sequência usada é exatamente a sequência finita \(K_1\)-\(K_0\); não se supõe continuação automática para graus negativos.
