# Etapa 583-CZ.3-AH.7.527-C15 — subespaço explícito gerado por produtos cup de caracteres

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7527_c15_explicit_cup_product_subspace.py`  
**Workflow:** [AH.7.527-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53056371919)

## Objetivo

Medir, no conjunto de ciclos bar já construídos, o subespaço de funcionais detectado por produtos cup de caracteres de grau um. Esta é uma etapa de diagnóstico construtivo: não presume que produtos cup gerem todo o termo Hom da UCT.

## Construção

Para cada caráter \(\chi:G\to\mathbb F_2\), a função \(\chi\) é um cociclo normalizado de grau um. Para dois caracteres \(\alpha,\beta\), o produto
\[
(\alpha\smile\beta)(g,h)=\alpha(g)\beta(h)
\]
é um cociclo normalizado de grau dois, pela identidade de cociclo de \(\alpha\) e \(\beta\).

O verificador avalia todos os produtos ordenados \(\alpha\smile\beta\), para os caracteres disponíveis em cada modelo, sobre os seis ciclos comutadores e os ciclos Tor explícitos já documentados. Calcula sobre \(\mathbb F_2\) o posto da matriz de pareamento. Os ciclos Tor são reduções módulo 2 de cadeias integrais cuja fronteira é divisível por 2, conforme AH.516.

## Critério e interpretação

O posto obtido mede somente a dimensão do subespaço de funcionais detectado por esses produtos cup no subespaço de ciclos apresentado. Um posto inferior à dimensão UCT de \(H_2(X;\mathbb F_2)\) não prova, isoladamente, que faltam classes de cohomologia: pode refletir insuficiência dos ciclos testados, dos caracteres disponíveis ou dos produtos considerados. Para afirmar geração do termo Hom, seria necessário demonstrar que os ciclos testados detectam a homologia relevante e que a imagem do pareamento tem a dimensão exigida.

## Classificação

**Construção explícita:** cociclos de grau dois dados por produtos de caracteres.

**Verificação computacional:** posto exato da matriz de avaliações sobre \(\mathbb F_2\), com ciclos e caracteres provenientes dos dados do repositório.

**Não demonstrado:** que o subespaço cup-product seja todo \(\operatorname{Hom}(H_2(X;\mathbb Z),\mathbb F_2)\); que os ciclos testados formem base completa; ou que representantes gerais para o termo Hom tenham sido construídos.

A classe de Whitehead em C15 continua não determinada.

## Próximo passo

Se o posto não atingir a dimensão Hom prevista pela UCT, ampliar o espaço de cociclos para além dos produtos de caracteres, usando resolução/bar explícito ou extensões centrais classificadas por 2-cociclos; em paralelo, completar a prova de que os ciclos usados detectam a homologia integral pertinente.
