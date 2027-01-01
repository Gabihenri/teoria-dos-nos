# AH.7.882 — Ponte PL para os diagramas extremos da forma normal

**Data:** 01/01/2027  
**Estado:** homologada no escopo declarado; CI `53216484984` concluída com sucesso.  
**Pré-requisito:** AH.858 reexecutada dentro da própria CI.

## Objetivo

Construir uma ponte tridimensional entre cada painel do SVG TN-V-008 e o diagrama extremo correspondente da forma normal do Capítulo 33, sem contradizer a obstrução planar global da AH.861. A ideia é permitir homeomorfismos diferentes em alturas diferentes: um para cada fio, com suportes em faixas verticais disjuntas.

## Disco comum e mapa PL

O verificador `verificadores/tn_v_008_normal_form_endpoint_bridge.py` usa o disco comum de AH.833, um polígono de 18 vértices. Constrói um polígono-alvo retangular com 18 vértices de fronteira, incluindo os seis extremos marcados e subdivisões colineares distribuídas nos arcos de fronteira correspondentes. Um leque com centro na origem triangula ambos os discos.

Os 18 determinantes de cada leque têm o mesmo sinal e são não nulos; as 18 razões de determinantes afins são positivas. Portanto, os triângulos definem um único homeomorfismo PL, preservador de orientação. Os seis extremos `L_A`, `L_B`, `L_C`, `R_A`, `R_B`, `R_C` são levados exatamente aos seis pontos marcados do disco comum.

## Diagramas-alvo e verificação

Para Before, o alvo é o representante PL da forma normal em `t=+1/4`; para After, em `t=-1/4`. Os três arcos-alvo são construídos com os pontos de cruzamento algébricos exatos envolvendo `sqrt(2)` e `sqrt(5)`. Cada par tem exatamente um ponto de cruzamento projetado, e os pontos correspondem a AB, AC e BC. O mapeamento por leque subdivide cada segmento nos raios da triangulação antes de aplicar a transformação afim em cada triângulo.

Na CI `53216484984` (success), foram confirmados:
- 18 triângulos de leque não degenerados e razões de determinantes positivas;
- correspondência exata dos seis extremos marcados;
- um cruzamento projetado único por par AB, AC e BC em cada diagrama-alvo;
- caminhos-alvo inteiramente no interior do disco, exceto os extremos de fronteira;
- caminhos-alvo transportados ao disco comum com os mesmos extremos individuais dos caminhos SVG;
- ordem dos cruzamentos nos três fios concordante em Before e After com a forma normal correspondente.

A simplicidade dos arcos SVG de origem é sustentada pelos certificados AH.851/AH.853/AH.858 reexecutados na mesma CI. Os arcos-alvo são simples porque são gráficos PL com coordenada x estritamente crescente; o homeomorfismo PL do disco preserva essa propriedade.

## Ponte tridimensional por faixas de altura

Para cada fio separadamente, o arco SVG transportado e o arco-alvo são arcos PL próprios no mesmo disco, com os mesmos dois extremos marcados. Pelo teorema PL de isotopia de arcos em um disco, existe uma isotopia do disco, fixa ponto a ponto na fronteira, que leva um arco ao outro.

Os três fios são levantados a alturas constantes distintas. Escolhendo uma faixa de alturas disjunta em torno de cada nível, cada isotopia de disco pode ser estendida à 3D com um parâmetro de ativação que vale 1 no nível do fio e 0 fora da faixa. As três extensões têm suportes disjuntos e podem ser compostas. Obtém-se, assim, uma isotopia ambiente do tangle que fixa a fronteira do cilindro e os seis extremos marcados.

Essa construção é genuinamente tridimensional: os homeomorfismos do disco variam com a altura. Não existe uma única aplicação planar comum levando simultaneamente os três traços; a obstrução AH.861 permanece válida.

## Relação com o Capítulo 33 e limites

A ponte identifica, por isotopia ambiente relativa à fronteira, cada painel SVG com o representante PL dos dados extremos da forma normal correspondente. Ela não é uma conjugação ponto a ponto entre as parametrizações e não transporta simultaneamente os três fios por um único mapa do disco. A forma normal analítica corrigida de AH.867 e seu movimento com extremos fixos continuam sendo uma construção separada; a identificação com as poligonais-alvo é por equivalência de arcos, não por igualdade geométrica.

A AH.882 não classifica o filme intermediário de projeção do SVG nem substitui a prova direta de isotopia da candidata PL AH.858/AH.881. Também não altera o estado de AH.854, não amplia o escopo de AH.855–856 e não resolve `Wh(C15)`.

## Rastreabilidade

- Verificador: `verificadores/tn_v_008_normal_form_endpoint_bridge.py`.
- Workflow: `.github/workflows/tn-v-008-normal-form-endpoint-bridge.yml`.
- CI: `53216484984` — success.

**Conclusão:** cada diagrama extremo SVG admite uma identificação tridimensional, por isotopia ambiente relativa à fronteira do cilindro, com o representante PL correspondente da forma normal, usando isotopias de disco independentes em três faixas de altura disjuntas. A obstrução planar da AH.861 não é contornada indevidamente: ela é evitada pela dependência da transformação em `z`.