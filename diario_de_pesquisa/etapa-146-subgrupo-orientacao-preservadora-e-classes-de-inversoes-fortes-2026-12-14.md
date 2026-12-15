# Etapa 146 — Subgrupo que preserva orientação e classes de inversões fortes — 14/12/2026

## 1. Objetivo

A Etapa 145 deixou a correspondência com \(h_1,h_2\) apenas como conjunto e registrou uma possível tensão textual na tese de Snape. Nesta etapa, isolamos a informação algébrica que decide a equivalência orientada das duas involuções fortes e auditamos a frase específica sobre conjugação pela simetria periódica.

O resultado é mais forte que a conclusão anterior: as duas inversões são precisamente duas classes de conjugação distintas no subgrupo de simetrias que preserva a orientação ambiente. Não é necessário conhecer uma realização geométrica detalhada dos eixos para provar essa distinção.

## 2. Homomorfismo de orientação

Mantemos os geradores da triangulação das Etapas 139 e 144:
\[
F^4=H^2=1,\qquad HFH=F^{-1}.
\]
A auditoria simplicial estabeleceu:
\[
\varepsilon(F)=-1,\qquad \varepsilon(H)=+1,
\]
onde \(\varepsilon(g)\) é \(+1\) se \(g\) preserva a orientação tridimensional e \(-1\) se a reverte.

Como o sinal de orientação é multiplicativo, \(\varepsilon\) é um homomorfismo:
\[
\varepsilon:D_4\longrightarrow\{\pm1\}.
\]
Todo elemento do grupo tem forma \(F^k\) ou \(F^kH\). Portanto:
\[
\varepsilon(F^kH^j)=(-1)^k.
\]
O núcleo é:
\[
D_4^+=\ker\varepsilon
=\{1,F^2,H,F^2H\}.
\]
As relações mostram que \(F^2\) é central e que \(H\) comuta com \(F^2H\). Logo:
\[
D_4^+\cong\mathbb Z_2\times\mathbb Z_2.
\]

Este é exatamente o subgrupo que pode ser usado para conjugação entre pares fortemente invertíveis quando a equivalência exige preservar a orientação de \(S^3\).

## 3. Classes de conjugação no subgrupo orientado

As duas involuções fortes são \(H\) e \(F^2H\). Como \(D_4^+\) é abeliano, para qualquer \(g\in D_4^+\):
\[
gHg^{-1}=H,\qquad
g(F^2H)g^{-1}=F^2H.
\]
Assim, cada uma forma sua própria classe de conjugação em \(D_4^+\):
\[
[H]_{D_4^+}=\{H\},\qquad
[F^2H]_{D_4^+}=\{F^2H\}.
\]
As classes são distintas.

No grupo completo, por outro lado:
\[
FHF^{-1}=F^2H.
\]
Essa conjugação troca as duas involuções, mas \(F\notin D_4^+\), pois reverte a orientação ambiente. Portanto, a conjugação não é uma equivalência orientada de pares fortemente invertíveis.

Concluímos:
\[
\boxed{\text{duas classes orientadas distintas, conjugadas apenas ao permitir reversão ambiental.}}
\]

A conclusão é compatível com a definição formal de equivalência de Snape: um homeomorfismo conjugador deve preservar a orientação de \(S^3\). Também é compatível com a distinção entre os dois modelos de Sakuma:
\[
I_1(2;1),\qquad I_1(-2;-1).
\]

## 4. Auditoria da frase “periodic symmetry” em Snape

Há uma frase específica na tese que precisa ser separada das conclusões algébricas.

No Exemplo 1.1.40, Snape identifica:
- \(r\) como elemento de ordem quatro;
- \(r^2\) como a simetria periódica de período dois;
- \(s\) e \(sr^2\) como as duas inversões fortes.

A relação diedral implica:
\[
rsr^{-1}=sr^2
\]
(com a convenção equivalente \(r s r^{-1}=r^2s\), pois \(r^2\) é central). Já:
\[
r^2sr^{-2}=s,
\]
porque \(r^2\) é central.

Portanto, **a simetria periódica de período dois \(r^2\), tal como identificada no próprio Exemplo 1.1.40, não pode conjugar uma das duas inversões à outra**. O elemento que as troca pela conjugação apresentada é \(r\) ou \(r^{-1}\), e esses elementos revertem a orientação ambiente segundo a identificação \(F\leftrightarrow r\).

Isso entra em tensão com a frase da tese, na discussão da Figura 1.6, segundo a qual a conjugação de uma inversão pela “periodic symmetry” produz a outra. A álgebra do Exemplo 1.1.40 e o sinal de orientação obtido na triangulação não permitem interpretar essa frase literalmente como conjugação por \(r^2\).

Não corrigimos a tese por conjectura. Registramos a incompatibilidade interna e a leitura matematicamente consistente:
- a afirmação de conjugação no grupo completo é correta se o conjugador for \(r\) ou \(r^{-1}\);
- a afirmação de equivalência orientada não pode decorrer dessa conjugação, pois \(r\) reverte a orientação;
- \(r^2\), a simetria de período dois listada no exemplo, é central e não troca \(s\) com \(sr^2\).

A Figura 1.8 é apresentada por Snape como duas inversões fortes distintas, e a Figura 1.9 fornece os dois modelos diagramáticos de Sakuma. A distinção algébrica acima explica a diferença de classes sem precisar atribuir os rótulos individuais.

## 5. Consequência para a correspondência \(H\leftrightarrow h_i\)

A correspondência correta, neste estágio, é:
\[
\{H,F^2H\}
\longleftrightarrow
\{h_1,h_2\}
\longleftrightarrow
\{I_1(2;1),I_1(-2;-1)\}.
\]
Agora está demonstrado que os dois elementos do lado esquerdo pertencem a classes distintas de conjugação orientada. Isso elimina a possibilidade de que a falta de rótulo individual seja apenas uma redundância de equivalência.

Ainda não foi determinado:
\[
H=h_1\quad\text{ou}\quad H=h_2.
\]
Essa atribuição requer um mapa geométrico marcado entre a realização do eixo fixo de \(H\) na triangulação \(m004\) e um dos dois diagramas orientados de Sakuma. A álgebra do grupo determina as duas classes, mas não ordena os nomes \(h_1,h_2\).

## 6. Consequência para o atlas kht++

Os dois arquivos kht++ \(4_1\text{-}1\) e \(4_1\text{-}2\) devem ser tratados como candidatos às duas classes orientadas distintas, não como duas codificações automaticamente equivalentes da mesma inversão.

A correspondência entre os arquivos, os rótulos \(h_1,h_2\) e os automorfismos \(H,F^2H\) permanece não determinada. Para estabelecê-la, será necessário comparar o eixo orientado e a convenção de orientação do diagrama em cada entrada, e não apenas a palavra Morse ou a permutação abstrata dos tetraedros.

A escolha do puncture \(*\) continua independente: mesmo após identificar \(h_i\), será preciso transportar a marcação dos quatro extremos até a parametrização \(S^2_{4,*}\).

## 7. Resultado e classificação

- **Demonstrado:** \(\varepsilon(F)=-1\) e \(\varepsilon(H)=+1\).
- **Demonstrado:** o subgrupo orientado é \(D_4^+=\{1,F^2,H,F^2H\}\cong V_4\).
- **Demonstrado:** \(H\) e \(F^2H\) são classes de conjugação distintas em \(D_4^+\).
- **Demonstrado:** são conjugados no grupo completo por \(F\), que reverte a orientação ambiente.
- **Auditoria textual:** a simetria periódica de período dois \(r^2\) é central e não pode trocar as duas involuções; a frase de Snape sobre a “periodic symmetry” não pode ser lida literalmente como conjugação por \(r^2\).
- **Não determinado:** qual automorfismo é \(h_1\) e qual é \(h_2\).
- **Não determinado:** qual arquivo kht++ corresponde a cada uma das duas classes.
- **Não determinado:** o puncture \(*\) em cada parametrização.

## 8. Próximo passo

A Etapa 147 deve concentrar-se em um dado geométrico marcado que diferencie as duas classes: orientação do eixo fixo, orientação induzida nos dois pontos de interseção com o nó e a posição relativa desses pontos no diagrama 2-bridge. Deve-se confrontar diretamente os diagramas \(I_1(2;1)\) e \(I_1(-2;-1)\) com os dois arquivos kht++, preservando a orientação ambiente. Se os arquivos não contiverem essa informação, a identificação individual deverá continuar em aberto.

## 9. Referências

- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, Definition 1.2.1; Example 1.1.40; discussion following Figure 1.6; Figure 1.8; Figures 1.9–1.11; Proposition 1.2.11; Example 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), Proposition 3.6.
- E. Kang e J. H. Rubinstein, “Ideal triangulations of 3-manifolds I: spun normal surface theory”, *Geometry & Topology Monographs* 7 (2004), §5. https://arxiv.org/abs/math/0410541
- Diário de pesquisa, Etapas 139, 144 e 145.
