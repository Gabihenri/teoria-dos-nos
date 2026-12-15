# Etapa 107 — Extremo distinguido, marcação da fronteira e strong inversions de T_{4_1} — 14/12/2026

## 1. Fontes primárias examinadas

- Kotelskiy, Watson e Zibrowius, “Immersed Curves in Khovanov Homology”, arXiv:1910.14584v2, §1.4, Teorema 1.13, §4.2, Teorema 4.21 e Observação 4.24.
- Kotelskiy, Watson e Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), §5.1, §5.3 e §7.6–7.8.

## 2. A identificação da fronteira não é canônica sem marcação

KWZ19, Definition 1.11, distingue:
- tangle apontado não parametrizado: tangle topológico mais escolha de um extremo distinguido;
- tangle apontado parametrizado: acrescenta um círculo orientado na fronteira contendo os quatro extremos.

Em §1.4, os autores observam que a esfera abstrata \(S^2_{4,*}\) e a fronteira do tangle têm, cada uma, um puncture especial. Pode-se identificá-las, mas a naturalidade é uma questão matemática. O Teorema 1.13 demonstra a naturalidade sobre \(\mathbb F_2\) para a ação do grupo de mapeamentos que fixa o extremo especial.

KWZ24, §5.1, torna explícito que a identificação padrão usa a parametrização desenhada na Figura 13(a) e que cada isomorfismo corresponde a uma escolha do extremo distinguido. Para o pretzel \(P_{2,-3}\), a Figura 13(a) fornece o exemplo ilustrado; isso não identifica automaticamente a marcação de \(T_{4_1}\).

## 3. Teorema 4.21 e Observação 4.24: efeito de trocar o extremo

Seja \(B=\{1,2,3,4\}\) o conjunto dos quatro extremos. Para cada escolha \(i\) de extremo distinguido, KWZ19, Teorema 4.21, define um isomorfismo
\[
\omega_i:B\longrightarrow \operatorname{End}_{/l}(\bigoplus).
\]
Ele envia os morfismos \(S\) aos cobordismos saddle e \(D\) aos cobordismos identidade com um ponto no componente não especial.

A Observação 4.24 estabelece:
- os quatro funtores \(\omega_i\) coincidem nas potências de \(S\);
- as imagens de \(D\) podem diferir por um sinal;
- o sinal negativo ocorre precisamente quando os extremos distinguidos estão em componentes diferentes do cobordismo relevante;
- as potências pares de \(D\) coincidem.

Consequência: a troca do extremo distinguido não deve ser modelada como uma transformação arbitrária da superfície ou como uma rotação modular. É uma mudança controlada na identificação algébrica, com sinal potencial em \(D\).

Sobre \(\mathbb F_2\), os sinais são indistinguíveis. Sobre campos de característica diferente de 2, é necessário registrar a escolha do extremo e acompanhar os sinais. Isso é coerente com a ressalva de KWZ24 §5.1.

## 4. Strong inversions do figure-eight

KWZ24, §7.6, afirma:
- o exterior do nó figure-eight \(4_1\) é o recobrimento duplo ramificado de um tangle \(T_{4_1}\);
- existem duas strong inversions nesse nó;
- escolher a outra strong inversion produz o tangle mirror;
- o filling de slope \(\infty\) resulta no unknot;
- \(\Theta(T_{4_1})=\{\infty\}\).

O texto não especifica em §7.6–7.8 uma correspondência explícita entre as duas inversões e os extremos da marcação de KWZ19. Tampouco fornece a isotopia marcada da fronteira que converte a rotação espacial de §7.8 em uma classe \(\rho\in\operatorname{Mod}(S^2_{4,*})\).

Portanto, há dois dados distintos:
1. escolha da strong inversion, que escolhe o tangle quociente (e, na outra escolha, seu mirror);
2. escolha do extremo distinguido, que fixa o isomorfismo algébrico \(\omega_i\).

Não os identificamos entre si sem uma construção adicional.

## 5. Consequência para a soma que define T_b

KWZ24 §7.8 afirma que \(T_b\) é a soma de dois exemplares de \(T_{4_1}\), após rotacionar um por \(\pi/2\). Para reconstruir a operação, precisamos fixar simultaneamente:
- qual das duas strong inversions define cada exemplar;
- qual extremo é distinguido em cada fator;
- qual orientação e parametrização do círculo de fronteira são usadas;
- a identificação dos quatro extremos na operação de soma;
- o homeomorfismo de fronteira induzido pela rotação.

A afirmação publicada de §7.8 não enumera esses dados. Logo, não se pode deduzir apenas dela a matriz modular da rotação. A matriz candidata
\[
A=\begin{pmatrix}0&1\\-1&4\end{pmatrix}
\]
permanece uma hipótese condicional que reproduz certas correspondências de slopes, não uma identificação topológica provada.

## 6. Auditoria de uma possível confusão

A troca de strong inversion produz o tangle mirror. A operação mirror de KWZ19, Definition 4.25, reverte os cruzamentos e induz uma operação algébrica própria no complexo. Já a rotação espacial de \(\pi/2\) em KWZ24 §7.8 é uma operação geométrica na fronteira usada na soma.

Não há justificativa para igualar essas operações. Também não se deve aplicar automaticamente a regra de slopes do mirror \(s\mapsto -s\) à rotação de §7.8.

## 7. Resultados e pendências

- **Confirmado:** a marcação de tangle inclui escolha do extremo distinguido; a versão parametrizada também inclui círculo orientado.
- **Confirmado:** trocar o extremo pode alterar sinais de \(D\), mas não as potências de \(S\); potências pares de \(D\) coincidem.
- **Confirmado:** em característica 2, a diferença de sinal desaparece.
- **Confirmado:** as duas strong inversions do figure-eight dão tangles relacionados por mirror.
- **Não determinado:** qual strong inversion e qual extremo distinguido estão usados em cada fator da soma de §7.8.
- **Não determinado:** o mapa de fronteira da rotação espacial e sua classe em \(\operatorname{Mod}(S^2_{4,*})\).
- **Condicional:** matriz \(A\) e correspondências de slopes anteriores.
- **Sem alegação de novidade.**

## 8. Referências

- Kotelskiy, Watson e Zibrowius, “Immersed Curves in Khovanov Homology”, arXiv:1910.14584v2, Definition 1.11, §1.4, Theorem 1.13, Theorem 4.21, Observation 4.24 e Definition 4.25. https://arxiv.org/abs/1910.14584
- Kotelskiy, Watson e Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), §§5.1, 5.3 e 7.6–7.8. DOI 10.1112/S0010437X24007152.
- Diário de pesquisa, Etapas 102–106.
