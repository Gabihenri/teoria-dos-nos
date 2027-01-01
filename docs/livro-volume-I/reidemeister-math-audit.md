# Auditoria matemática dos diagramas de Reidemeister — Volume I

**Escopo:** TN-V-006, TN-V-007 e TN-V-008.  
**Estado:** auditoria geométrica preliminar registrada e reproduzida em CI; aprovação editorial independente ainda pendente.

## 1. Reidemeister I — TN-V-006 e TN-V-009

A revisão direta apontada pelo autor identificou um defeito visual importante na versão publicada anteriormente: o traço do painel After parecia dividido em três segmentos, e a lacuna do subpassante era excessiva. O SVG foi reestruturado com identificadores semânticos para o arco imerso completo, a lacuna e o redesenho do sobrepassante.

- O arco imerso é um único elemento SVG com um único comando inicial M e caminho contínuo até a extremidade verdadeira (1095,330).
- O ponto duplo (915,270) aparece duas vezes na parametrização do arco: a primeira passagem pertence ao sobrepassante; a segunda, ao subpassante.
- O sobrepassante é redesenhado como um traço contínuo desde a aproximação inferior esquerda, atravessando o ponto duplo, até o laço superior.
- A lacuna branca foi reduzida para o segmento M910 265 L920 275, largura 9, centrado no cruzamento; ela interrompe somente o subpassante.
- A seta de orientação permanece no caminho completo, na extremidade direita real.
- As tangentes locais declaradas são (120,-75) e (60,60), com determinante 11700, não nulo.

A variante espelhada TN-V-009 foi criada por reflexão no eixo horizontal. A reflexão troca o sinal do determinante para −11700, mantendo o cruzamento transversal, a conectividade e a relação de sobre/baixo. As legendas e textos alternativos PT/EN foram reunidos em reidemeister-I-captions-pt-en.md.

**Limite:** as asserções verificam a estrutura SVG, o caminho contínuo, a repetição única do ponto duplo, a largura/localização da lacuna e a ponte do sobrepassante. A prova global de que a curva não tem outras autointerseções requer uma análise geométrica completa do caminho; a CI não deve ser interpretada como prova de isotopia ambiente.

## 2. Reidemeister II — TN-V-007

O ramo horizontal é o sobrepassante nos dois cruzamentos. O ramo inferior é um caminho de Bézier com quatro segmentos cúbicos; o verificador agora extrai esses segmentos diretamente do elemento SVG `rii-underpassing-arc`, em vez de usar somente coordenadas duplicadas no código.

- Cruzamento esquerdo: ponto (900,300), parâmetro t=1/2 no primeiro arco cúbico; tangente do subpassante igual a (60,270).
- Cruzamento direito: ponto (1242.5,300), parâmetro t=1/2 no segundo arco cúbico; tangente do subpassante igual a (75,-270).
- Tangente do sobrepassante: (1,0) nos dois pontos.

Os determinantes orientados são +270 e −270, portanto os sinais são opostos para a convenção de orientação indicada. Uma tentativa de recálculo posterior alterou incorretamente as coordenadas; a avaliação correta dos pontos médios de Bézier confirma os valores originais (900 e 1242,5), agora testados explicitamente pelo verificador. Os dois cruzamentos são transversais. As lacunas foram corrigidas para ficarem exatamente centradas nos dois pontos e alinhadas às tangentes dos subpassantes: segmento (898,291)–(902,309) no cruzamento esquerdo e (1240,309)–(1245,291) no direito. O arco horizontal permanece contínuo por cima.

O autor confirmou visualmente no site público que a correção de layout deixou o rótulo Before livre e separou os extremos direitos.

## 3. Reidemeister III — TN-V-008

A auditoria computacional agora extrai os caminhos A, B e C diretamente dos elementos SVG identificados por IDs semânticos. As lacunas são lidas dos elementos correspondentes e testadas contra os cruzamentos calculados; os subcaminhos separados pelo branco são concatenados na ordem indicada para recuperar o traço subjacente. As coordenadas abaixo são as interseções calculadas dessas poligonais, não pontos arredondados escolhidos a priori. As interseções calculadas são:

| Estado | Par | Ponto aproximado |
|---|---|---:|
| Before | A-B | (230,250) |
| Before | B-C | (340.299,309.851) |
| Before | A-C | (450,250) |
| After | A-C | (1030,370) |
| After | B-C | (1139.213,309.882) |
| After | A-B | (1250,370) |

Em cada estado, cada par de ramos tem exatamente uma interseção transversal. A ordem dos cruzamentos ao longo de cada ramo é invertida:
- Before: A vê B,C; B vê A,C; C vê B,A.
- After: A vê C,B; B vê C,A; C vê A,B.

A ordem espacial de alturas é mantida como A acima de B acima de C. As lacunas estão nos ramos subpassantes. O ponto triplo é somente o evento da projeção crítica intermediária, não uma interseção dos três ramos no enlace em R³.

## 4. Verificação automatizada

O script `verificadores/reidemeister_diagram_geometry.py` lê os SVGs com parser XML. Para RI, testa caminho único, cruzamento amostrado e variante espelhada; para RII, calcula interseções e tangentes dos segmentos Bézier reais e confere alinhamento das lacunas; para RIII, extrai os seis caminhos de ramos, calcula as três interseções em cada painel, verifica as lacunas subpassantes e a reversão da ordem. CI editorial **53177875871** aprovou todas as asserções. A execução CI é reproduzível e não substitui a demonstração topológica completa.

## 5. Conclusão editorial

- RI: caminho contínuo, um único autocruzamento no modelo amostrado, transversalidade local e reflexão com sinal oposto; revisão independente ainda pendente.
- RII: interseções extraídas do SVG, sinais opostos e lacunas tangentes centralizadas; revisão independente ainda pendente.
- RIII: cada par cruza uma vez em cada painel; lacunas cobrem os três ramos inferiores apropriados e a ordem dos cruzamentos se inverte ao longo de cada ramo; a ordem de altura A>B>C é codificada pela informação de sobre/baixo. Revisão independente ainda pendente.

Nenhum dos três diagramas está liberado para submissão apenas com base nestas verificações. A aprovação final depende de revisão matemática independente e da conferência dos arquivos de produção PDF/EPS.
