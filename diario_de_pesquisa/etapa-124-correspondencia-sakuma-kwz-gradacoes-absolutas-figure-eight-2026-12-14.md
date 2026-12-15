# Etapa 124 — Correspondência entre Sakuma e KWZ: as duas inversões de 4₁ e suas graduações absolutas — 14/12/2026

## 1. Pergunta

Determinar se os modelos de inversão forte de Sakuma reconstruídos na Etapa 123 podem ser identificados, sem inferência circular, com os índices 4₁¹ e 4₁² usados por Kotelskiy–Watson–Zibrowius (KWZ).

## 2. Evidência primária de Sakuma

M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), pp. 176–196, Kinokuniya, 1986.

Para o nó 4₁ = K(5,2), a fração contínua é [2,2]. Como 2² ≢ 1 (mod 5), a Proposição 3.6(1) fornece duas construções, na ordem:
1. primeira construção: I₁(2;1);
2. segunda construção: I₁(−2;−1).

A nota que antecede a tabela do apêndice associa o primeiro η-polynomial à primeira construção I₁ da Proposição 3.6 e o segundo η-polynomial à segunda construção. A linha de 4₁ registra:
\[
\eta_1(t)=[2,-1,-1,1],\qquad
\eta_2(t)=[-2,1,1,-1].
\]
Portanto, a ordem dos modelos é inequívoca dentro da convenção de Sakuma.

Fonte: https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf (Proposição 3.6 e tabela do apêndice, p. 191).

## 3. Evidência primária de KWZ21b

A. Kotelskiy, L. Watson, C. Zibrowius, “Khovanov homology and strong inversions”, *The Open Book Series* 5 (2022), 223–242, DOI 10.2140/obs.2022.5.223.

Na seção 4, p. 238, os autores afirmam explicitamente que os sobrescritos 1 e 2 indicam as inversões fortes e que usam a mesma convenção de numeração de [Sak86]. Esta frase conecta diretamente a ordem de Sakuma à notação 4₁¹, 4₁² de KWZ. Não é necessário inferir a correspondência a partir da forma dos diagramas ou dos gradings.

Assim:
\[
\boxed{I_1(2;1)\;\longleftrightarrow\;4_1^1}
\qquad
\boxed{I_1(-2;-1)\;\longleftrightarrow\;4_1^2}.
\]

Fonte: https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf, seção 4, p. 238.

## 4. Comparação dos invariantes absolutos

KWZ dá para a primeira inversão:
\[
\chi(4_1^1)
=h^{2.5}\delta^{5.5}V_x
\oplus h^{6.5}\delta^{4.5}V_x.
\]
Logo, os dois suportes são (h,δ) = (2.5,5.5) e (6.5,4.5).

A grade publicada para a segunda inversão 4₁² é distinta. Na Figura da seção 4, p. 238, a origem absoluta indicada no canto inferior esquerdo tem coordenadas h = −7 e δ = −6 (a legenda explica que o número superior é δ e o inferior é h). A figura codifica também as posições dos blocos na grade.

**Limite de transcrição:** nesta etapa não atribuímos coordenadas individuais aos blocos de 4₁² além da origem que é legível na figura. A imagem vetorial/grade deve ser conferida visualmente antes de transcrever todos os pontos. Não se deve confundir a origem indicada com a lista completa de suportes.

Os autores explicam que a graduação homológica é a coordenada horizontal e a δ é a vertical; o bloco cinza representa uma cópia de Vₓ. Eles também observam que, ao comparar com Watson (2017), o sinal de δ é oposto e o quantum grading é o dobro. Logo, uma comparação com fontes anteriores exige conversão explícita de convenções.

Fonte: KWZ21b, seção 4, pp. 238–239.

## 5. Resultado da identificação

A correspondência dos rótulos está **determinada por convenção publicada**:
- primeira construção de Sakuma I₁(2;1) = primeira inversão de KWZ 4₁¹;
- segunda construção de Sakuma I₁(−2;−1) = segunda inversão de KWZ 4₁².

A distinção é confirmada por dados independentes:
- η-polynomials de Sakuma são opostos e não nulos;
- KWZ mostra graduações absolutas distintas para as duas inversões.

Os invariantes não graduados coincidentes não contradizem essa distinção: KWZ explica que a tabela não graduada agrupa pares quando os invariantes coincidem, enquanto os dados absolutamente bigraduados os separam.

## 6. Ressalvas que permanecem

A identificação numérica dos modelos não resolve automaticamente:
1. a identificação de cada eixo geométrico da Figura 3.2 de Sakuma com um desenho específico de tangle; aquela figura é esquemática e usa outro exemplo;
2. a ordem pontual dos quatro extremos do tangle na convenção do atlas kht++;
3. a correspondência entre os extremos e os arcos de parametrização da esfera quatro-pontuada;
4. a escolha do extremo distinguido (*) usada na construção dos invariantes de curvas de KWZ.

O extremo distinguido é uma escolha adicional, introduzida por KWZ na definição dos invariantes apontados; não é consequência automática do índice da inversão forte.

## 7. Classificação

- **Fato publicado:** Sakuma lista as construções I₁(2;1) e I₁(−2;−1), nessa ordem, para 4₁.
- **Fato publicado:** os η-polynomials correspondentes são [2,−1,−1,1] e [−2,1,1,−1].
- **Fato publicado:** KWZ declara que os índices 1 e 2 seguem a convenção de numeração de Sakuma.
- **Conclusão estabelecida:** I₁(2;1) corresponde a 4₁¹; I₁(−2;−1) corresponde a 4₁².
- **Fato publicado:** as graduações absolutas de 4₁¹ e 4₁² são distintas; para 4₁¹, os suportes estão explicitados acima.
- **Não transcrito integralmente:** todos os pontos da grade de 4₁².
- **Ainda não determinado:** identificação pontual dos extremos com a palavra kht++ e o puncture especial.
- **Sem alegação de originalidade ou prioridade.** O estudo permanece em andamento; a bibliografia é preliminar.

## 8. Referências

- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (Kinosaki, 1984), 176–196, Kinokuniya, 1986; Proposição 3.6 e apêndice, tabela de 2-bridge knots.
- A. Kotelskiy, L. Watson, C. Zibrowius, “Khovanov homology and strong inversions”, *The Open Book Series* 5 (2022), 223–242, DOI 10.2140/obs.2022.5.223; seção 4, especialmente p. 238.
- L. Watson, “Khovanov homology and the symmetry group of a knot”, *Advances in Mathematics* 313 (2017), 915–946.
