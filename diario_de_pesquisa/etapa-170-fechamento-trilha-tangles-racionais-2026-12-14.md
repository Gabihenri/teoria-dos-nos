# Etapa 170 — Fechamento documental da trilha dos tangles racionais — 14/12/2026

## 1. Escopo desta etapa

Esta etapa encerra documentalmente a trilha de investigação que culminou na análise do tangle racional de slope \(2/5\), sua dupla cobertura toroidal, as simetrias consideradas e a comparação das convenções de fechamento de Purcell e Morimoto–Sakuma–Yokota (MSY).

"Encerramento" significa que o conjunto atual de questões, resultados, correções e lacunas foi consolidado e que a trilha deixa de ser a frente ativa de trabalho. Não significa que todas as questões matemáticas foram resolvidas. A correspondência marcada entre os charts de Purcell e MSY permanece uma questão aberta e poderá ser retomada apenas se surgir uma fonte ou construção explícita que a determine.

## 2. Resultados que permanecem registrados

### 2.1 Construções e modelos

- O tangle racional de slope \(2/5\) é representado na convenção de Purcell pela fração contínua \([0,2,2]\).
- A construção de Purcell determina os quatro endpoints e os emparelhamentos horizontais e verticais usados na definição dos fechamentos.
- O double cover branched sobre quatro pontos da esfera é o toro; os quatro pontos marcados levantam-se aos pontos de 2-torsão. A leitura de inclinações deve respeitar a convenção de base e orientação declarada na fonte.
- Os registros das etapas 161–168 examinam, em níveis sucessivos, a apresentação 2-bridge, o quociente, a meia-volta vertical, os emparelhamentos de fronteira, a ação em homologia e a identificação dos charts.

Esses itens são registros de construções e leituras de fontes; cada afirmação técnica deve ser consultada em sua etapa de origem antes de ser reutilizada fora deste contexto.

### 2.2 Fechamento padrão na convenção de Purcell

Com os rótulos \(NW,NE,SW,SE\), use:
\[
P_h=\{\{NW,NE\},\{SW,SE\}\},\qquad
P_v=\{\{NW,SW\},\{NE,SE\}\}.
\]
Na convenção registrada na Etapa 169, o tangle \(2/5=[0,2,2]\) tem conectividade \(P_h\); o fechamento denominador acrescenta \(P_v\). A união dos dois emparelhamentos é um único ciclo, e o fechamento padrão é o nó de dois pontes \(S(5,2)\), identificado com o figure-eight \(4_1\):
\[
\operatorname{denom}(T(2/5))\cong S(5,2)\cong 4_1.
\]

A conclusão acima é específica à convenção e ao chart de Purcell descritos na Etapa 169. Não se deve transferi-la para um chart de outra fonte sem identificar o mapa de fronteira e o fechamento correspondente.

## 3. Correções e limites incorporados

A Etapa 169 corrige expressamente uma inferência da Etapa 168. A preservação da orientação da esfera, por si só, não força a permutação induzida nos quatro pontos marcados a ser par. Portanto, não se pode concluir apenas desse dado que \(P_v\) não possa ser trocado por \(P_d\).

O fato de uma involução trocar os endpoints dentro de cada par de \(P_h\) não determina, sem dados adicionais, qual emparelhamento cruzado corresponde ao fechamento adotado em outro chart.

## 4. Questões que ficam abertas

1. **Identificação marcada Purcell–MSY:** construir ou localizar uma identificação explícita dos quatro endpoints, compatível com as convenções de slope, orientação, rotação e fechamento em ambas as fontes.
2. **Transporte do fechamento:** demonstrar, sob essa identificação, qual emparelhamento de Purcell corresponde exatamente ao fechamento usado na apresentação de MSY.
3. **Auditoria das figuras e modelos quocientes:** qualquer identificação individual entre os modelos \(I_1\), a curva \(\theta\), o eixo e o quociente deve permanecer condicional enquanto faltarem os mapas marcados e as colagens compatíveis.
4. **Dependência de convenções:** ao comparar frações, slopes ou notações de Schubert, explicitar se a fonte usa \(p/q\), \(q/p\), inversão, reflexão ou troca de numerador e denominador.

Nenhuma dessas lacunas deve ser preenchida por semelhança visual, coincidência de fração ou igualdade do tipo de nó.

## 5. Classificação final da trilha

| Item | Estado | Alcance |
|---|---|---|
| Convenção de Purcell para \(0,\infty\), \(P_h,P_v\) e fechamentos | Registrado | Definições da fonte, Etapa 169 |
| Conectividade de \(T(2/5)\) no chart de Purcell | Registrado | Cálculo combinatório da fração contínua |
| Tipo de nó do fechamento denominador | Identificado | \(S(5,2)\cong4_1\), na convenção fixada |
| Compatibilidade do slope \(2/5\) com a notação MSY | Compatível | Não determina mapa marcado de endpoints |
| Identificação marcada dos quatro endpoints Purcell–MSY | Em aberto | Exige mapa explícito |
| Correspondência exata dos fechamentos entre os charts | Em aberto | Depende da identificação marcada |
| Inferência \(V_4\) baseada apenas na orientação | Corrigida | Não é válida sem hipótese adicional de paridade |

## 6. Bibliografia de referência — ainda preliminar

- J. S. Purcell, *Hyperbolic Knot Theory*, especialmente §0.2 e §10.1, incluindo as definições de fechamentos de tangles racionais. https://users.monash.edu/~jpurcell/book/HypKnotTheory.pdf
- K. Morimoto, M. Sakuma e Y. Yokota, “Identifying tunnel number one knots”, *Journal of the Mathematical Society of Japan* 48 (1996), 667–688. https://doi.org/10.2969/jmsj/04840667
- D. McCoy, *Alternating Surgeries*, PhD thesis, University of Glasgow, 2016. https://theses.gla.ac.uk/7396/
- *The Khovanov Homology of Rational Tangles*, seção e exemplo citados na Etapa 169. https://openresearch-repository.anu.edu.au/bitstreams/2d31141c-04b8-4b4b-99d3-14f9834d3eae/download

A lista é preliminar, não exaustiva e não constitui auditoria bibliográfica completa. Antes de qualquer alegação de originalidade ou prioridade, será necessária busca sistemática adicional.

## 7. Transição para a próxima trilha

A próxima trilha será introdutória e estrutural, sem pressupor que as questões marcadas acima estejam resolvidas:

1. diagramas de nós e enlaces;
2. equivalência por isotopia ambiente e movimentos de Reidemeister;
3. nó trivial e reconhecimento diagramático;
4. enlace de Hopf;
5. polinômio de Alexander;
6. polinômio de Jones.

A ordem deverá ser mantida: primeiro diagramas e equivalência, depois exemplos e, por fim, invariantes. Cada definição e cálculo terá convenções explícitas e será verificado antes de ser classificado como resultado.

## 8. Declaração de estado

A trilha atual dos tangles racionais está **fechada como trilha de trabalho**, com as lacunas acima preservadas como abertas. O estudo geral de teoria dos nós continua em andamento. Este fechamento não contém alegação de originalidade, prioridade ou descoberta inédita. A bibliografia permanece preliminar.

