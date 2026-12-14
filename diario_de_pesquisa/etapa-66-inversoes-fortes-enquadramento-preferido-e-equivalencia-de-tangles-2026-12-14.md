# Etapa 66 — inversões fortes, enquadramento preferido e equivalência de tangles — 14/12/2026

**Estado:** a fonte KWZ22 esclarece a estrutura topológica da ambiguidade. O resultado é uma distinção rigorosa entre tangle quociente não enquadrado e tangle enquadrado; ainda não recuperamos a marcação pontual necessária à soma de \(T_b\).

## 1. Fonte complementar dos próprios autores

Examinamos o artigo de Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, Open Book Series 5 (2022), pp. 223–244, DOI 10.2140/obs.2022.5.223.

O texto estabelece:
- uma inversão forte de um nó produz um tangle quociente com quatro extremidades, por quociente do exterior do nó pela involução;
- há uma correspondência entre classes de equivalência de nós fortemente invertidos e certos tangles quocientes;
- para essa classificação, a equivalência de tangles permite homeomorfismos da bola que fixam a fronteira apenas como conjunto, não ponto a ponto;
- os autores distinguem explicitamente essa equivalência da noção de *framed tangle*, em que a fronteira é fixada ponto a ponto.

Essa distinção é decisiva para nosso problema: a soma e a ação de mapping class em \(S^2_{4,*}\) dependem de uma marcação da fronteira. Uma equivalência que só preserva a fronteira como conjunto não determina, sozinha, a identificação pontual que precisamos.

## 2. Enquadramento preferido do tangle quociente

O artigo KWZ22 fixa um representante preferido \(T=(B^3,\tau)\) associado a \((K,h)\) impondo:
- o fechamento racional \(\tau(\infty)\) é o unknot;
- o fechamento \(\tau(0)\) corresponde à cirurgia pela longitude de Seifert.

Os autores dizem que essas condições são usadas na prática para determinar o enquadramento correto. Portanto, a identificação do tangle não se reduz a reconhecer o nó figure-eight: é necessário saber também qual slope foi declarado \(\infty\), qual foi declarado \(0\) e como os quatro pontos de fronteira foram marcados.

## 3. O caso figure-eight

O artigo *Thin links and Conway spheres*, §7.6, afirma que o exterior do figure-eight é a cobertura dupla ramificada de um tangle \(T_{4_1}\), e que existem duas inversões fortes; trocar uma pela outra produz o tangle espelhado.

O artigo KWZ22 lista separadamente \(4_1^1\) e \(4_1^2\) na tabela de invariantes absolutamente bigraduados. Isso confirma que a literatura distingue as duas inversões, não apenas duas figuras de um mesmo desenho. O artigo apresenta ainda a convenção de numeração das inversões como a de Sakuma.

**Limite:** não encontramos, nas fontes examinadas, uma identificação explícita que associe a palavra Morse KWZ21a de \(T_{4_1}\) ao rótulo \(4_1^1\) ou \(4_1^2\) da tabela KWZ22. Não faremos essa associação por aparência ou por suposição.

## 4. Consequência para \(T_b\)

A descrição de \(T_b\) como soma de duas cópias de \(T_{4_1}\), com uma rotacionada por \(\pi/2\), deve ser lida como uma construção entre tangles com enquadramento. Para reproduzi-la de forma marcada precisamos fixar, para cada cópia:
1. a inversão forte escolhida;
2. o representante enquadrado preferido;
3. a orientação da fronteira e a identificação dos quatro punctures;
4. a escolha do puncture especial usada na parametrização \(S^2_{4,*}\);
5. o mapa de colagem que realiza a rotação e a soma.

A mera afirmação de que a segunda inversão dá o tangle espelhado não fornece os itens 3–5. Tampouco determina a ação em \(PSL(2,\mathbb Z)\).

## 5. Fatos que ficam estabelecidos

- **Fato:** o tangle quociente de uma inversão forte é uma construção de branched quotient do exterior do nó.
- **Fato:** a equivalência usada na classificação de tangles quocientes fixa a fronteira apenas como conjunto.
- **Fato:** a noção de tangle enquadrado fixa a fronteira ponto a ponto e é mais rígida.
- **Fato:** o enquadramento preferido é fixado por \(\tau(\infty)=\) unknot e \(\tau(0)=\) fechamento correspondente à longitude de Seifert.
- **Fato:** as duas inversões fortes do figure-eight são distinguidas como \(4_1^1\) e \(4_1^2\) na convenção de Sakuma; em *Thin links and Conway spheres*, a troca resulta no tangle espelhado.
- **Não demonstrado:** qual dos rótulos \(4_1^1,4_1^2\) corresponde à palavra Morse KWZ21a publicada para \(T_{4_1}\).
- **Não demonstrado:** a bijeção dos quatro punctures e a matriz da rotação na marcação usada para \(T_b\).

## 6. Próxima etapa

Comparar os dados absolutos de \(\widetilde{\mathrm{Kh}}(T_{4_1})\) da Tabela 1 de *Thin links and Conway spheres* com os invariantes dos casos \(4_1^1\) e \(4_1^2\) em KWZ22, respeitando as diferenças de convenção de \(\delta\), graduação homológica e orientação. Essa comparação poderá identificar a inversão correspondente à entrada KWZ21a. Mesmo que consiga, a marcação dos quatro punctures e o mapa da soma continuarão exigindo a reconstrução da apresentação enquadrada.

## 7. Fontes

- Kotelskiy, Watson e Zibrowius, *Khovanov homology and strong inversions*, Open Book Series 5 (2022), pp. 223–244, DOI 10.2140/obs.2022.5.223. https://msp.org/obs/2022/5-1/obs-v5-n1-p10-p.pdf
- Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Compositio Math. 160 (2024), §7.6–7.8, DOI 10.1112/S0010437X24007152. https://arxiv.org/abs/2105.06308
- Sakuma, *On strongly invertible knots*, 1986, referência usada pelos autores para a numeração das inversões.

Estudo em andamento; sem alegação de originalidade ou prioridade; bibliografia preliminar. Esta etapa pertence exclusivamente ao estudo de teoria dos nós.
