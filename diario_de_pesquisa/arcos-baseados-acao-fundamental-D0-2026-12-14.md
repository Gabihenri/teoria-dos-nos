# Arcos parametrizadores como laços baseados e ação de D₀ — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** estrutura topológica dos arcos identificada por fonte complementar; palavras dos arcos e sua imagem explícita sob D₀ ainda não determinadas.

## 1. Nova descrição publicada dos arcos

A seção 5.1 e a Figura 12(b) de Lukas Lewark e Claudius Zibrowius, *Rasmussen invariants of Whitehead doubles and other satellites*, J. reine angew. Math. 816 (2024), 241–296, descrevem explicitamente a parametrização de (S^2_{4,*}):

- são dois arcos cinzentos pontilhados;
- cada arco começa e termina no puncture especial (*);
- juntos, eles separam os três punctures não especiais;
- a figura inclui a imersão do quiver da álgebra (mathcal B) na superfície.

O texto explica que, depois de colocar uma multicurva em posição de interseção mínima com essa parametrização, cada interseção corresponde a um gerador: o arco superior ou o arco à esquerda determina o idempotente. Um subcaminho da multicurva entre duas interseções consecutivas, que não encontra a parametrização no interior, determina uma seta/diferencial por comparação com o caminho correspondente no quiver.

Referência: L. Lewark e C. Zibrowius, *Rasmussen invariants of Whitehead doubles and other satellites*, J. reine angew. Math. 816 (2024), §5.1, Figura 12(b), em particular a descrição após a Figura 12. DOI: https://doi.org/10.1515/crelle-2024-0061.

Esta descrição complementa Kotelskiy–Watson–Zibrowius, *Thin links and Conway spheres*, §5.1, Figura 13(c), e §6.1, Figura 13(d), que especificam os dois arcos e os vértices dos quadrados especiais no levantamento.

## 2. Reformulação precisa do problema

Como cada arco tem ambas as extremidades no puncture especial, após escolher uma pequena convenção de base junto a (*), podemos tratá-los como dois laços baseados
[
alpha_1,alpha_2inpi_1(S^2_{4,*},*),
]
com a ressalva de que a parametrização original é dada por arcos com extremidades no puncture removido; formalmente, trabalha-se com um ponto-base truncado em uma pequena vizinhança de (*).

A ação de (D_0) relevante não é apenas a ação linear na homologia do toro duplo recobrimento. É a ação induzida
[
(D_0)_*:pi_1(S^2_{4,*},*)longrightarrowpi_1(S^2_{4,*},*)
]
sobre as classes relativas/baseadas dos dois arcos.

A curva (s_4(0)) ser fixa geometricamente por (D_0) não implica que (alpha_1,alpha_2) sejam fixos. A parametrização transformada é
[
ig(D_0(alpha_1),D_0(alpha_2)ig),
]
e o complexo reconstruído depende de suas classes relativas e da posição dos cruzamentos com a curva.

## 3. Informação algébrica geral sobre o twist

Escolha meridianos baseados para os três punctures não especiais, com os dois punctures inferiores no disco limitado pela curva de torção. A curva de torção representa, a menos da convenção de ordem e orientação, a palavra periférica formada pelos dois meridianos inferiores.

Um Dehn twist ao redor dessa curva preserva a classe periférica e age trivialmente nos meridianos externos ao disco. Nos meridianos internos, a ação baseada é dada por conjugação pela palavra periférica (ou por sua inversa, conforme o sentido positivo escolhido). Isso descreve a ação padrão de um twist separador sobre o grupo fundamental.

**Limite:** essa descrição não fornece ainda as palavras de (alpha_1) e (alpha_2) nesses meridianos. Não se deve substituir os arcos da Figura 12(b) por meridianos escolhidos arbitrariamente. É necessário extrair a identificação do desenho com uma base explícita de (pi_1), mantendo os endpoints e a ordem dos punctures.

## 4. Consequência para geradores e graduação

Se (gamma=s_4(0)), os geradores do complexo são os pontos de (gammacap(alpha_1cupalpha_2)), em posição mínima. Sob o twist, a curva pode ser mantida ponto a ponto por escolha de representante, mas os arcos passam a (D_0(alpha_i)). Assim, os pontos de interseção usados na nova parametrização são, em geral, pontos de
[
gammacapig(D_0(alpha_1)cup D_0(alpha_2)ig).
]

Para obter um isomorfismo de complexos, é necessário:
1. calcular as classes dos dois arcos e suas imagens;
2. pôr os arcos transformados em posição mínima com (gamma);
3. construir a bijeção entre os pontos de interseção;
4. identificar, para cada subcaminho entre cruzamentos consecutivos, o caminho correspondente no quiver embutido;
5. comparar os elementos da álgebra e as graduações dos geradores.

Só então se poderá usar a fórmula de Euler measure
[
delta(y)-delta(x)=-2e(arphi)
]
para comparar os graus relativos.

## 5. Estado atualizado

**Estabelecido:**
- (D_0) fixa a curva imersa (s_4(0)) como objeto geométrico não graduado, pelo argumento de suporte disjunto registrado em documento separado.
- Os dois arcos parametrizadores são arcos baseados no puncture especial, que separam os três punctures não especiais.
- A função algébrica dos arcos é explícita: interseções dão geradores/idempotentes; subcaminhos dão diferenciais via o quiver.

**Ainda em aberto:**
- palavras explícitas (alpha_1,alpha_2) numa base meridiana de (pi_1);
- imagens exatas ((D_0)_*(alpha_i));
- bijeção de geradores e correspondência de diferenciais;
- equivalência bigraduada e shift absoluto.

## 6. Próximo cálculo

Construir um modelo planar com puncture especial marcado, três meridianos não especiais e a curva separadora dos dois punctures inferiores. Ler da Figura 12(b) a posição dos dois arcos, escolher uma base meridiana compatível e escrever as palavras dos arcos. Aplicar a automorfia de Dehn twist e reduzir as palavras. O resultado deve ser confrontado com a parametrização da Figura 13(c)/(d) de *Thin links and Conway spheres*, não apenas com a homologia do toro.

Não atribuir coordenadas ou palavras aos arcos sem uma identificação inequívoca do desenho.
