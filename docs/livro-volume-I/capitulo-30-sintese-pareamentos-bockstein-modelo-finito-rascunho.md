# Capítulo 30 — Síntese de pareamentos, Bockstein e modelo geométrico finito (rascunho)

**Estado editorial:** síntese de trabalho para revisão matemática; não liberada para submissão.  
**Cobertura:** seções 30.135–30.175 do arquivo técnico.  
**Regra de leitura:** diferenciar resultados homologados, deduções dimensionais, verificações ainda pendentes e modelos finitos que não certificam uma decomposição celular global.

## 1. Pareamento global e geração homológica (AH.568)

A AH.568 constrói cociclos globais a partir da classificação de extensões centrais por \(C_2\) e os avalia em cadeias bar. As famílias iniciais de ciclos de comutadores e Tor não bastavam para M1; foram acrescentados ciclos mistos
\[
[s\mid t^u]-[t^u\mid s],\qquad Hu=u,
\]
que são ciclos porque os elementos correspondentes comutam. O pareamento com a base de \(H^2\) tem postos 6, 4 e 4, iguais às dimensões esperadas de \(H^2(M_i;\mathbb F_2)\). No escopo da construção, isso certifica a geração de \(H_2(M_i;\mathbb F_2)\) pelas famílias utilizadas.

A correção da rede-norma em AH.471 é essencial: o denominador correto é \((1+H^T)\mathbb Z^4\), não \((1+H^T)(\mathbb Z^4)^{C_2}\). As projeções livres do produto integral são, portanto, \((1,6),(-2,6),(2,-6)\) para M1, M2 e M3. A redução do produto dos geradores integrais de \(H^1\) é \([b_3]+[b_1]\) em M1 e zero em M2/M3; as avaliações nas cadeias de Tor recuperam as componentes torsionais anteriormente registradas.

## 2. Produto cup completo em coeficientes \(\mathbb F_2\) (AH.569)

A AH.569 avalia todos os produtos cup nas famílias bar cuja geração foi estabelecida em AH.568. Para as bases explicitamente escolhidas, os postos das imagens de
\[
H^1(M_i;\mathbb F_2)\otimes H^1(M_i;\mathbb F_2)
\longrightarrow H^2(M_i;\mathbb F_2)
\]
são 6, 2 e 2. Assim, o mapa é sobrejetivo em M1; em M2/M3, sua imagem é o subespaço de dimensão dois descrito pelas classes \([b_3]\) e \([c_{03}]\). As tabelas são relativas às bases declaradas e não definem uma base canônica nem autorizam transportar coordenadas sem especificar a mudança de base.

## 3. Forma de interseção e pareamento de ligação (AH.570–571)

A AH.570 usa spin e a fórmula de Wu para mostrar que a forma integral livre é par. Com a unimodularidade e a base já construída, a forma é isométrica à forma hiperbólica
\[
U=\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
nos três modelos. Isso não determina o anel cohomológico integral completo nem os pareamentos de ligação torsionais.

A AH.571 formula o pareamento perfeito
\[
\operatorname{Tor}H^2(M_i;\mathbb Z)\times
\operatorname{Tor}H^3(M_i;\mathbb Z)\to\mathbb Q/\mathbb Z.
\]
O tipo abstrato é identidade de ordem dois em M1 e de ordem um em M2/M3, após multiplicação por dois e escolhas independentes de bases. Permanecem sem construção explícita os cociclos que dão uma base dual em \(H^3\) e a matriz do pareamento em bases geométricas fixadas. **A CI de AH.571 está pendente; não a tratar como homologada.** O pareamento de ligação não é a torção de Whitehead.

## 4. Bockstein em grau dois e \(Sq^1\) (AH.572–577)

A AH.572 constrói cociclos integrais de grau três que representam Bocksteins de cociclos de grau dois módulo dois. A existência de representantes explícitos não identifica, por si, quais combinações são independentes ou não nulas em \(H^3(M_i;\mathbb Z)\).

A sequência exata de coeficientes determina os postos de \(\beta_2\): 2, 1 e 1, com dimensões de núcleo 4, 3 e 3, respectivamente. Como \(\rho_2\beta_2=Sq^1\), os mesmos postos e dimensões valem para \(Sq^1\). Isso é uma conclusão dimensional; não fornece a matriz de \(Sq^1\) na base AH.567, nem coordenadas explícitas do núcleo e da imagem. As AH.576–577 registram corretamente que os dados atuais não incluem uma base de \(H_3(M_i;\mathbb F_2)\) nem comparação de cadeias em grau três suficiente para calcular tais coordenadas.

**Estado de homologação:** AH.571–577 aparecem com CI pendente no arquivo técnico. As conclusões dimensionais deduzidas de UCT e da sequência exata devem ser distinguidas dos cálculos de coordenadas ainda não realizados. Não preencher lacunas com entradas conjecturais.

## 5. Modelo finito equivariante e arranjo periódico (AH.578–586)

As AH.578–581 iniciam a construção de um modelo finito para a ação afim no toro: grade racional invariante, arranjo periódico de hiperplanos e enumeração de vértices exatos. As contagens de vértices — 192, 96 e 128 nos três modelos — dizem respeito ao 0-esqueleto enumerado. Não fornecem, sozinhas, um complexo simplicial/celular nem matrizes de fronteira.

As AH.582–586 acrescentam segmentos, quociente toroidal de extremos e relações de incidência. A distinção entre vértices genuínos e cortes artificiais na fronteira do cubo fundamental é necessária: identificar extremos módulo \(\mathbb Z^4\) não transforma automaticamente cada pedaço levantado em uma aresta maximal no toro. Laços devem preservar as duas posições de incidência.

## 6. Germes, suportes e intervalos (AH.587–606)

As etapas seguintes estudam germes tangentes, alinhamento por translações inteiras, suportes afins, equivalência de suportes, uniões de intervalos e invariância sob a involução afim. As verificações incluem independência da ordem de enumeração, da escolha da âncora, de translações inteiras e da reversão de orientação.

É indispensável distinguir:
- suporte de reta levantada;
- segmento não orientado com extremos e deslocamento toroidal;
- componente conexa da união finita de intervalos;
- aresta maximal de uma decomposição celular global.

As verificações finitas de AH.594–606 podem demonstrar invariâncias dentro da família enumerada, mas não provam a completude global do 1-esqueleto toroidal, a maximalidade das arestas ou uma estrutura CW. A equivalência de suportes não deve colapsar arcos com diferentes voltas no toro.

## 7. Incidência e adjacência de fronteira (AH.607–608)

As AH.607–608 registram incidências de segmentos e candidatos a adjacência colinear após colagem da fronteira do cubo. A ação afim também é acompanhada nos slots de incidência, incluindo a permutação induzida pela orientação.

O termo **candidato** é deliberado: a relação não certifica concatenação maximal nem completude CW. O arquivo técnico marca essas CI como pendentes. Não converter a invariância da relação finita em teorema sobre o complexo global.

## 8. Quadro de status e limites

**Resultados homologados no escopo declarado:**
- AH.568: pareamento global e geração homológica nas famílias de ciclos construídas;
- AH.569: tabela cup completa para as bases concretas escolhidas;
- AH.570: forma de interseção livre hiperbólica nos três modelos.

**Resultados dimensionais, sem coordenadas completas:**
- AH.573–575: postos e dimensões de núcleo de Bockstein/\(Sq^1\), deduzidos da sequência exata e dos grupos integrais;
- AH.572: construção de representantes cociclos, sem identificação completa das classes em \(H^3\).

**Verificações pendentes e escopo finito:**
- AH.571–577: CI pendente para as auditorias registradas; coordenadas explícitas do pareamento e de \(Sq^1\) continuam ausentes;
- AH.578–608: construção de modelo finito e verificações de arranjo, segmentos, suportes e incidências; não há certificado de complexo CW global.

Nenhum resultado desta faixa identifica a colagem geométrica original C15 com os modelos \(M_i\), nem determina a torção de Whitehead dessa colagem. A questão \(\operatorname{Wh}(C_{15})\) para a colagem original permanece em aberto.

## 9. Rastreabilidade e decisão editorial

A fonte técnica é o Capítulo 30, seções 30.135–30.175, com os diários e verificadores AH.568–608. As CI devem ser consultadas individualmente; o estado “pendente” no arquivo não pode ser substituído por uma inferência baseada em testes posteriores ou em commits.

**Decisão editorial:** síntese de leitura para revisão matemática especializada. Não liberada para submissão.
