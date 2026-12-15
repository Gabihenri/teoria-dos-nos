# Etapa 359 — Bijeção \(H^1(C_3,K)\to H^1(C_3,G)\) — 15/12/2026

## Resultado principal

Seja
\[
1\longrightarrow K\longrightarrow G
\xrightarrow{\rho}V_4\longrightarrow1
\]
a sequência equivariante da Etapa 337, com \(K=\ker\rho\), e seja \(q\) a ação de \(C_3\) em \(V_4\) que permuta ciclicamente seus três elementos não triviais.

A inclusão \(K\hookrightarrow G\) induz uma bijeção:
\[
\boxed{H^1(C_3,K)\ \xrightarrow{\;\cong\;}\ H^1(C_3,G).}
\]

Isso fortalece a redução de representantes da Etapa 341: não apenas toda classe possui representante em \(K\), como duas classes representadas em \(K\) que se tornam equivalentes por conjugação torcida em \(G\) já eram equivalentes em \(K\).

## 1. Cálculo explícito em \(V_4\)

Identifique \(V_4\cong\mathbb F_2^2\) na base \((m_1,m_2)\). A ação cíclica tem matriz
\[
T=\begin{pmatrix}0&1\\1&1\end{pmatrix}.
\]
Ela percorre
\[
(1,0)\mapsto(0,1)\mapsto(1,1)\mapsto(1,0).
\]
Portanto,
\[
V_4^{C_3}=\{0\}.
\]

Além disso, para todo \(v\in V_4\),
\[
v+T v+T^2v=0.
\]
Assim, todo elemento de \(V_4\) é cociclo. O mapa de cobordos
\[
\delta(u)=u^{-1}T(u)
\]
é, em notação aditiva, \(u\mapsto u+T u=(I+T)u\). Como \(I+T\) tem determinante 1 em \(\mathbb F_2\), ele é bijetivo. Logo
\[
H^1(C_3,V_4)=0.
\]

## 2. Sobrejetividade

Seja \(g\in G\) um cociclo:
\[
g\,\sigma(g)\,\sigma^2(g)=1.
\]
Sua imagem \(\bar g=\rho(g)\) é um cociclo em \(V_4\). Como \(H^1(C_3,V_4)=0\), existe \(\bar h\in V_4\) tal que
\[
\bar g=\bar h^{-1}q(\bar h).
\]
Escolha um levantamento \(h\in G\) de \(\bar h\). O cociclo torcido equivalente
\[
g'=h\,g\,\sigma(h^{-1})
\]
tem imagem
\[
\rho(g')=\bar h\,\bar g\,q(\bar h^{-1})=1.
\]
Portanto \(g'\in K\). Toda classe de \(H^1(C_3,G)\) vem de \(H^1(C_3,K)\).

## 3. Injetividade

Suponha \(k_1,k_2\in K\) e que sejam equivalentes por um conjugador \(h\in G\):
\[
k_2=h\,k_1\,\sigma(h^{-1}).
\]
Aplicando \(\rho\), obtemos
\[
1=\bar h\,q(\bar h^{-1}),
\]
ou seja, \(\bar h=q(\bar h)\). Como \(V_4^{C_3}=\{0\}\), segue que \(\bar h=1\), portanto \(h\in K\).

Assim, qualquer equivalência torcida entre cociclos de \(K\) já ocorre dentro de \(K\). A aplicação induzida em \(H^1\) é injetiva.

## 4. Consequência geométrica

Sob as hipóteses geométricas da Etapa 358, as classes de \(H^1(C_3,G)\) contam as componentes do locus fixo no complemento hiperbólico \(M=\mathbb H^3/G\), enquanto \(H^1(C_3,K)\) conta as componentes correspondentes no recobrimento \(M_K=\mathbb H^3/K\).

A bijeção mostra que esses conjuntos de componentes têm a mesma cardinalidade. Em termos do levantamento do locus fixo, cada componente de \(M\) tem exatamente uma componente de levantamento que é preservada pela ação levantada de \(C_3\); as demais folhas podem ser permutadas entre si.

Essa última interpretação decorre da ação afim de \(C_3\) nas quatro folhas: a parte linear é \(T\), sem vetores fixos não nulos, e o mapa \(I-T\) é invertível. Não se afirma que a preimagem total de cada componente tenha apenas uma folha: são quatro folhas, mas somente uma é individualmente invariante.



## 4.1. Levantamento geométrico: monodromia e folha fixa única

O quociente orbifold é \(A_4=V_4\rtimes C_3\). A imagem de qualquer isotropia local de ordem três tem a forma \(x=(v,q)\), com \(v\in V_4\). Se \(u\in V_4\) centraliza \(x\), a igualdade
\[
(u,1)(v,q)=(v,q)(u,1)
\]
na notação semidireta reduz-se a \(u=q(u)\). Como \(V_4^{C_3}=0\), segue
\[
C_{A_4}(x)\cap V_4=\{1\}.
\]

O grupo fundamental de uma componente geodésica singular é o subgrupo cíclico de translações que centraliza seu elemento elíptico. Sua imagem em \(V_4\) é, portanto, trivial. Consequentemente, a preimagem dessa componente no recobrimento regular de grau quatro \(M_K\to M\) consiste em quatro componentes, cada uma mapeando com grau um.

A ação levantada de \(C_3\) permuta essas quatro componentes de modo afim, com parte linear \(q\). Para qualquer termo de translação \(v\), a transformação das folhas tem forma \(x\mapsto v+q(x)\). Como \(I-q\) é invertível em \(V_4\), essa transformação tem exatamente um ponto fixo. Portanto, exatamente uma das quatro componentes levantadas é preservada individualmente por \(C_3\); as outras três são permutadas ciclicamente.

O verificador da Etapa 359 testa exaustivamente os quatro valores de \(v\), os quatro possíveis elementos \(u\in V_4\) e as quatro ações afins nas folhas.

## 5. O que foi e não foi resolvido

**Provado:** a classificação não abeliana pode ser feita em \(K\) sem perda nem duplicação de classes:
\[
H^1(C_3,K)\cong H^1(C_3,G).
\]

**Ainda em aberto:** determinar o conjunto \(H^1(C_3,K)\), suas classes e sua cardinalidade. Portanto, a quantidade de componentes do enlace geodésico singular continua desconhecida.

## Reprodutibilidade

- Script: scripts/borromean_stage359_cohomology_bijection_V4.py
- Certificado: certificados/borromean_stage359_cohomology_bijection_V4.json
- Entrada: certificados/borromean_stage337_A4_equivariant_finite_quotient.json
- CI dedicada: .github/workflows/borromean-stage359.yml

**Classificação:** teorema algébrico provado, com verificação exaustiva do módulo \(V_4\); aplicação geométrica depende das hipóteses explicitadas na Etapa 358.

## Verificação computacional

A CI dedicada concluiu com `success`: [execução 49498734395](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49498734395). O certificado confirma os quatro cociclos de V4, a bijetividade do mapa de cobordos, a ausência de vetores fixos não nulos, a interseção trivial dos centralizadores com V4 e exatamente uma folha fixa em cada uma das quatro ações afins testadas.

Certificado: certificados/borromean_stage359_cohomology_bijection_V4.json.
