# Etapa 583-CZ.3-AH.7.466 — isomorfismo de mapas combinatórios — 18/12/2026

**Branch:** `research/ah7-466-combinatorial-map-isomorphism`  
**Base:** AH.7.465, branch `research/ah7-465-dual-face-adjacency`.

## Formalização
Codificamos um mapa combinatório orientado por darts D, involução sem pontos fixos α e permutação σ que registra a ordem cíclica orientada nos vértices. Fixamos φ=σ∘α; suas órbitas definem as faces. A fronteira é marcada por uma lista cíclica de pares (porto,dart), e a face externa por um dart pertencente a ela.

## Critério
Um isomorfismo é uma bijeção de darts que comuta com α e σ, preserva os portos em ordem cíclica orientada (módulo rotação) e leva o dart da face externa ao dart marcado no segundo mapa. A preservação de α e σ implica a preservação das órbitas de φ.

## Testes
Fixtures sintéticas: renomeação de darts; alteração de rotação de vértices; reversão de orientação. Testes adversariais: α não involutiva, σ não permutação, darts de fronteira repetidos e dart externo inexistente.

## Limites
Busca exaustiva de bijeções, adequada apenas a instâncias pequenas. O certificado é completo para o objeto combinatório finito especificado, não para uma transcrição geométrica não verificada. Não prova por si só isotopia entre diagramas ou validade da reconstrução G2.
