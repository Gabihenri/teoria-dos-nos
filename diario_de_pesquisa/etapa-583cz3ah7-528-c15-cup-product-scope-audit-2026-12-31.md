# Etapa 583-CZ.3-AH.7.528-C15 — escopo e limite da família de produtos cup

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7528_c15_cup_product_scope_audit.py`  
**Workflow:** [AH.7.528-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53056500785)

## 1. Pergunta

A etapa anterior encontrou postos 5, 2 e 2 para a matriz que avalia produtos cup de caracteres sobre os ciclos bar registrados. Aqui auditamos a família inteira de produtos ordenados formada pela base de caracteres armazenada, verificando a identidade de cociclo e reproduzindo os postos.

## 2. Verificação

Para caracteres \(\alpha,\beta:G\to\mathbb F_2\), definimos
\[
c_{\alpha,\beta}(g,h)=\alpha(g)\beta(h).
\]
A identidade de cociclo decorre da homomorfia dos caracteres:
\[
\delta c(g,h,k)=
\alpha(h)\beta(k)-\alpha(gh)\beta(k)
+\alpha(g)\beta(hk)-\alpha(g)\beta(h)=0.
\]
O verificador percorre todos os pares ordenados da base de caracteres e verifica essa identidade em uma amostra determinística de elementos na forma normal. A prova geral, porém, é a identidade algébrica acima, válida para todos os elementos.

Também reproduz a matriz de avaliações sobre os ciclos registrados e calcula seu posto sobre \(\mathbb F_2\).

## 3. Resultado

- M1: posto 5, dimensão UCT de \(H^2\) igual a 6; diferença numérica 1.
- M2: posto 2, dimensão UCT igual a 4; diferença numérica 2.
- M3: posto 2, dimensão UCT igual a 4; diferença numérica 2.

## 4. Limite lógico

A diferença entre o posto da matriz de avaliações e a dimensão UCT não prova que faltem exatamente 1, 2 e 2 classes na cohomologia. A matriz combina uma família restrita de cociclos com um conjunto de ciclos cuja suficiência homológica ainda não foi demonstrada. O resultado é uma limitação da família testada e do pareamento usado, não um cálculo da dimensão de sua imagem em \(H^2\) completa.

A etapa também não constrói classes de extensões centrais novas. Para isso, será necessário formular e resolver as condições de levantamento das relações da apresentação para um grupo central, ou trabalhar com uma resolução livre/bar completa e identificar cociclos não cohomólogos aos produtos de caracteres.

## 5. Classificação

**Verificado:** identidade de cociclo para a família cup considerada, postos 5/2/2 da matriz de avaliações e diferenças numéricas em relação às dimensões UCT.

**Não demonstrado:** completude dos ciclos, geração do termo Hom, existência de cociclos adicionais independentes, classificação de extensões centrais ou determinação da classe de Whitehead.

## 6. Próximo passo

Formalizar a apresentação de \(\Gamma\) com geradores e relações, construir a matriz de levantamento central de cada relação e calcular o espaço de parâmetros que satisfaz as condições de consistência. Só depois de provar que esses parâmetros definem 2-cociclos globais e testar cobordos será legítimo associá-los a classes adicionais de \(H^2\).
