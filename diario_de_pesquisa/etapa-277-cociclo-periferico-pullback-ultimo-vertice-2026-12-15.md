# Etapa 277 — Cociclo periférico explícito na subdivisão baricêntrica — 15/12/2026

## 1. Resultado

Foi encontrada uma construção explícita e integral de um cociclo na subdivisão baricêntrica da cúspide strand que puxa exatamente \(u_\mu\) pela aplicação de subdivisão \(S_1\). A construção não exige resolver numericamente um sistema de 216 incógnitas: é o pullback de \(u_\mu\) pela aplicação simplicial de último vértice.

Isto resolve a extensão **na fronteira da cúspide**, não a extensão ao núcleo tridimensional.

## 2. Aplicação simplicial de último vértice

Considere a triangulação periférica original \(K=T_s\). Para cada célula não vazia \(\sigma\) de \(K\), escolha como imagem do seu baricentro o maior vértice global de \(\sigma\), segundo a ordem já fixada nos 12 vértices:
\[
\ell(\sigma)=\max\{v:v\in\sigma\}.
\]
Em um flag
\[
\sigma_0<\sigma_1<\cdots<\sigma_q,
\]
as imagens satisfazem
\[
\ell(\sigma_0)\le\ell(\sigma_1)\le\cdots\le\ell(\sigma_q),
\]
portanto definem uma aplicação simplicial
\[
\ell:\operatorname{sd}K\longrightarrow K.
\]
Quando duas imagens consecutivas coincidem, a aresta correspondente é degenerada e sua imagem em cadeias é zero.

A definição é compatível com as identificações do toro: cada célula global tem o mesmo conjunto de vértices em todas as suas ocorrências locais. O script verifica essa compatibilidade em cada órbita de flags de arestas.

## 3. Construção da cochain

Seja \(u_\mu\in C^1(K;\mathbb Z)\) o cociclo da Etapa 272. Definimos
\[
\boxed{U_\mu=\ell^*(u_\mu)\in C^1(\operatorname{sd}K;\mathbb Z)}
\]
por
\[
U_\mu([b_{\sigma_0},b_{\sigma_1}])
=
u_\mu([\ell(\sigma_0),\ell(\sigma_1)]),
\]
com valor zero se as duas imagens coincidirem.

Como o pullback por aplicação simplicial comuta com o cobordo,
\[
\delta U_\mu
=\delta\ell^*(u_\mu)
=\ell^*(\delta u_\mu)=0.
\]
Logo \(U_\mu\) é um cociclo integral em todas as 216 arestas e nas 144 faces da subdivisão.

A mesma construção foi incluída para \(u_\lambda\), como controle independente da aplicação de último vértice. Isso não significa que \(u_\lambda\) se estenda ao núcleo; apenas reproduz sua classe na fronteira.

## 4. Compatibilidade exata com \(S_1\)

Considere uma aresta antiga orientada \(e=[a,b]\), com \(a<b\), e seu baricentro \(b_e\). Pela convenção da Etapa 276,
\[
S_1(e)=[b_a,b_e]-[b_b,b_e].
\]
A aplicação de último vértice envia
\[
[b_a,b_e]\longmapsto[a,b],
\qquad
[b_b,b_e]\longmapsto[b,b]=0.
\]
Portanto,
\[
\boxed{U_\mu(S_1(e))=u_\mu(e).}
\]
A igualdade é literal, não apenas igualdade de classes módulo cobordos.

O mesmo argumento dá \(U_\lambda(S_1(e))=u_\lambda(e)\).

## 5. Certificados computacionais incorporados

O script \`scripts/borromean_strand_cusp_subdivision_map.py\` foi ampliado para construir os valores de \(U_\mu\) e \(U_\lambda\) nas órbitas de arestas do subcomplexo strand. Ele contém asserções para:
1. a aplicação de último vértice estar bem definida em cada órbita de flags de arestas;
2. \(\delta U_\mu=0\) e \(\delta U_\lambda=0\) nas 144 faces;
3. \(U_\mu(S_1(e_i))=u_\mu(e_i)\) e \(U_\lambda(S_1(e_i))=u_\lambda(e_i)\) nas 36 arestas antigas.

A versão atual do script foi revisada quanto ao uso dos IDs de órbitas de arestas — não identifica arestas apenas pelo par de extremos, evitando colapsar arestas paralelas caso ocorram.

**Estado de execução:** as asserções foram adicionadas ao script, mas não há execução de GitHub Actions reportada para este commit. Assim, a prova matemática decorre da construção simplicial e da naturalidade do pullback; a reprodução automatizada deve ser considerada pendente até a execução efetiva do script.

## 6. O que está resolvido e o que não está

**Resolvido matematicamente:** existe uma cochain integral \(U_\mu\) na subdivisão baricêntrica do toro strand, fechada, com restrição exata \(U_\mu\circ S_1=u_\mu\). Portanto, a classe meridiana periférica foi transportada sem perda para o subcomplexo da fronteira do núcleo semissimplicial.

**Não resolvido:** encontrar \(U\in C^1(M;\mathbb Z)\) no núcleo compacto, com
\[
\delta U=0,\qquad i^*U=U_\mu
\]
ou, mais geralmente, \(i^*[U]=[U_\mu]\). O pullback pela aplicação de último vértice é definido apenas no toro; não fornece por si só valores nas arestas interiores do núcleo.

Também permanece pendente identificar qual \(m_i\) do sistema de Wirtinger de Meilhan corresponde à cúspide strand.

## 7. Próxima etapa — Etapa 278

1. Extrair do quociente semissimplicial 3D as 216 arestas e 144 faces do toro strand como subcomplexo marcado.
2. Construir a matriz integral de cobordo \(\delta:C^1(M;\mathbb Z)\to C^2(M;\mathbb Z)\) usando as 1.248 faces do núcleo.
3. Impor \(i^*U=U_\mu\) nas 216 arestas de fronteira, ou uma condição cohomóloga equivalente com 72 variáveis de 0-cochain.
4. Resolver o sistema diofantino e certificar todas as 1.248 equações de cociclo.

Se o sistema não tiver solução, a obstrução será registrada como tal; não se presumirá extensão a partir do resultado periférico.

## 8. Classificação

Construção cohomológica explícita por pullback simplicial, com coeficientes inteiros. A extensão ao núcleo e a identificação com um dos meridianos globais permanecem questões em aberto.


## Corrigendum — Etapa 278

A revisão posterior encontrou um erro na associação das arestas antigas para flags do tipo aresta–face: a imagem pelo último vértice pode não coincidir com a célula de aresta inferior do flag. A rotina foi corrigida em `scripts/borromean_strand_cusp_subdivision_map.py`. Até a execução da versão corrigida, as verificações computacionais anunciadas nesta etapa devem ser consideradas pendentes; a construção abstrata por pullback simplicial permanece válida. Ver [Etapa 278](etapa-278-existencia-abstrata-e-sistema-integral-extensao-2026-12-15.md).