# Etapa 358 — Cohomologia não abeliana e componentes do locus fixo — 15/12/2026

## Enunciado

Seja \(K\) um grupo que age livremente, propriamente e discretamente em \(\mathbb H^3\), e ponha \(M=\mathbb H^3/K\). Suponha que uma isometria orientadora \(\widetilde\sigma\) de ordem exatamente 3 normalize \(K\), induzindo \(\sigma\in\operatorname{Aut}(K)\). Escreva \(\bar\sigma\) para a isometria induzida em \(M\).

Então há uma bijeção entre:

1. as classes de \(H^1(C_3,K)\), para a convenção \(N_\sigma(g)=g\sigma(g)\sigma^2(g)=1\);
2. as classes de conjugação por \(K\) dos elementos de ordem 3 no coset \(K\widetilde\sigma\);
3. as componentes conexas de \(\operatorname{Fix}(\bar\sigma)\subset M\).

A terceira identificação usa que os elementos de ordem 3 considerados são isometrias elípticas orientadoras de \(\mathbb H^3\), cujos conjuntos fixos são geodésicas.

## Prova da primeira bijeção

Considere \(x_g=g\widetilde\sigma\). Como \(\widetilde\sigma k\widetilde\sigma^{-1}=\sigma(k)\), temos
\[
x_g^3=g\sigma(g)\sigma^2(g).
\]
Logo \(g\) é cociclo exatamente quando \(x_g\) tem ordem 3.

Para \(h\in K\),
\[
h^{-1}x_gh
=h^{-1}g\widetilde\sigma h
=h^{-1}g\sigma(h)\widetilde\sigma.
\]
Assim, conjugação por \(K\) corresponde precisamente à relação de cobordo torcido
\[
g\sim h^{-1}g\sigma(h).
\]
Isso prova a bijeção entre \(H^1(C_3,K)\) e as classes de conjugação por \(K\) no coset indicado.

## Relação com o locus fixo

Se \(x_g\) fixa \(y\in\mathbb H^3\), então
\[
\pi(x_gy)=\pi(g\widetilde\sigma y)
=\pi(\widetilde\sigma y)=\pi(y),
\]
portanto \(\pi(y)\) pertence ao locus fixo de \(\bar\sigma\).

Reciprocamente, se \(p\in\operatorname{Fix}(\bar\sigma)\) e \(y\) é um levantamento de \(p\), existe \(k\in K\) tal que \(\widetilde\sigma(y)=k(y)\). Logo \(k^{-1}\widetilde\sigma\) fixa \(y\). Seu cubo pertence a \(K\) e também fixa \(y\); como \(K\) age livremente, esse cubo é a identidade. Portanto \(k^{-1}\widetilde\sigma\) é um elemento de ordem 3 no coset \(K\widetilde\sigma\).

Os levantamentos de uma mesma componente conexa do locus fixo são permutados transitivamente por \(K\). Consequentemente, uma componente determina uma única classe de conjugação por \(K\); e eixos na mesma órbita de \(K\) projetam na mesma componente. Isso fornece a terceira bijeção.

## Aplicação ao problema em andamento

A identificação é condicional à realização geométrica específica: é necessário que o grupo \(K\) seja o grupo de deck de uma variedade hiperbólica, que a ação seja livre e que a automorfia \(\sigma\) seja induzida por uma isometria \(\widetilde\sigma\) de ordem exatamente 3 normalizando \(K\).

As etapas geométricas anteriores constroem a simetria de ordem 3 e o locus geodésico singular no quociente orbifold. Esta etapa explicita o elo lógico: contar as classes de \(H^1(C_3,K)\) equivale a contar as componentes do locus fixo no recobrimento \(M\), sob as hipóteses acima.

**Não foi calculada aqui a quantidade dessas componentes.** A bijeção não resolve a contagem nem substitui a verificação das hipóteses geométricas para o \(K\) específico.

## Relação com as etapas computacionais recentes

- Etapa 354: certificado de busca negativa de Van Kampen dentro dos limites especificados; CI concluída com sucesso.
- Etapa 356: enumeração de 93.961 palavras reduzidas, 1.545 preimagens de \(\tau^{-1}\), 14 normas com vetor de expoentes nulo e nenhuma norma livremente trivial; CI concluída com sucesso.
- Etapa 357: 14 normas testadas com conjugadores até comprimento 1 e até três fatores; nenhum certificado encontrado dentro desses limites; CI concluída com sucesso.

Esses resultados limitados não determinam \(H^1(C_3,K)\). A Etapa 358 fornece uma rota geométrica para a classificação, desde que as hipóteses da realização sejam fechadas.

**Classificação:** lema estrutural provado sob hipóteses geométricas explícitas; aplicação quantitativa ao grupo \(K\) permanece em aberto.

## Refinamento posterior — Etapa 359

A Etapa 359 provou a bijeção (H^1(C_3,K)\cong H^1(C_3,G)), não apenas a existência de representantes em K. Portanto, sob as hipóteses geométricas desta etapa, a contagem de componentes do locus fixo no recobrimento \(\mathbb H^3/K\) coincide exatamente com a contagem no complemento original \(\mathbb H^3/G\). O argumento e o certificado estão em `diario_de_pesquisa/etapa-359-bijecao-cohomologia-K-G-V4-2026-12-15.md` e `certificados/borromean_stage359_cohomology_bijection_V4.json`.
