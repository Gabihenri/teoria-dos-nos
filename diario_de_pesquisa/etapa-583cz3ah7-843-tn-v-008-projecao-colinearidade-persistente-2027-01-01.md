# AH.7.843 — partição por projeção dos pares persistentemente colineares

**Data:** 01/01/2027  
**Escopo:** TN-V-008, Teoria dos Nós.  
**Estado:** verificador e CI criados; execução pendente.

## Objetivo

Analisar pares de segmentos para os quais os quatro polinômios de orientação são identicamente nulos. Nessa situação, os segmentos permanecem colineares em suas retas-suporte durante toda a interpolação, e a lista discreta de raízes não é suficiente.

## Método

O verificador escolhe uma coordenada de projeção na qual a direção do primeiro segmento não seja identicamente nula. Constrói as quatro coordenadas projetadas dos extremos como polinômios afins racionais, isola as raízes das diferenças entre pares de extremos e particiona o intervalo temporal em células. Em cada célula escolhe uma amostra racional e compara exatamente os intervalos projetados, classificando sobreposição, toque ou separação.

## Limites

A análise é feita por células abertas com amostras racionais; os próprios instantes algébricos de transição exigem classificação adicional. A escolha de projeção degenerada e segmentos que colapsam devem ser tratados explicitamente. O resultado não prova exaustividade de todos os eventos, nem isotopia ambiente ou preservação de alturas.

## Próxima etapa

AH.844: classificar os próprios instantes algébricos de transição e tratar colapsos de segmentos e escolhas alternativas de projeção, para fechar os casos de fronteira da análise unidimensional.


## Contexto após AH.842

A CI AH.842 (`53193236660`) foi aprovada e encontrou zero pares com polinômios de orientação identicamente nulos. Assim, para os dados atuais, o laço de análise por projeção da AH.843 é vazio: a etapa funciona como verificação de contingência e não produz células de projeção. A CI AH.843 (`53193372882`) permanece em execução; até sua conclusão, o verificador não é homologado. A ausência de candidatos é relativa à parametrização e ao conjunto de segmentos examinados, não uma prova global de ausência de colinearidade em qualquer isotopia.


## Resultado homologado da CI — 01/01/2027

Run `53193372882`: **success**. O log registra zero pares persistentemente colineares, zero pares analisados por projeção, zero projeções degeneradas e zero células racionais. A execução confirma que o ramo de contingência não é acionado para a parametrização atual, em concordância com AH.842. Não constitui evidência de isotopia nem prova global de inexistência de colinearidade fora do inventário analisado.
