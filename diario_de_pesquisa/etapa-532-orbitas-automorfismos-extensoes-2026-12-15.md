# Etapa 532 — órbitas de automorfismos e isomorfismo das extensões — 15/12/2026

## Objetivo

Determinar se as inclinações primitivas com os mesmos valores de \(\Delta=|p-6q|\) e \(|p|\) dão grupos fundamentais isomorfos, considerando a ação dos automorfismos do núcleo cíclico sobre as classes da etapa 531.

## Núcleo característico

Para \(2\leq\Delta\leq5\), a etapa 527 identificou \(Z(G)=\langle h\rangle\), cíclico de ordem \(2|p|\). O núcleo da extensão é
\[
N=\langle h^2\rangle,
\]
o único subgrupo de ordem \(|p|\) do centro cíclico. Logo \(N\) é característico em \(G\): todo isomorfismo entre dois grupos desse tipo preserva o centro e, consequentemente, seu único subgrupo de ordem \(|p|\).

Assim, um isomorfismo de grupos induz um isomorfismo dos quocientes binários \(B_\Delta\) e um automorfismo do núcleo \(C_{|p|}\).

## Ação dos automorfismos do núcleo

Ponha \(n=|p|\) e \(m_\Delta=|H^2(B_\Delta;C_n)|\). Pelas etapas 531:
\[
m_\Delta=
\begin{cases}
4&\Delta=2,\\
3&\Delta=3,\\
2&\Delta=4,\\
1&\Delta=5.
\end{cases}
\]
Nos três primeiros casos, a classe da cirurgia é geradora de \(C_{m_\Delta}\). Um automorfismo do núcleo \(C_n\) é multiplicação por \(u\in(\mathbb Z/n)^\times\); na identificação Ext, sua ação na classe é a redução de \(u\) módulo \(m_\Delta\).

Como \(m_\Delta\mid n\), a redução
\[
(\mathbb Z/n)^\times\longrightarrow(\mathbb Z/m_\Delta)^\times
\]
é sobrejetiva nos casos em questão: para \(m=2,3,4\), cada unidade módulo \(m\) admite levantamento coprimo a \(n\), pelo teorema chinês dos restos e escolha de resíduos não nulos para os fatores primos adicionais. Portanto, a ação de \(\operatorname{Aut}(C_n)\) é transitiva sobre os geradores de \(C_{m_\Delta}\).

Em particular:
- \(\Delta=2\): as duas classes geradoras \(1,3\in C_4\) são relacionadas por um automorfismo do núcleo.
- \(\Delta=3\): as duas classes não nulas de \(C_3\) são relacionadas.
- \(\Delta=4\): há um único elemento não nulo de \(C_2\).
- \(\Delta=5\): \(H^2=0\), logo só existe a classe trivial.

## Teorema de classificação dentro de cada par \((\Delta,|p|)\)

Fixados \(\Delta\in\{2,3,4,5\}\) e \(n=|p|\), as extensões de cirurgia consideradas representam uma única órbita sob automorfismos do núcleo (e automorfismos do quociente). Consequentemente, as extensões são equivalentes como extensões centrais após a identificação apropriada dos núcleos; em particular, seus grupos totais são isomorfos.

\[
\boxed{
\Delta\ \text{e}\ |p|\ \text{iguais}
\quad\Longrightarrow\quad
\pi_1(M_{p/q})\cong\pi_1(M_{p'/q'})
}
\]
para inclinações primitivas nos regimes \(2\leq\Delta\leq5\), desde que ambos os pares satisfaçam os mesmos valores de \(\Delta\) e \(|p|\).

O resultado é uma classificação dentro de cada par de parâmetros, não uma classificação global entre valores diferentes de \(\Delta\) ou \(|p|\). Não afirma que as variedades de 3-variedades sejam homeomorfas; isomorfismo de grupos fundamentais é mais fraco.

## Verificação aritmética

O script percorre inclinações primitivas em uma faixa simétrica, confirma \(m_\Delta\mid |p|\) e verifica que unidades módulo \(m_\Delta\) podem ser levantadas a unidades módulo \(|p|\). Isso certifica a parte aritmética da ação. A passagem de órbitas cohomológicas a equivalência de extensões usa a classificação padrão de extensões centrais por \(H^2\), e a característica do núcleo usa o resultado sobre o centro registrado na etapa 527.

## Referências preliminares

- K. S. Brown, *Cohomology of Groups*, Graduate Texts in Mathematics 87, Springer — classificação de extensões e ação de automorfismos em \(H^2\).
- B. Feng, A. Hanany, Y.-H. He e N. Prezas, “Discrete Torsion, Non-Abelian Orbifolds and the Schur Multiplier”, *JHEP* 2001(01), 033 — multiplicadores de Schur dos subgrupos finitos de \(SU(2)\).
- Etapas 527, 530 e 531 deste diário — centro, cisão e classes de cohomologia.

A classificação depende dos resultados prévios citados; não há alegação de classificação topológica completa.

## Homologação

Aguardar CI.
