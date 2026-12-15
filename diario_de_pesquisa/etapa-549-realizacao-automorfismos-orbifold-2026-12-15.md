# Etapa 549 — realização de automorfismos do orbifold e expoentes locais — 15/12/2026

## Objetivo

Dar uma fundamentação explícita, com referência publicada, à passagem usada na etapa 548: para o orbifold hiperbólico compacto de assinatura \((0;2,3,\Delta)\), \(\Delta\ge7\), os automorfismos abstratos do grupo são geométricos; além disso, a ação no gerador local de ordem \(\Delta\) é apenas identidade ou inversão.

## 1. Orbifold e hipótese geométrica

Seja
\[
\mathcal O_\Delta=S^2(2,3,\Delta),\qquad \Delta\ge7.
\]
Sua característica de Euler orbifold é
\[
\chi_{\rm orb}(\mathcal O_\Delta)
=\frac12+\frac13+\frac1\Delta-1
=\frac1\Delta-\frac16<0.
\]
Logo \(\mathcal O_\Delta\) é um orbifold hiperbólico compacto, sem bordo, sem espelhos e sem cúspides, com grupo
\[
\Gamma_\Delta=\langle x,y,z\mid x^2=y^3=z^\Delta=xyz=1\rangle.
\]

Os três pontos cônicos têm ordens distintas \(2,3,\Delta\). Uma homeomorfia de orbifold preserva a ordem local do estabilizador; portanto, cada um dos três pontos cônicos é preservado individualmente.

## 2. Teorema de realização aplicável

Kolbe e Evans, *Isotopic tiling theory for hyperbolic surfaces*, Geometriae Dedicata 212 (2021), 177–204, DOI 10.1007/s10711-020-00554-2, provam:
- no Teorema 2, a identificação entre o grupo de classes de mapeamento do orbifold e os automorfismos externos que preservam tipo e orientação;
- na Proposição 2, para orbifolds compactos sem bordo, elementos hiperbólicos de bordo ou cúspides, todo automorfismo de \(\pi_1(\mathcal O)\) é realizado geometricamente.

A segunda afirmação aplica-se diretamente a \(\mathcal O_\Delta\). Assim, não precisamos supor que um automorfismo abstrato qualquer seja geométrico: a realização é garantida pelo resultado citado. A discussão de automorfismos orientáveis e reversores de orientação aparece também na seção 4 do artigo.

Referência:
B. Kolbe e M. E. Evans, “Isotopic tiling theory for hyperbolic surfaces”, *Geom. Dedicata* 212 (2021), 177–204. DOI: 10.1007/s10711-020-00554-2.

## 3. Restrição do expoente no cone de ordem máxima

Como os pontos cônicos têm ordens distintas, uma homeomorfia de orbifold não pode permutá-los. Em particular, o ponto de ordem \(\Delta\) é fixado.

Escolha uma vizinhança orbifold desse ponto. Seu modelo local é o quociente de um disco por uma rotação \(R_{1/\Delta}\) de ordem \(\Delta\). Uma homeomorfia que preserva o ponto induz no círculo local uma conjugação entre \(R_{1/\Delta}\) e \(R_k\), para algum \(k\) coprimo a \(\Delta\).

O número de rotação em \(\mathbb R/\mathbb Z\) é invariante por conjugação que preserva orientação e muda de sinal sob conjugação que inverte orientação. Portanto:
- se a homeomorfia preserva orientação, \(k/\Delta=1/\Delta\pmod1\), logo \(k\equiv1\pmod\Delta\);
- se inverte orientação, \(k/\Delta=-1/\Delta\pmod1\), logo \(k\equiv-1\pmod\Delta\).

Assim, para o gerador elíptico \(z\):
\[
\boxed{z\longmapsto uzu^{-1}\quad\text{ou}\quad uz^{-1}u^{-1}.}
\]
Não são permitidas potências primitivas arbitrárias \(z^k\), apesar de elas definirem automorfismos do grupo cíclico local isolado. A restrição vem da conjugação topológica no orbifold inteiro.

A mesma conclusão é compatível com o argumento algébrico de Kolbe–Evans na seção 4: para automorfismos que preservam orientação e tipo, um gerador elíptico não pode ser enviado a uma potência não trivial própria conjugada; a orientação reversora inverte a relação global.

## 4. Consequência para a ação cohomológica

A etapa 542 calculou a ação da reflexão no cokernel das mudanças de levantamento:
\[
T_\Delta(d,a,b,c)=(a,a,-b,\Delta d-c).
\]
Como
\[
T_\Delta(v)+v=a r_1+d r_3
\]
é uma combinação das colunas da matriz de relações, temos
\[
[T_\Delta(v)]=-[v].
\]
A componente preservadora de orientação age trivialmente nas classes periféricas e a reversora atua por inversão. Logo a ação induzida pelo automorfismo do orbifold no grupo de extensões está contida em \(\{+I,-I\}\).

Além disso, um isomorfismo do grupo total pode inverter o gerador central, o que também multiplica a classe por \(-1\). A composição dessas duas possibilidades continua em \(\{+I,-I\}\). Portanto, a condição necessária da etapa 548 — mesma órbita conjunta de sinal — está agora apoiada por um teorema de realização aplicável ao orbifold específico e pela restrição local de número de rotação.

## 5. Aplicação a \(\Delta=9\)

Para \((\Delta,|p|)=(9,3)\), as etapas 546–547 dão as classes
\[
(1,1),\qquad(1,-1)\in C_3\oplus\mathbb Z.
\]
As órbitas de sinal são
\[
\{(1,1),(2,-1)\},\qquad
\{(1,-1),(2,1)\},
\]
e são disjuntas. Como qualquer isomorfismo total preserva o centro característico, induz automorfismo do quociente e, pela realização acima, só pode induzir as ações já consideradas, essas duas classes não podem corresponder a grupos totais isomorfos.

Conclusão específica:
\[
\boxed{G_{3/(-1)}\not\cong G_{3/2}}
\]
na notação em que os pares de cirurgia são \((p,q)=(3,-1)\) e \((3,2)\), respectivamente, para a família e as apresentações definidas no diário.

A afirmação é sobre isomorfismo abstrato dos grupos. Não é uma classificação de homeomorfismo dos espaços de cirurgia, nem prova que a órbita de sinal seja suficiente para isomorfismo em toda a família.

## 6. Escopo

- O argumento de realização aplica-se a \(\Delta\ge7\), quando \(\mathcal O_\Delta\) é hiperbólico compacto.
- \(\Delta=6\) é euclidiano; embora Kolbe–Evans observem que uma versão do argumento de realização também vale no caso euclidiano, a estrutura do grupo e sua ação precisam ser auditadas separadamente.
- Os casos \(1\le\Delta\le5\) permanecem cobertos pelas etapas esféricas anteriores.
- O script verifica somente a aritmética dos números de rotação e a disjunção das órbitas; a realização geométrica é um teorema externo citado, não algo provado por computação.

## Conclusão

A lacuna de realização identificada na revisão foi fechada para o regime hiperbólico: a Proposição 2 de Kolbe–Evans aplica-se ao orbifold compacto \(S^2(2,3,\Delta)\), e a análise local do número de rotação restringe o expoente do cone máximo a \(\pm1\). Isso justifica a órbita de sinal usada na etapa 548 e sustenta o resultado de não isomorfismo para o par \((3,-1)\), \((3,2)\) em \(\Delta=9\).

## Próxima etapa

Auditar a classificação das ações induzidas em toda a família hiperbólica e testar se a condição de mesma órbita de sinal é suficiente para construir isomorfismos dos grupos totais, ou se existem invariantes adicionais da extensão.

## Homologação

CI aprovada nas execuções `49620426985` e `49620418586`; job `verify` concluído com `success` em ambas.
