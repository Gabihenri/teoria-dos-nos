# Etapa 583-CZ.3-AH.7.376 — colapso simplicial relativo ao grafo ribbon

**Data:** 18/12/2026  
**Branch:** `research/ah7-376-relative-collapse-to-ribbon-spine`.

## Objetivo

A partir da triangulação regular de AH.7.375, selecionar um subcomplexo grafo que seja uma subdivisão do grafo ribbon e procurar uma sequência explícita de colapsos simpliciais elementares até esse subcomplexo.

## Definição da espinha

Para cada vértice ribbon (v), usa-se o centro do disco (c_v). Para cada aresta (e=(d,alpha(d))), usa-se o centro da banda (b_e) e os cantos (L_d,L_{alpha(d)}). A aresta subdividida é o caminho
[
c_{v(d)}-L_d-b_e-L_{alpha(d)}-c_{v(alpha(d))}.
]
O conjunto desses caminhos deve formar um subcomplexo grafo homeomorfo ao grafo subjacente, preservando laços e ciclos.

## Certificado computacional proposto

1. Verificar que a espinha é subcomplexo da triangulação.
2. Executar colapsos relativos ((2	ext{-simplex},1	ext{-face livre})), sem remover arestas da espinha.
3. Colapsar arestas restantes por vértices livres fora da espinha.
4. Reproduzir a sequência desde o complexo inicial, validando em cada passo a propriedade de face livre.
5. Verificar que o resultado final coincide exatamente com a espinha e preserva o posto do ciclo do grafo.

## Escopo

A etapa trata os exemplos disco e anel e só poderá reivindicar um resultado geral se o algoritmo terminar para uma classe explicitamente caracterizada. Um certificado finito de colapsos demonstra a equivalência por colapso para a instância; não substitui uma prova de que todo espessamento ribbon admite a mesma sequência.

**Estado:** HOMOLOGADA na CI GitHub Actions `50189445653`. Verificador principal aprovado; suíte: 6 testes passaram em 0,14 s. Disco: 12 colapsos (triângulo–aresta) e 6 (aresta–vértice), espinha árvore com posto de ciclo 0. Anel: certificado reproduzido e posto de ciclo 1 preservado. O certificado é específico às instâncias e à triangulação AH.7.375.
