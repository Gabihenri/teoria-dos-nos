# Realização computacional explícita de s₂(0): registro KWZ21a/3_1 — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** realização concreta localizada e dados transcritos da base dos autores; ação do twist D₀ ainda não calculada.

## 1. Fonte e identificação correta do exemplo

A base de dados KWZ21a, associada ao programa kht++, contém a página:

https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/3_1.html

O identificador de página `3_1` é o nome do exemplo na base de dados. **Não deve ser confundido com o nó/trefoil (3_1).** O conteúdo corresponde ao tangle usado no Example 7.15 de *Thin links and Conway spheres*, isto é, o subtangle do A-knot espesso ilustrado na Figura 27.

A correspondência é confirmada pelo artigo: para coeficientes (mathbf{k}=mathbb Q,mathbb F_3,mathbb F_5,mathbb F_7,mathbb F_{11}), o invariante Khovanov do tangle contém
[
widetilde{mathrm{Kh}}(T;mathbf{k})
=
{r_1(-1/2),,2cdot s_4(infty),,6cdot s_2(infty)}.
]
A página da base de dados registra a versão na inclinação zero, antes da mudança de inclinação que leva a (infty).

Referência: Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, Example 7.15, DOI 10.1112/S0010437X24007152; base computacional KWZ21a, exemplo `3_1`.

## 2. Dados extraídos diretamente da seção Khovanov multicurve

Na página kht++, seção “Khovanov multicurve (widetilde{mathrm{Kh}}(T))”, opção `-c0-dp.l1.y2.y0.u1.`, são listadas nove componentes:

| Componente | Graduação da componente indicada pela base |
|---|---|
| (r(2)) | (q=8/3, delta_{|}=1) |
| (s_2(0)) | (q=7, delta_{|}=1/2) |
| (s_2(0)) | (q=9, delta_{|}=1/2) |
| (s_2(0)) | (q=9, delta_{|}=1/2) |
| (s_2(0)) | (q=11, delta_{|}=1/2) |
| (s_2(0)) | (q=1, delta_{|}=3/2) |
| (s_2(0)) | (q=3, delta_{|}=3/2) |
| (s_4(0)) | (q=-3, delta_{|}=5/2) |
| (s_4(0)) | (q=-1, delta_{|}=5/2) |

A página também disponibiliza opções de diagramas e metadados para o mesmo dado de entrada. As opções `-c2`, `-c3`, `-c5`, `-c7) e `-c11` exibem as versões calculadas com outros valores de parâmetro/campo; não se deve misturar esses resultados sem fixar o coeficiente.

## 3. O que isso resolve para o nosso problema

1. Existe uma realização computacional concreta de componentes (s_2(0)); não precisamos inferir o caso (s_2) do tipo D publicado para (s_4(infty)).
2. A base fornece a apresentação por palavras/diagramas de tipo D, com geradores, rótulos algébricos e graduações, o que dá um objeto para reconstruir.
3. O tangle contém seis cópias de (s_2(0)), distribuídas em dois níveis de (delta_{|}), além de duas cópias de (s_4(0)) e uma componente racional. É uma realização rica, mas não isola uma única cópia de (s_2).
4. A existência dessas cópias não prova que (D_0) as fixe, nem determina o shift sob a ação do twist.

## 4. Limite técnico importante

A notação linear compacta da página kht++ é uma codificação da estrutura tipo D, não uma lista textual já interpretada de todos os vértices e setas. Para calcular a ação de (D_0), precisamos decodificar a figura SVG/arquivo de entrada, identificar os dois arcos parametrizadores e reconstruir a bijeção dos geradores. A tentativa de abrir diretamente o SVG pelo navegador de pesquisa não funcionou; a página HTML, contudo, expõe os dados textuais acima.

Não se atribui aqui qualquer shift ao twist.

## 5. Próxima etapa operacional

- Obter o SVG ou arquivo de entrada da página `3_1` por um caminho acessível.
- Decodificar a palavra de tipo D da componente (s_2(0)), fixando uma das seis cópias e seu par ((q,delta_{|})).
- Aplicar a ação geométrica (D_0(x,y)=(x+2y,y)) à parametrização, não apenas à classe de slope.
- Construir a equivalência de tipo D induzida e calcular seu grau em um gerador; conferir os demais geradores e os rótulos (S,D).

**Conclusão:** o caso (s_2(0)) tem agora uma realização computacional identificada em fonte primária. A lacuna não é mais a inexistência de um modelo de referência, mas a decodificação e a ação graduada de (D_0) nesse modelo.

## 6. Auditoria da semântica da saída kht++ (correção de interpretação)

A documentação oficial do kht++ foi consultada diretamente no repositório público `cbz20/khtpp`, arquivo `docs/Output.md`.

Ela estabelece:

- Para um tangle de quatro pontas, cada somando de `cxKhr` é uma cadeia cíclica de idempotentes `⬮` e `⬯`, com setas alternadas rotuladas por potências de \(S\) e \(D\).
- Setas \(D^n\) ligam idempotentes do mesmo tipo.
- Setas \(S^{2n}\) ligam idempotentes do mesmo tipo; potências ímpares de \(S\) ligam idempotentes opostos.
- A cadeia deve ser lida ciclicamente: a última seta fecha no primeiro gerador.
- A tripla \(h,q,\delta\) que antecede a cadeia é a graduação do primeiro gerador.
- Quando a componente é reconhecida como \(s_n(p/q)\) ou \(r_n(p/q)\), o \(q\) que aparece após a cadeia é a média das graduações quânticas dos geradores da componente; \(\delta_{|}\) é a graduação vertical da componente. Não são a lista dos graus individuais dos geradores.

Portanto, os pares \((q,\delta_{|})\) transcritos na seção 2 deste arquivo devem ser entendidos como **metadados de componente** (média quântica e graduação vertical), não como bigraduação de cada gerador. A cadeia tipo D, junto da graduação do primeiro gerador, é que permite recuperar as graduações dos demais usando os graus das setas.

### Distinção entre dois arquivos chamados `3_1`

O repositório do programa kht++ contém `examples/tests/3_1.kht`, que codifica o trefoil como teste do software. Esse arquivo **não é** o registro da base KWZ21a `examples/ThinLinksAndConwaySpheres/3_1.html` citado no Example 7.15 de *Thin links and Conway spheres*. Não se deve usar a entrada de teste do trefoil como se fosse a entrada do tangle do artigo.

### O que ainda falta para a ação do twist

O repositório do programa documenta e implementa o cálculo das invariantes, mas a inspeção dos arquivos públicos não revelou, até aqui, uma implementação de uma ação de mapping class no modelo tipo D. O programa é uma ferramenta para calcular o invariante do tangle, não uma prova automática de equivariância sob \(D_0\).

Para prosseguir sem inferências indevidas, precisamos da cadeia textual exata da cópia escolhida de \(s_2(0)\) na página KWZ21a, ou do arquivo `cxKhr` correspondente. A cadeia, com o primeiro grau \((h,q,\delta)\), permitirá reconstruir a graduação de cada vértice; ainda será necessário construir geometricamente o mapa induzido pelo twist.
