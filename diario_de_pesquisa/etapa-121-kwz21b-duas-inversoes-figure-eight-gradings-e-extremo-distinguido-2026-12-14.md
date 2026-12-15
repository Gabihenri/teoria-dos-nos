# Etapa 121 — KWZ21b: as duas inversões do figure-eight, gradings e extremo distinguido — 14/12/2026

## 1. Fonte consultada

A. Kotelskiy, L. Watson, C. Zibrowius, *Khovanov homology and strong inversions*, The Open Book Series 5 (2022), 223–242, DOI 10.2140/obs.2022.5.223; preprint arXiv:2104.13592v1.

PDF da publicação: https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf

## 2. O que a seção 1 estabelece geometricamente

Nas pp. 224–225, §1, os autores definem uma strong inversion como involução de ordem dois de \((S^3,K)\), cujo conjunto fixo no exterior encontra a fronteira em quatro pontos. O quociente do exterior é uma bola \(B^3\), e a imagem do conjunto fixo são dois arcos propriamente embutidos: o tangle quociente de quatro extremidades.

O artigo distingue equivalência de tangles que fixa a fronteira apenas como conjunto da equivalência de tangles framed, que fixa a fronteira ponto a ponto. A escolha de framing preferido é normalizada exigindo que o fechamento \(\tau(\infty)\) seja o unknot e que \(\tau(0)\) corresponda à cirurgia pela longitude de Seifert.

Isso confirma que uma inversão forte determina um tangle quociente, mas não fornece por si só a identificação pontual de sua fronteira com uma esfera quatro-pontuada marcada.

## 3. Evidência específica para \(4_1\)

A Tabela 1, p. 230 (página interna 7 do PDF), apresenta a entrada \(4_1^\star\), com:
\[
k=0,\qquad n=2.
\]
Isto significa que o invariante não graduado tabulado tem uma componente racional \(r_1(0)\) e duas componentes especiais \(s_2(\infty)\).

A nota da tabela esclarece que o asterisco faz parte da notação de inversão forte. A discussão após o Teorema 3.1 explica que os asteriscos indicam pares de inversões fortes cujos invariantes não graduados coincidem. Portanto, a linha única \(4_1^\star\) não significa que exista apenas uma inversão.

Na Seção 4, p. 233 (página interna 10), os autores listam separadamente os dados absolutos:
\[
\mathfrak{x}(4_1^1)
 =h^{2.5}s^{5.5}V_{\mathcal X}
  \oplus h^{6.5}s^{4.5}V_{\mathcal X},
\]
e os diagramas de bigraduação para \(4_1^1\) e \(4_1^2\) têm coordenadas absolutas distintas. A própria legenda diz que os expoentes \(1,2\) indicam as duas inversões fortes, seguindo a convenção de numeração de Sakuma [Sak86].

**Conclusão:** KWZ21b distingue as duas inversões de \(4_1\) nos dados graduados, embora a tabela não graduada as reúna numa entrada estrelada. O slope racional \(0\) e as duas componentes especiais em \(\infty\), isoladamente, não selecionam uma das duas.

## 4. O extremo distinguido é um dado separado

Na p. 228, §2, os autores dizem explicitamente que, depois de escolher um extremo distinguido \(*\) do tangle, a construção produz os invariantes \(\widetilde{Kh}(T)\) e \(\widetilde{BN}(T)\) em \(S^2_{4,*}\).

Na mesma seção:
- a Figura 6 representa o puncture especial por estrelas;
- os demais punctures são pontos ordinários;
- a parametrização é dada por dois arcos tracejados na Figura 8;
- a p. 230, §2, os autores explicam que os arcos tracejados fixam a parametrização da esfera e que interseções e caminhos relativos a esses arcos determinam os geradores e diferenciais dos type D structures.

Portanto, a estrela em \(4_1^\star\) na Tabela 1 e o símbolo \(*\) do extremo distinguido são notações com funções distintas. A estrela da tabela marca a coincidência dos invariantes não graduados de duas inversões fortes; não identifica o extremo distinguido.

O artigo consultado não fornece, na entrada \(4_1\), uma correspondência explícita entre:
1. a inversão \(4_1^1\) ou \(4_1^2\);
2. os quatro pontos do eixo na fronteira do exterior;
3. a ordem dos quatro extremos na palavra de atlas;
4. o extremo escolhido como \(*\).

## 5. Confronto com KWZ24 e com o atlas

KWZ24 §7.6 afirma que as duas inversões fortes do figure-eight produzem tangles mirror um do outro. KWZ21b confirma que as duas inversões são tratadas como \(4_1^1\) e \(4_1^2\) nos dados graduados, e que seus invariantes não graduados coincidem na tabela.

O atlas kht++ consultado contém uma única palavra para \(T_{4_1}\), com orientação superior \((1,0)\). Até aqui, não foi encontrada uma legenda que identifique essa palavra como \(4_1^1\) ou \(4_1^2\). O vetor \((1,0)\) registra orientação dos extremos superiores, não o índice da inversão forte nem o extremo distinguido.

Não é válido escolher uma das inversões pelo fato de ambas terem \(k=0\), nem pelo vetor de orientação do atlas.

## 6. Próximo passo verificável

1. Consultar Sakuma [Sak86], a fonte da numeração \(4_1^1,4_1^2\), e localizar os diagramas/eixos das duas inversões.
2. Confrontar cada diagrama com a convenção de framing preferido de KWZ21b e com o diagrama/word de \(T_{4_1}\) no atlas.
3. Recuperar, se houver documentação explícita, o extremo distinguido usado na computação de KWZ21b.
4. Não inferir que a inversão escolhida pelo atlas também fixa a escolha de \(*\).
5. Só então reconstruir a identificação da fronteira na soma de KWZ24 §7.8.

## 7. Classificação dos resultados

- **Fato publicado:** uma inversão forte determina um tangle quociente de quatro extremidades.
- **Fato publicado:** KWZ21b distingue \(4_1^1\) e \(4_1^2\) nos dados graduados absolutos.
- **Fato publicado:** a entrada não graduada \(4_1^\star\) tem \(k=0\), \(n=2\), e a notação estrelada marca coincidência de invariantes não graduados para duas inversões.
- **Fato publicado:** a construção dos invariantes de curvas pressupõe a escolha de um extremo distinguido \(*\).
- **Não determinado:** qual inversão corresponde à palavra do atlas e qual extremo foi escolhido como \(*\).
- **Não demonstrado:** qualquer matriz de mapping class para a rotação de \(\pi/2\) de KWZ24 §7.8.
- **Sem alegação de novidade.**

## 8. Referências

- A. Kotelskiy, L. Watson, C. Zibrowius, *Khovanov homology and strong inversions*, The Open Book Series 5 (2022), 223–242, especialmente §1, §2, Table 1 e §4. DOI: 10.2140/obs.2022.5.223. arXiv:2104.13592v1.
- A. Kotelskiy, L. Watson, C. Zibrowius, *Thin links and Conway spheres*, §7.6 e §7.8.
- M. Sakuma, *On strongly invertible knots*, in *Algebraic and Topological Theories* (Kinosaki, 1984), 176–196, Kinokuniya, 1986. Referência [Sak86] citada por KWZ21b.
