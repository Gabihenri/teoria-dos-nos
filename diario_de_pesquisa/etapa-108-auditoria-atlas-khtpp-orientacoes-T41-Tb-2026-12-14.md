# Etapa 108 — Auditoria do atlas kht++: entradas e orientações de T_{4_1} e T_b — 14/12/2026

## 1. Fontes consultadas

- KWZ24, §7.6–7.8, Table 1 e Table 2.
- Banco de dados computacional citado pelos próprios autores como [KWZ21a]:
  https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Página do exemplo T_4_1:
  https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Página do exemplo T_b:
  https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

KWZ24, Table 1 e Table 2, afirma que os cálculos de \(\widetilde{Kh}\) foram feitos com kht++ e remete a KWZ21a para dados brutos e orientações dos tangles usadas para fixar a graduação absoluta \(\delta\).

## 2. Entradas efetivamente publicadas

### Tangle T_{4_1}

A página do atlas informa:
\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0}
\]
e a linha de orientação de topo:
\[
(1,0).
\]

O arquivo de saída 'cxKhr-c0' foi gerado com kht++ v0.1-18-g2cfd40e, em 1 maio 2021, 09:28:53 GMT. A saída lista uma componente racional \(r(4)\) e duas componentes especiais \(s_4(\infty)\), em gradings indicados na própria página.

### Tangle T_b

A página do atlas informa:
\[
\texttt{l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2}
\]
e a linha de orientação de topo:
\[
(1,1).
\]

O arquivo de saída 'cxKhr-c0' foi gerado com kht++ v0.1-18-g2cfd40e, em 1 maio 2021, 09:29:10 GMT. A página mostra as componentes especiais de slope \(\infty\) e as respectivas gradings. O 'cxBNr-c0' foi gerado na mesma versão e horário de referência.

## 3. O que a comparação estabelece

1. Os registros de \(T_{4_1}\) e \(T_b\) são entradas computacionais distintas, não a mesma palavra com uma simples alteração visível do sufixo de orientação.
2. Os dois exemplos têm a mesma versão do kht++ nos resultados 'c0' publicados e foram calculados com diferença de 17 segundos.
3. As orientações de topo registradas são distintas: \((1,0)\) para \(T_{4_1}\) e \((1,1)\) para \(T_b\).
4. A página de \(T_b\) é a saída do tangle final. Ela não apresenta a decomposição intermediária em dois fatores \(T_{4_1}\), nem uma palavra de entrada do fator já rotacionado.
5. A igualdade da versão e a proximidade temporal reduzem uma fonte de variação computacional para a comparação 'c0', mas não resolvem a identificação topológica da fronteira.

A notação \((1,0)\) e \((1,1)\) é registrada aqui como aparece no campo de orientação de topo do kht++. Não a reinterpretamos como identificação de strong inversion, escolha de extremo distinguido ou mapa modular, pois a página não fornece essa equivalência.

## 4. Auditoria das diferenças entre campos

A página \(T_{4_1}\) mostra saídas para 'c0', 'c2', 'c3', 'c5', 'c7' e 'c11'. Para \(T_b\), a página também contém essas opções; contudo, há diferença de versão em parte dos resultados: por exemplo, o 'cxBNr-c2' de \(T_b\) informa 'v0.1-23-ga307146', enquanto o 'cxBNr-c0' informa 'v0.1-18-g2cfd40e'.

Assim, diferenças entre resultados de campos distintos não devem ser atribuídas exclusivamente ao campo sem controlar a versão do programa. Para comparações de graduação absoluta e orientação, o par 'c0' é a comparação documental mais limpa entre os dois exemplos, mas ainda é necessário recuperar os arquivos brutos de orientação citados no artigo.

## 5. Relação com as afirmações de KWZ24

KWZ24 §7.6 afirma que as duas strong inversions do figure-eight produzem tangles relacionados por mirror. §7.8 afirma que \(T_b\) é soma de dois exemplares de \(T_{4_1}\), após girar um deles por \(\pi/2\).

O atlas confirma as entradas e saídas dos tangles finais \(T_{4_1}\) e \(T_b\), mas não documenta:
- qual strong inversion foi usada em cada fator da soma;
- qual extremo distinguido foi escolhido em cada fator;
- qual identificação dos quatro extremos foi usada na soma;
- a palavra kht++ do fator rotacionado antes da soma;
- o mapa induzido na fronteira ou sua classe em \(\operatorname{Mod}(S^2_{4,*})\).

Portanto, a matriz candidata \(A=\begin{pmatrix}0&1\\-1&4\end{pmatrix}\) continua não identificada geometricamente. Os dados do atlas não autorizam promovê-la a matriz da rotação real.

## 6. Conclusões classificadas

- **Confirmado por dado primário:** entrada kht++ e orientação de topo \((1,0)\) de \(T_{4_1}\).
- **Confirmado por dado primário:** entrada kht++ e orientação de topo \((1,1)\) de \(T_b\).
- **Confirmado:** 'cxKhr-c0' dos dois exemplos usa kht++ v0.1-18-g2cfd40e.
- **Confirmado:** o atlas apresenta o tangle final \(T_b\), não sua decomposição rotacionada em dois fatores.
- **Não determinado:** interpretação topológica das orientações de topo em termos de strong inversion e extremo distinguido.
- **Não determinado:** palavra do fator rotacionado e mapa da fronteira.
- **Condicional:** matriz candidata \(A\).
- **Sem alegação de novidade.**

## 7. Próximo passo

A próxima investigação deve recuperar os dados brutos de KWZ21a e o significado preciso da orientação de topo do formato kht++. Em paralelo, deve-se reconstruir a decomposição geométrica de \(T_b\) em dois fatores a partir do diagrama da publicação, mantendo explícita a identificação dos quatro endpoints. Só então será possível comparar a palavra calculada do fator girado com a entrada final de \(T_b\).

## 8. Referências

- Kotelskiy, Watson e Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), §§7.6–7.8, Tables 1–2. DOI: 10.1112/S0010437X24007152.
- KWZ21a, base de dados kht++ citada pelos autores: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Página T_4_1: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Página T_b: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html
- Diário de pesquisa, Etapas 104–107.
