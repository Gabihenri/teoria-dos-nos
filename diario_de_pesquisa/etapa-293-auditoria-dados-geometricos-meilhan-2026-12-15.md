# Etapa 293 — Auditoria dos dados geométricos disponíveis no diagrama de Meilhan — 15/12/2026

## Pergunta

A transcrição atual do Exemplo 3.6 de Meilhan determina computacionalmente a rotação local em cada um dos seis cruzamentos, ou ainda depende da calibração introduzida na Etapa 291?

## Fonte primária

A figura está no Exemplo 3.6, página impressa 4, de J.-B. Meilhan, Linking number and Milnor invariants, arXiv:1812.03319. A nota 2 declara a convenção usual para o pequeno laço meridiano desenhado sob um arco: ponto-base no lado do leitor, descida ao plano de projeção, enlace positivo do arco e retorno. A fonte fornece a apresentação de Wirtinger, a figura orientada e a convenção do meridiano positivo.

## Auditoria dos dados já transcritos

A base computacional contém seis cruzamentos e suas incidências superior/inferior; os ciclos orientados over/under por componente; e o vetor algébrico de expoentes de conjugação (+1,+1,+1,-1,-1,-1). Ela ainda não contém seis ordens cíclicas locais independentemente transcritas a partir da geometria da figura, nem vetores tangentes orientados medidos na imagem. Portanto, a correspondência entre expoente e bit de rotação permanece a calibração explícita da Etapa 291, e não uma consequência computacional dos dados de incidência.

## Enumeração

O verificador scripts/borromean_meilhan_geometry_data_audit.py reutiliza as palavras de Gauss e a construção de darts já auditadas. Enumera os 2^6=64 sistemas de rotação locais. Exatamente dois produzem uma superfície esférica: máscaras 7 e 56. Cada um tem oito faces triangulares e característica de Euler V-E+F=6-12+8=2. São os dois sistemas espelhados já encontrados na Etapa 289.

Sob a calibração anterior, o vetor de expoentes corresponde à máscara 7; sob a calibração global oposta, corresponde à máscara 56. A enumeração não seleciona uma delas.

## Correção de escopo da Etapa 292

A auditoria revelou que o script anterior testava a consistência de uma fórmula candidata, não derivava a regra 3-dimensional de Wirtinger. Corrigimos o script, certificado e diário da Etapa 292 para dizer explicitamente que o cálculo dos quatro raios determina a ordem cíclica planar, enquanto a associação dessa ordem ao expoente de conjugação continua sendo uma calibração declarada.

## Classificação

**Verificado:** a transcrição atual determina o grafo 4-valente e admite exatamente dois sistemas de rotação esféricos, máscaras 7 e 56.

**Condicional:** a escolha da máscara 7 depende da calibração epsilon=+1 para bit 1.

**Não afirmado:** que a figura publicada seja intrinsecamente ambígua; não realizamos digitalização de pixels nem extração independente dos seis tangentes.

**Em aberto:** derivação 3-dimensional do sinal de conjugação a partir do laço meridiano positivo; transcrição documentada das seis ordens cíclicas da figura; sinais de writhe; correspondência da knot-strand cusp com algum m_i.

## Próxima etapa

Construir um modelo local em S^3 (ou em uma bola orientada em R^3) com o ramo superior e inferior explicitamente parametrizados. Construir o meridiano positivo baseado no lado do leitor e calcular a palavra obtida ao transportar o ponto-base através do cruzamento. A meta é derivar, sem circularidade, qual ordem cíclica corresponde a cada conjugação de Wirtinger.


## Resolução posterior — Etapa 294

A ambiguidade da transcrição de incidências foi resolvida no nível da convenção local: a derivação 3D da Etapa 294 mostra que bit 1 corresponde a expoente de conjugação -1 para meridianos positivos baseados no colar superior. Assim, o vetor de Meilhan seleciona máscara 56 sob a orientação do plano voltada ao leitor. A enumeração da Etapa 293 permanece correta; sua conclusão sobre insuficiência dizia respeito apenas aos dados combinatórios então codificados, sem a regra local 3D.
