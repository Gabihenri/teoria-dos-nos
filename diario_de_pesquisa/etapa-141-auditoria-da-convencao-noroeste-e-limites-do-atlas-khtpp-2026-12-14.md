# Etapa 141 — Auditoria da convenção noroeste e limites do atlas kht++ — 14/12/2026

## 1. Pergunta

A Etapa 140 reduziu a escolha do puncture especial \(*\) a uma escolha entre os quatro extremos do tangle. Nesta etapa procuramos uma convenção publicada que selecione um deles e verificamos se ela pode ser transportada até os quatro pontos fixos identificados na Etapa 139.

## 2. Resultado novo: convenção explícita do extremo superior esquerdo

Encontramos uma declaração inequívoca em Lukas Lewark e Claudius Zibrowius, *Rasmussen invariants of Whitehead doubles and other satellites*, publicado em 17/09/2024, §5.2:

> “We always choose the top left tangle end ... as the point *.”

Os autores especificam o ponto como
\[
(-e^{-i\pi/4},0)
\]
na circunferência unitária do modelo de quatro extremos. Como
\[
-e^{-i\pi/4}=-\frac{1}{\sqrt2}+i\frac{1}{\sqrt2},
\]
esse é o extremo superior esquerdo (noroeste) no desenho plano da esfera.

O mesmo trecho distingue duas esferas que aparecem na construção:
1. \(S^2_{4,*}\), a esfera de quatro punctures em que vivem as curvas;
2. a esfera física \(\partial B^3\), com os quatro extremos do tangle.

O artigo explica como identifica essas esferas: os quatro pontos \(\pm e^{\pm i\pi/4}\) são colocados no círculo unitário, e o disco unitário é enviado à parte frontal da fronteira da bola. Assim, a convenção noroeste é uma marcação geométrica precisa, não apenas uma posição informal em um desenho.

## 3. Relação com a construção KWZ

A convenção é diretamente pertinente porque o artigo de Lewark–Zibrowius utiliza a tecnologia de multicurvas de Khovanov/Bar-Natan desenvolvida por Kotelskiy–Watson–Zibrowius e explicita a escolha do extremo especial na construção homológica.

Há ainda duas confirmações no material KWZ:

- *Khovanov homology and strong inversions* (2021), §2, afirma que, após escolher um extremo distinguido \(*\) do tangle de quatro pontas, são construídos \(\widetilde{\mathrm{Kh}}(T)\) e \(\widetilde{\mathrm{BN}}(T)\). A equivalência natural dos tangles associados a strong inversions fixa a fronteira apenas como conjunto, não ponto a ponto. Portanto, a escolha de \(*\) é dado adicional ao tangle não marcado.
- *Thin links and Conway spheres* (2021), §5.1, define explicitamente o pointed Conway tangle como um tangle com um extremo distinguido, e explica que a parametrização de \(S^2_{4,*}\) trata esse puncture de modo diferente dos outros três.

Essas fontes confirmam a natureza da marcação. A declaração de 2024 fixa a convenção geométrica noroeste usada pelos autores no modelo de quatro extremos.

## 4. Auditoria do atlas kht++

Foi consultado o repositório público cbz20/khtpp, incluindo a imagem vetorial docs/images/4_1-1.svg, gerada pelo programa kht em 28/02/2021.

O SVG registra:
- o diagrama de Morse do exemplo do figure-eight;
- a palavra de movimentos/crossings codificada na geometria do diagrama;
- duas setas de orientação nos fios.

O arquivo não contém:
- símbolo \(*\);
- índice de um extremo distinguido;
- coordenadas da esfera física \(\partial B^3\);
- identificação entre os extremos do diagrama de Morse e os quatro pontos de ramificação da fronteira do quociente.

Logo, o atlas confirma a orientação dos fios, mas não codifica diretamente a escolha do puncture especial. Não é válido deduzir o noroeste da posição das setas.

A notação com sobrescritos \(1,2\) em *Khovanov homology and strong inversions* também deve ser separada dessa questão: ali os sobrescritos enumeram as duas strong inversions, segundo a convenção de Sakuma; não indicam o puncture especial \(*\).

## 5. O que podemos concluir — e o que ainda não

A partir das fontes, podemos registrar:

- **Determinado no modelo geométrico padrão de Lewark–Zibrowius:** o extremo especial é o noroeste, \((-e^{-i\pi/4},0)\).
- **Determinado em KWZ:** a construção de \(\widetilde{\mathrm{Kh}}\) requer a escolha de um extremo distinguido; o tangle de strong inversion não marcado não contém essa escolha.
- **Determinado no atlas kht++:** o SVG do figure-eight contém orientações dos fios, mas não uma marca explícita de puncture especial.
- **Ainda não determinado:** qual dos quatro pontos \(\pi(Q_0),\pi(Q_2),\pi(m_4),\pi(m_{11})\) da Etapa 139 corresponde ao noroeste do modelo de Lewark–Zibrowius.
- **Ainda não determinado:** se a convenção noroeste foi usada literalmente no arquivo específico do atlas T_4_1 ou se o exemplo foi transportado por uma equivalência de fronteira que altera a posição do extremo.

A última lacuna não é uma lacuna sobre a existência da convenção noroeste: essa convenção está publicada. É uma lacuna de transporte da marcação entre duas parametrizações diferentes da fronteira.

## 6. Consequência para a identificação procurada

Podemos substituir a formulação vaga “KWZ talvez tenha escolhido um dos quatro extremos” por uma afirmação mais precisa:

> Na convenção geométrica explícita usada por Lewark–Zibrowius para a construção homológica baseada nas multicurvas KWZ, o extremo especial é o extremo noroeste. Para associá-lo a um dos quatro pontos fixos do nosso modelo SnapPy/Kang–Rubinstein, ainda precisamos construir e verificar um homeomorfismo marcado entre as duas parametrizações de fronteira.

Essa formulação não confunde:
- o índice da strong inversion;
- a orientação dos fios;
- o extremo especial;
- a posição do extremo na esfera parametrizada.

## 7. Próxima etapa

A Etapa 142 deve construir o transporte marcado entre:
1. o modelo de fronteira da bola usado por Lewark–Zibrowius, com os quatro extremos \(\pm e^{\pm i\pi/4}\);
2. o diagrama do tangle associado à strong inversion do figure-eight;
3. a rotulagem \(1,\ldots,8\) de Kang–Rubinstein e os quatro pontos fixos \(Q_0,Q_2,m_4,m_{11}\).

A construção deve usar o eixo da involução ou a triangulação do exterior com simetria, e não apenas a orientação dos fios ou a aparência do diagrama.

## 8. Referências

- L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *Journal für die reine und angewandte Mathematik* 816 (2024), 241–296, §5.2, especialmente a passagem que fixa o extremo superior esquerdo como \(*\). https://doi.org/10.1515/crelle-2024-0061
- A. Kotelskiy, L. Watson e C. Zibrowius, “Khovanov homology and strong inversions”, *Open Book Series* 5 (2022), 223–244, §1–2. https://arxiv.org/abs/2104.13592
- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin links and Conway spheres”, *Compositio Mathematica* 160 (2024), §5.1. https://doi.org/10.1112/S0010437X24007152
- Repositório kht++ de C. Zibrowius: https://github.com/cbz20/khtpp
- SVG do exemplo figure-eight: https://github.com/cbz20/khtpp/blob/main/docs/images/4_1-1.svg
- Diário de pesquisa, Etapas 138–140.
