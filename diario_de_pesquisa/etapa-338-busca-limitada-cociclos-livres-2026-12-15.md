# Etapa 338 — Busca limitada de cociclos no grupo livre — 15/12/2026

## Objetivo

Investigar a equação
\[
N_\sigma(g)=g\,\sigma(g)\,\sigma^2(g)=1
\]
na apresentação reduzida, sem confundir busca por palavras curtas com classificação em
\(G\). A ação usada é a certificada na Etapa 332.

Escrevemos
\[
a=g_{68},\qquad b=g_{665},\qquad c=g_{668}.
\]
Então
\[
\sigma(a)=a^{-1}bc,\qquad
\sigma(b)=a^{-1}b,\qquad
\sigma(c)=b^{-1}.
\]

## Resultado computacional limitado

O verificador
\texttt{scripts/borromean_stage338_bounded_free_cocycle_search.py}
enumera palavras reduzidas em \(F(a,b,c)\) de comprimento até 5 e testa a norma por
redução livre exata. Foram encontrados 39 cociclos livres não triviais nesse intervalo.
Para cada um, o programa procura uma testemunha \(h\) de comprimento até 6 tal que
\[
g=h^{-1}\sigma(h).
\]
Todos os 39 candidatos encontrados admitem tal testemunha. A identidade implica
\[
h g\sigma(h^{-1})=1,
\]
portanto cada candidato representa a classe trivial de conjugação torcida, já no grupo
livre e, consequentemente, também em qualquer quociente no qual a ação induzida esteja
bem definida.

Exemplo explícito:
\[
g=a,\qquad h=b^{-1}.
\]
De fato, \(\sigma(b)=a^{-1}b\), logo
\[
h^{-1}\sigma(h)
=b\,\sigma(b^{-1})
=b(b^{-1}a)=a.
\]
Assim, \(a\sigma(a)\sigma^2(a)=1\) e o elemento \(a t\) é conjugado a \(t\)
por \(b^{-1}\).

## O que foi efetivamente provado

- As identidades de norma dos candidatos listados são identidades no grupo livre, não
  apenas igualdades presumidas no quociente.
- As testemunhas de conjugação torcida são identidades livres explícitas.
- A busca finita não encontrou uma classe não trivial entre os cociclos cuja norma já
  se reduz a 1 livremente.


## Resultado adicional: gerador primitivo do eixo singular

O verificador scripts/borromean_stage338_singular_axis_generator.py encontrou a palavra

\[
h=g_{665}g_{68}^{-1}g_{668}^{-1}g_{665}.
\]

A igualdade \(\sigma(h)=h\) em \(G\) é certificada sem busca heurística: a diferença livremente reduzida satisfaz

\[
\sigma(h)h^{-1}=\operatorname{rot}_5(A^{-1}),
\]

isto é, é exatamente a quinta rotação cíclica do inverso de um relator definidor. Logo, \(h\) centraliza o elemento de isotropia \(t\) no grupo orbifold.

Pelo isomorfismo de Nielsen da Etapa 329,

\[
\phi(h)=m_1m_2m_1^{-1}m_3m_1,
\]

cuja classe em \(H_1(G;\mathbb Z)\), na base meridiana, é \((1,1,1)\), portanto primitiva.

O centralizador de um elemento elíptico não trivial numa rede hiperbólica torsion-free é cíclico. Como \(h\) é um elemento não trivial desse centralizador e sua classe de homologia é primitiva, ele gera o subgrupo de translações do eixo:

\[
C_G(t)=\langle h\rangle\cong\mathbb Z,
\qquad
C_\Gamma(t)=\langle t,h\rangle\cong C_3\times\mathbb Z.
\]

Isso identifica uma componente geodésica singular e seu gerador primitivo. Não determina se existem outras componentes associadas a classes de conjugação distintas de elementos de ordem três.

Certificado: certificados/borromean_stage338_singular_axis_generator.json. A invariância do fecho normal sob \(\sigma\), necessária para a ação induzida em \(G\), foi certificada separadamente na Etapa 340.

## Limite essencial: completude

Isto **não** calcula \(H^1(C_3,G)\). Um cociclo em \(G\) pode ter um levantamento
\(w\in F(a,b,c)\) para o qual \(N_\sigma(w)\) seja não trivial no grupo livre,
mas pertença ao fecho normal dos relatores de \(G\). Esses casos não entram no teste
de redução livre realizado aqui.

A busca também não demonstra que todo cociclo de \(G\) seja conjugado a um dos
candidatos examinados. Não há, portanto, classificação completa nem conclusão sobre
o número de componentes do enlace singular.

## Próxima obrigação matemática

Usar a apresentação de \(G\), os dois relatores distintos e suas imagens por
\(\sigma\) para estudar as palavras cujo produto de norma pertence ao fecho normal.
Será necessário um certificado de igualdade no grupo apresentado (por exemplo, uma
expressão explícita como produto de conjugados dos relatores) e, separadamente, um
argumento de completude para a classificação das classes.

## Estado

**Resultado parcial certificado por identidades livres; classificação em \(G\) em aberto.**
Não se afirma originalidade ou prioridade. Bibliografia permanece preliminar.
