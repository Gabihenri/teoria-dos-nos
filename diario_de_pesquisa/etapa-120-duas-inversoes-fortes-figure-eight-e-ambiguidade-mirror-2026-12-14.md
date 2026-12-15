# Etapa 120 — As duas inversões fortes do figure-eight e a ambiguidade por mirror — 14/12/2026

## 1. Fonte primária e afirmação exata

A seção 7.6 de Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, afirma explicitamente:
- o exterior do nó figure-eight \(4_1\) é o branched double cover de um tangle \(T_{4_1}\);
- existem duas inversões fortes no nó;
- trocar uma pela outra produz, neste caso, o tangle mirror.

A afirmação está nas linhas 2257–2260 da versão PDF consultada (página impressa 44; §7.6). A fonte não fornece ali uma tabela de correspondência entre as duas inversões, os quatro extremos do tangle e o puncture especial de KWZ19.

## 2. O que isso resolve

A ambiguidade entre as duas inversões fortes não produz, segundo os autores, uma terceira família independente de tangles: as duas escolhas estão relacionadas por mirror.

Isso explica por que uma implementação que registra uma inversão forte pode não coincidir literalmente com a convenção de orientação usada na apresentação publicada: a escolha alternativa pode aparecer como tangle mirror.

Mas essa equivalência por mirror não identifica o extremo distinguido. A operação mirror do tangle e a escolha de um ponto especial na fronteira são dados conceitualmente diferentes.

## 3. Efeito na coordenada de slope

KWZ24, Definition 1.11, define o mirror de um conjunto de slopes por
\[
X^{\mathrm m}=\{-s\mid s\in X\}.
\]
Assim, ao trocar a inversão forte, a coordenada de slope deve ser comparada com cuidado: \(s\mapsto -s\), na convenção do artigo.

Em particular:
- \(\infty\) permanece \(\infty\);
- um slope \(4\) passa a \(-4\);
- não se deve aplicar automaticamente a matriz de rotação de \(\pi/2\) à troca de inversão forte.

A componente especial de slope \(\infty\) de \(T_{4_1}\) é compatível com ambas as escolhas, pois o mirror fixa \(\infty\). Portanto, esse dado do invariante não seleciona qual inversão foi usada.

## 4. O que a publicação não especifica

A seção 7.6 não determina:
1. qual das duas inversões corresponde à palavra de Morse do atlas;
2. a posição geométrica dos quatro pontos fixos na esfera quociente, em relação à ordem dos fios do atlas;
3. qual desses quatro pontos é o extremo distinguido (*);
4. como o ponto distinguido é transportado na soma de §7.8.

A Figura 24, com um asterisco no extremo superior esquerdo, pertence à família \(T_n\) associada aos torus knots e não é um diagrama de \(T_{4_1}\). Não podemos transferir esse asterisco para o figure-eight.

A Figura/diagrama de \(T_{4_1}\) na Table 1 e os dados de KWZ21a dão uma apresentação e orientações para gradings absolutos, mas a informação consultada não basta para deduzir, sem abrir os dados originais e reconstruir a involução, qual extremo foi apontado.

## 5. Consequência para a decomposição de \(T_b\)

A frase de §7.8 diz que \(T_b\) é soma de dois exemplares de \(T_{4_1}\), um rotacionado por \(\pi/2\). Agora sabemos que a escolha de inversão forte de um fator tem uma ambiguidade documentada por mirror. Para reconstruir a soma, devemos separar três operações:

- escolha da inversão forte do figure-eight, que pode substituir \(T_{4_1}\) por seu mirror;
- rotação espacial de \(\pi/2\) do fator na construção de §7.8;
- identificação dos quatro pontos da fronteira e transporte do puncture especial.

Não há base para fundir essas três operações numa única matriz ou numa única permutação dos extremos.

## 6. Próximo teste documental

A próxima fonte a abrir é KWZ21b, *Khovanov homology and strong inversions*, arXiv:2104.13592v1, citado como [KWZ21b] em KWZ24. Devemos localizar a entrada \(4_1\), as duas inversões listadas e os diagramas dos respectivos quotient tangles. Em paralelo, confrontar a palavra de atlas com a apresentação de \(T_{4_1}\) no banco KWZ21a.

O teste deve registrar explicitamente: eixo, ação sobre o knot, quatro pontos de interseção com a fronteira do exterior, ordem cíclica na esfera quociente, identificação com os rótulos do atlas e eventual escolha do extremo apontado. Se a fonte não der o último dado, ele deve permanecer em aberto.

## 7. Classificação

- **Fato publicado:** as duas inversões fortes do figure-eight produzem tangles mirror um do outro (KWZ24, §7.6).
- **Consequência algébrica:** mirror envia slopes \(s\) a \(-s\), fixando \(\infty\) (KWZ24, Definition 1.11).
- **Limite:** a componente especial em \(\infty\) não distingue as duas inversões.
- **Não determinado:** identificação dos quatro extremos e puncture especial para a palavra de atlas e para a soma de §7.8.
- **Sem alegação de novidade.**

## 8. Referências

- A. Kotelskiy, L. Watson, C. Zibrowius, *Thin links and Conway spheres*, §7.6, Definition 1.11, Table 1 e §7.8, arXiv:2105.06308; versão publicada em *Compositio Mathematica* 160 (2024), 1467–1524.
- A. Kotelskiy, L. Watson, C. Zibrowius, *Khovanov homology and strong inversions*, arXiv:2104.13592v1 (KWZ21b).
- KWZ21a, banco de dados de invariantes de tangles usado em KWZ24, Table 1.
