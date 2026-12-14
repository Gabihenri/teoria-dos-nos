# Fundamentos II — Demonstração do teorema de Reidemeister (caso suave)

**Estado:** demonstração baseada em teoria de singularidades; hipóteses e dependências explicitadas.  
**Autor:** Leandro Sabino dos Santos.

## 1. Enunciado e categoria

Sejam (K_0,K_1subsetmathbb R^3) enlaces suaves compactos, e sejam (D_0,D_1) diagramas regulares obtidos por uma mesma projeção ortogonal genérica. Se (K_0) e (K_1) são ambient-isotópicos por uma isotopia suave, então (D_0) e (D_1) se relacionam por uma sequência finita de isotopias planares e movimentos de Reidemeister I, II e III. Reciprocamente, cada um desses movimentos preserva o tipo de enlace.

A formulação em (mathbb R^3) pode ser transportada para (S^3) escolhendo uma carta que contenha a imagem compacta da isotopia. O argumento abaixo é apresentado na categoria suave. A versão PL é um resultado paralelo e exige seu próprio argumento de general position/triangulação; não será tratada como consequência automática desta demonstração.

## 2. Direção fácil: os movimentos preservam o enlace

Uma isotopia planar apenas redesenha o diagrama sem alterar sua informação de sobre/baixo. Cada movimento de Reidemeister é realizado dentro de uma pequena bola tridimensional que encontra o enlace apenas nos arcos envolvidos, mantendo o enlace fixo fora dessa bola:

- **I:** o arco é deformado localmente para criar ou desfazer uma pequena volta, sem auto-interseção espacial;
- **II:** dois arcos são reposicionados localmente, criando ou eliminando dois cruzamentos da projeção, sem que os arcos se atravessem no espaço;
- **III:** um arco é deslizado através da região projetada de um cruzamento, preservando a ordem espacial dos três ramos.

Essas descrições correspondem a isotopias locais de arcos embutidos. Estendendo a isotopia local por identidade fora da bola, obtemos uma isotopia ambiente do enlace. Logo, uma sequência finita desses movimentos preserva o tipo de enlace.

**Observação de rigor.** A descrição geométrica é o argumento local padrão. Uma apresentação totalmente formal pode ser feita escolhendo coordenadas na bola e escrevendo explicitamente as famílias de embeddings dos arcos. O ponto essencial é que os movimentos são realizados em 3D, não por cruzamento físico dos ramos.

## 3. Direção principal: uma isotopia produz uma família de diagramas

Suponha que (K_0) e (K_1) sejam suavemente isotópicos. Representemos a isotopia por um embedding suave
[
f:[0,1]	imes Llongrightarrow [0,1]	imesmathbb R^3,
]
onde (L) é a união disjunta de círculos que parametriza as componentes, de modo que a primeira coordenada de (f(t,x)) seja (t). Assim, cada fatia (f({t}	imes L)) é um enlace (K_t), e os extremos são (K_0,K_1).

Fixe a projeção ortogonal (pi:mathbb R^3	omathbb R^2) que define os diagramas. Considere
[
P=operatorname{id}_{[0,1]}	imespi,qquad
phi=Pcirc f:[0,1]	imes Llongrightarrow[0,1]	imesmathbb R^2.
]
A aplicação (phi) registra, simultaneamente, o parâmetro da isotopia e a projeção plana de cada enlace.

Uma perturbação suficientemente pequena e genérica de (f), mantendo os enlaces extremos e a condição de que cada fatia seja um enlace, permite colocar (phi) em posição geral. A justificação é um resultado de genericidade/transversalidade; não é uma consequência apenas da continuidade da isotopia.

## 4. Eventos singulares genéricos

O domínio de (phi) é uma superfície e o contradomínio é uma variedade tridimensional. Pelo teorema de forma normal de Whitney para mapas genéricos de dimensão (2) em dimensão (3), os pontos singulares isolados relevantes podem ser postos localmente na forma de uma *Whitney umbrella*:
[
(x,y)longmapsto (x^2,xy,y).
]
Fora desses pontos, (phi) é uma imersão.

Por outro argumento de posição geral, podemos ainda supor:
1. que não há pontos com quatro ou mais pré-imagens;
2. que os pontos de imagem dupla formam, fora dos pontos especiais, uma união de curvas;
3. que há apenas um número finito de pontos triplos;
4. que as singularidades especiais ocorrem em parâmetros distintos, um evento de cada vez;
5. que os parâmetros (t=0,1) correspondem aos diagramas regulares escolhidos.

A compacidade do domínio, junto com a genericidade e a separação dos eventos, permite reduzir a um número finito de parâmetros excepcionais. Entre dois parâmetros excepcionais consecutivos, a família de diagramas varia por isotopia planar.

## 5. Identificação dos três eventos

Considere as fatias ({t}	imesmathbb R^2). Quando (t) varia, um diagrama só pode deixar de ser regular nos eventos genéricos abaixo.

### 5.1. Singularidade de Whitney: movimento I

Quando a fatia atravessa transversalmente a imagem de uma singularidade de Whitney, aparece ou desaparece localmente uma pequena alça com um cruzamento. A seção bidimensional antes e depois do evento difere por um movimento de Reidemeister I.

### 5.2. Tangência da curva de pontos duplos: movimento II

Os pontos duplos da projeção, acompanhados pelo parâmetro (t), formam genericamente uma curva no espaço ([0,1]	imesmathbb R^2). Quando a fatia ({t}	imesmathbb R^2) fica tangente a essa curva, dois pontos duplos são criados ou eliminados. No diagrama, isso é exatamente um movimento de Reidemeister II.

### 5.3. Ponto triplo: movimento III

Em um ponto triplo, três ramos da projeção coincidem no mesmo ponto, com as transversalidades genéricas apropriadas. Localmente, a imagem é modelada por três folhas que se intersectam. As fatias imediatamente antes e depois do parâmetro excepcional diferem pela passagem de um ramo através do cruzamento formado pelos outros dois: movimento de Reidemeister III.

Não há, em posição geral, eventos simultâneos ou singularidades mais complicadas. Esses casos têm codimensão maior e são evitados por uma perturbação genérica de uma família a um parâmetro.

## 6. Conclusão

Ordene os parâmetros excepcionais:
[
0<t_1<t_2<cdots<t_N<1.
]
Em cada intervalo fechado entre parâmetros consecutivos, sem evento singular no interior, os diagramas são planarmente isotópicos. Ao atravessar cada (t_i), ocorre exatamente um movimento I, II ou III. Como há finitos parâmetros excepcionais, a isotopia de (K_0) a (K_1) induz uma sequência finita de isotopias planares e movimentos de Reidemeister que transforma (D_0) em (D_1).

Com a direção da Seção 2, conclui-se a equivalência no caso suave.

(square)

## 7. Dependências e limites da demonstração

A prova acima usa explicitamente:

- existência de uma isotopia suave entre os enlaces;
- possibilidade de perturbar a isotopia relativamente aos extremos sem perder a condição de enlace em cada fatia;
- teorema de genericidade/posição geral para a aplicação (phi);
- forma normal de Whitney para mapas genéricos de uma superfície em uma 3-variedade;
- identificação local dos eventos de singularidade com os movimentos I, II e III;
- compacidade para obter um número finito de eventos.

Portanto, esta é uma demonstração no quadro suave, apoiada em resultados de transversalidade e teoria de singularidades. Não é uma prova elementar independente desses teoremas. Também não demonstra, por si só, a versão PL nem a versão para embeddings selvagens.

## 8. Classificação do que foi estabelecido

| Afirmação | Estado neste texto |
|---|---|
| Cada movimento de Reidemeister preserva o tipo de enlace | Argumento geométrico local apresentado |
| Isotopia suave implica sequência finita de movimentos | Demonstração reduzida a Whitney + genericidade |
| Apenas I, II e III ocorrem genericamente numa família a um parâmetro | Consequência do quadro de posição geral explicitado |
| Versão PL | Não demonstrada aqui |
| Algoritmo eficiente para decidir equivalência | Não afirmado |

## 9. Referências consultadas

- P. S. Ozsváth, A. I. Stipsicz e Z. Szabó, *Grid Homology for Knots and Links*, Appendix B, §B.1, especialmente pp. 367–370 na versão preliminar disponibilizada pelos autores. A prova suave apresentada aqui segue a estratégia via teoria de singularidades exposta nessa seção.
- C. C. Adams, *The Knot Book: An Elementary Introduction to the Mathematical Theory of Knots*. Referência didática para diagramas e movimentos; não é a fonte principal da demonstração suave acima.
- D. Rolfsen, *Knots and Links*. Referência clássica para fundamentos e equivalência de nós e enlaces.

**Nota bibliográfica:** a referência de Ozsváth–Stipsicz–Szabó deve ser completada com os dados da edição publicada e conferida antes de uma citação formal em artigo. A paginação indicada corresponde à versão preliminar consultada.
