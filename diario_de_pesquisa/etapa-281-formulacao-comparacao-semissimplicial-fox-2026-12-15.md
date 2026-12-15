# Etapa 281 — Formulação da comparação cochain entre o núcleo semissimplicial e Fox–Wirtinger — 15/12/2026

## 1. Objetivo

Usar a cochain integral global \(U\) certificada nas Etapas 279–280 para construir uma comparação com a resolução de Fox da apresentação
\[
G=\langle a,b,c\mid r,s\rangle,\qquad
(a,b,c)=(m_2,m_1,m_3),
\]
e determinar qual gerador meridiano corresponde à cúspide geométrica *knot strand*.

A auditoria dos arquivos existentes mostra que a resolução de Fox está disponível, mas não há ainda um mapa celular marcado entre o núcleo semissimplicial e a espinha de Wirtinger.

## 2. O que os modelos fornecem

### Núcleo semissimplicial

O modelo por flags tem
\[
(f_0,f_1,f_2,f_3)=(128,800,1248,576)
\]
e diferencial de fronteira explicitamente computável. A cochain \(U\) está definida em todas as 800 arestas, é cociclo e restringe literalmente a \(U_\mu\) nas 216 arestas da cúspide strand.

### Resolução de Fox

A apresentação assférica tem a resolução livre
\[
0\to(\mathbb ZG)^2\xrightarrow{d_2}(\mathbb ZG)^3
\xrightarrow{d_1}\mathbb ZG\xrightarrow{\varepsilon}\mathbb Z\to0,
\]
com
\[
d_1(e_a)=a-1,\quad d_1(e_b)=b-1,\quad d_1(e_c)=c-1.
\]
A identificação dos geradores é \(a=m_2,b=m_1,c=m_3\). Após aplicar a augmentação, o complexo cochain trivial tem \(C^1=\mathbb Z^3\), diferencial nulo, e base meridiana \(u_a,u_b,u_c\).

A assfericidade e a equivalência homotópica entre o complexo de dois relatores e a espinha de Wirtinger foram demonstradas na Etapa 219. Isso garante uma equivalência homotópica abstrata, mas não escolhe um representante celular concreto entre os dois modelos.

## 3. Forma necessária de um mapa de comparação

Fixe um ponto-base no 1-esqueleto semissimplicial e uma árvore geradora \(T\). Para cada aresta orientada \(e:v\to w\), a árvore define um laço baseado
\[
\gamma_e=p_v\,e\,p_w^{-1},
\]
onde \(p_v,p_w\) são os caminhos da árvore desde o ponto-base.

Para obter um mapa ao complexo de Fox, é necessário atribuir a cada \(\gamma_e\) uma palavra
\[
g_e\in F(a,b,c)
\]
que represente sua classe no grupo fundamental, com as relações dos 2-simplexos impondo trivialidade dos produtos de palavras em torno das faces. Uma vez feita essa rotulagem, a aplicação de cadeias em grau um tem a forma
\[
e\longmapsto g_e-1
=\sum_{x\in\{a,b,c\}}(x-1)D_x(g_e),
\]
usando as derivadas de Fox à direita.

Essa fórmula é exata no anel de grupo livre. Para estendê-la ao grau dois, cada face semissimplicial precisa ser preenchida por uma combinação explícita das duas 2-células de Fox, com coeficientes em \(\mathbb ZG\). A identidade de Fox garante que a fronteira dessa combinação coincide com a imagem da fronteira da face, mas encontrar os coeficientes exige as palavras \(g_e\) e os preenchimentos.

## 4. Consequência para a cochain global

Depois de fixada a comparação, a imagem de \(U\) em \(C^1\) de Fox, com coeficientes triviais, será determinada por seus períodos em três laços que representem \(a,b,c\):
\[
\Phi^1([U])=
\bigl(\langle U,\gamma_a\rangle,
      \langle U,\gamma_b\rangle,
      \langle U,\gamma_c\rangle\bigr)\in\mathbb Z^3.
\]
A matriz de comparação em \(H^1\) é unimodular, pois ambos os complexos são modelos de \(K(G,1)\) e a equivalência homotópica induz isomorfismo integral em \(H^1\).

Entretanto, a condição \(i_s^*U=U_\mu\) determina apenas o período unitário sobre o meridiano geométrico da cúspide strand. Sem o caminho marcado que identifica esse meridiano com um dos \(m_i\), ela não determina qual coordenada de \(\mathbb Z^3\) é a coordenada \(a\), \(b\) ou \(c\). Não é legítimo escolher o índice pela ordem das cúspides, pelo número de triângulos ou pela semelhança visual de diagramas.

## 5. Auditoria de dados e bloqueio preciso

Os arquivos foram reabertos:
- \`scripts/borromean_semisimplicial_core.py\`: fornece o quociente por flags e as incidências;
- \`scripts/borromean_fox_full_resolution_audit.py\`: fornece as derivadas completas de Fox;
- \`scripts/borromean_fox_graded_bridge.py\`: verifica a ponte graduada/Magnus, não a comparação topológica marcada;
- \`scripts/borromean_wirtinger_tietze.py\`: verifica a eliminação de geradores e as palavras de longitude;
- Etapas 179, 219, 220, 227 e 235: fixam as convenções algébricas e o motivo pelo qual os diferenciais de Fox, sozinhos, não definem a diagonal ou a comparação cochain.

**Dado ausente:** não há uma tabela de palavras \(g_e\) para as arestas do núcleo, nem caminhos edge-path marcados para \(a,b,c\) no 1-esqueleto, nem preenchimentos das 1.248 faces nas duas 2-células de Fox. A árvore geradora, por si só, não resolve isso: ela apenas transforma uma rotulagem topológica já conhecida em laços baseados.

## 6. Resultado da etapa

**Estabelecido:**
1. a equivalência homotópica abstrata entre os dois modelos;
2. a forma algébrica exata que um mapa de comparação deve satisfazer;
3. a fórmula de transporte de \(U\) por avaliação em três laços marcados;
4. a unimodularidade da comparação induzida em \(H^1\).

**Não estabelecido:**
1. mapa celular explícito em graus 0, 1 e 2;
2. palavras \(g_e\) para as arestas do núcleo;
3. vetor numérico \(\Phi^1([U])\) na base \((u_a,u_b,u_c)\);
4. identificação do meridiano strand com \(m_1,m_2\) ou \(m_3\).

Não se reivindica nesta etapa que a cochain \(U\) tenha sido transportada para Fox. O bloqueio é de marcação topológica concreta, não de existência abstrata.

## 7. Próxima etapa — Etapa 282

Construir a marcação do 1-esqueleto a partir de uma apresentação topológica explícita do exterior:
1. escolher uma árvore geradora do 1-esqueleto semissimplicial;
2. escolher um conjunto de laços edge-path que gere \(\pi_1\);
3. construir uma equivalência marcada com a espinha de Wirtinger usando os caminhos de basamento do diagrama de Meilhan;
4. verificar, face a face, as palavras dos 2-simplexos e sua expressão como consequências de \(r,s\);
5. só então avaliar \(U\) nos laços que representam \(a,b,c\).

A primeira meta é uma apresentação marcada do grupo fundamental do núcleo semissimplicial. Sem ela, não se pode atribuir corretamente o vetor de cochain na base Fox.
