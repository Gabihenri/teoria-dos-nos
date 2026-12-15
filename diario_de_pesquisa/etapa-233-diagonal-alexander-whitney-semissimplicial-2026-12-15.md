# Etapa 233 — Diagonal de Alexander–Whitney no modelo semissimplicial — 15/12/2026

## 1. Objetivo

A Etapa 232 produziu um conjunto semissimplicial ordenado por flags, com mapas de face que satisfazem as identidades semissimpliciais. Nesta etapa definimos a diagonal de Alexander–Whitney diretamente nesse modelo e verificamos que ela é um mapa de cadeias.

Não identificamos ainda as classes meridianas; portanto, esta etapa constrói e audita a estrutura multiplicativa geral, mas não reivindica ter calculado os produtos cup específicos dos Borromeanos.

## 2. Diagonal

Seja uma \(n\)-simplex \(\sigma=[c_0<\cdots<c_n]\), isto é, uma flag estrita de células locais. Para cada \(p=0,\ldots,n\), sejam
\[
d_{p+1}\cdots d_n(\sigma)=[c_0<\cdots<c_p],
\qquad
d_0\cdots d_{p-1}(\sigma)=[c_p<\cdots<c_n],
\]
com a notação entendida como as subflags frontal e traseira. Definimos
\[
\Delta_{AW}(\sigma)=
\sum_{p=0}^{n}
[c_0<\cdots<c_p]\otimes[c_p<\cdots<c_n].
\]
Cada subflag é tomada em sua órbita semissimplicial global. Simplexos distintos continuam distintos, mesmo que os seus conjuntos de vértices globais coincidam.

Essa é a fórmula usual de Alexander–Whitney para conjuntos semissimpliciais ordenados. A identidade dos mapas de face garante a identidade de mapa de cadeias
\[
\partial_{\otimes}\Delta_{AW}=\Delta_{AW}\partial,
\]
onde
\[
\partial_{\otimes}(x\otimes y)=
\partial x\otimes y+(-1)^{\deg x}x\otimes\partial y.
\]

## 3. Verificação computacional

O script reconstrói o modelo da Etapa 232 e, para cada simplex de dimensões 0 a 3, compara os dois lados da identidade de cadeia, com coeficientes inteiros. O script contém a verificação exaustiva sobre todas as simplexos do modelo, não por amostragem. Nesta sessão, porém, não foi possível executar o arquivo Python no ambiente do repositório; portanto, a identidade está demonstrada pela fórmula padrão e codificada para auditoria reproduzível, mas a execução computacional ainda não está certificada.

Também implementa o produto cup induzido:
\[
(\varphi\smile\psi)(\sigma)=
\varphi([c_0<\cdots<c_p])\,
\psi([c_p<\cdots<c_{p+q}]),
\]
para \(\deg\varphi=p\), \(\deg\psi=q\) e \(\dim\sigma=p+q\).

A identidade de Leibniz
\[
\delta(\varphi\smile\psi)=
\delta\varphi\smile\psi+
(-1)^p\varphi\smile\delta\psi
\]
está implementada como teste com cochains inteiras determinísticas em todos os pares de graus possíveis até dimensão 3; a execução desse teste ainda precisa ser realizada. Isso audita a implementação da fórmula; não significa que as cochains de teste sejam cociclos ou classes meridianas.

## 4. Limite essencial: identificação das classes meridianas

A diagonal está definida, mas falta construir, no complexo atual, cociclos integrais explícitos que representem as três classes duais aos meridianos das componentes do enlace.

A identificação não pode ser feita apenas atribuindo nomes a três vetores de uma base de \(H^1\): precisamos relacionar as classes a ciclos meridianos concretos nas três componentes de fronteira, ou construir explicitamente o mapa de restrição
\[
H^1(M;\mathbb Z)\longrightarrow
H^1(T_1^2\sqcup T_2^2\sqcup T_3^2;\mathbb Z)
\]
e fixar as bases periféricas (meridiano–longitude) com as convenções de orientação.

Sem esse passo, não calculamos os produtos cup meridianos nem os cochains primitivos para Massey.

## 5. Próxima etapa

**Etapa 234:** construir a aplicação de restrição à fronteira no nível de cochains, identificar as três classes meridianas usando ciclos periféricos explicitamente orientados e resolver as equações integrais de cociclo. Em seguida, avaliar os produtos cup com a diagonal desta etapa e verificar se são cofronteiras.

Somente depois disso tentaremos construir as cochains definidoras do produto de Massey triplo. O benchmark topológico clássico da Etapa 226, \(\pm(1,0,-1)\), será usado como comparação, não como substituto do cálculo.

## 6. Referências conceituais

- J. F. Adams, *Algebraic Topology: A Student's Guide*, seção sobre diagonal e produto cup.
- E. H. Spanier, *Algebraic Topology*, capítulo 5, construção do produto cup via aproximação de Alexander–Whitney.
- A fórmula de Alexander–Whitney é padrão para conjuntos semissimpliciais ordenados; a verificação específica no quociente de flags é realizada pelo script desta etapa.

Nenhuma alegação de novidade é feita.
