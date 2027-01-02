# Auditoria e síntese editorial LaTeX — Capítulo 34

Data: 02/01/2027  
Fonte real: `docs/pesquisa/34-correspondencia-svg-modelo-reidemeister-III.md`  
Blob SHA: `395d00458da9d32b64eaa23557b5c45363c42064`.

## Escopo da conversão

Foi criada síntese editorial para o Volume I, não conversão integral do dossiê técnico AH.830–AH.886. A síntese preserva a separação entre auditoria combinatória, mapas PL de discos, resultados negativos de construções específicas e isotopia ambiente espacial.

## Auditoria dos dados SVG

Os seis caminhos foram identificados por seus IDs reais. As interseções racionais do painel Before são AB=(230,250), AC=(450,250) e BC=(22800/67,20760/67). No After, nas coordenadas originais, AB=(1250,370), AC=(1030,370), BC=(76360/67,20780/67). O valor BC After corrige a coordenada anterior que não correspondia aos segmentos publicados. O cruzamento AC Before coincide com vértice e deve ser deduplicado como um único ponto geométrico.

As ordens ao longo dos fios invertem-se: A AB→AC / AC→AB; B AB→BC / BC→AB; C BC→AC / AC→BC. A hierarquia over/under é A>B>C nos dois painéis.

## Auditoria lógica das etapas

- AH.830: os extremos não são alinháveis por uma única transformação afim.
- AH.831–833: mapas PL de fronteira/colares e transporte exato para disco-modelo comum; não são, por si, isotopia.
- AH.834–842: candidata linear e análise semialgébrica. Raízes de determinantes são eventos candidatos, não necessariamente cruzamentos de segmentos finitos; amostras racionais não substituem classificação dos instantes algébricos.
- AH.873–875: mapas de discos marcados e transição de cartas.
- AH.876: resultado negativo para o leque específico de seis extremos; não generalizar a falha.
- AH.878–880: grafos planares e obstruções às equivalências marcadas testadas. Não são obstruções à isotopia ambiente 3D.
- AH.881: separação espacial uniforme e isotopia da candidata PL relativa aos seis extremos, com extensão ambiente pelo teorema PL.
- AH.882–883: ponte ambiental entre os painéis SVG e representantes da forma normal, via isotopias de arcos e faixas de altura disjuntas.
- AH.884: interpolação explícita por gráficos PL→curva analítica; os arcos intermediários em geral não são PL.
- AH.886: 108 instantes algébricos, 217 células abertas e um cruzamento geométrico por par em cada célula; cinco contatos mediados por vértices. Escopo limitado à contagem projetada.

## Classificação epistemológica

- **Demonstrado:** isotopia ambiente do modelo normal-form; isotopia da candidata PL relativa aos seis extremos sob AH.881; composição ambiental dos representantes SVG/forma normal sob AH.882–884 e hipóteses citadas.
- **Verificado computacionalmente:** coordenadas racionais, ordem, sinais, alturas, mapas PL, eventos e censo AH.886.
- **Condicional/escopo de construção:** os resultados de extensão ambiente dependem das hipóteses dos teoremas PL de isotopia/extensão de arcos e das construções específicas registradas.
- **Negativo específico:** falha do leque AH.876 e inexistência das equivalências marcadas testadas AH.879–880.
- **Em aberto/não certificado:** conjugação ponto a ponto, homeomorfismo planar simultâneo dos três fios, coerência over/under em todos os instantes críticos apenas a partir de AH.886. AH.854 permanece não homologada.

## Integração

Criado `latex/volume-I/chapters/ch34-svg-geometric-correspondence-reidemeister-iii.tex`, integrado ao `main.tex` após o Capítulo 33. Índice mestre atualizado com entrada do Capítulo 34.

## Ressalvas globais

AH.854 não homologada. AH.886 homologada apenas para o censo de cruzamentos geométricos projetados no escopo registrado, não como substituto de AH.854. A colagem geométrica original C15 e sua torção em (Wh(C_{15})) permanecem em aberto. O livro segue em trabalho editorial, não liberado para submissão.
