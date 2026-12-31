# Etapa 583-CZ.3-AH.7.533-C15 — derivação exata das restrições afins

**Data:** 31/12/2026  
**Verificador:** `verificadores/ah7533_c15_exact_affine_relation_system.py`  
**Workflow:** [AH.7.533-C15](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53057304136)

## Objetivo

Corrigir a incompatibilidade identificada após a correção da lei de grupo em AH.531. A equação linear de AH.529 não incluía todos os termos centrais produzidos ao aplicar `phi` a uma palavra na forma normal. Em particular, ao aplicar `phi` duas vezes, é necessário multiplicar, na ordem prescrita, as imagens dos geradores; os termos cruzados do cociclo bilinear também contribuem.

## Método

Partimos da lei corrigida
\[
(v,k)(w,l)=(v+w,k+l+f_c(v,w)),\qquad
f_c(v,w)=\sum_{i<j}v_jw_i c_{ij}\pmod 2.
\]
Para cada modelo, o verificador avalia diretamente as relações completas: preservação dos seis comutadores, igualdade \(\varphi^2(t_j)=t^a t_jt^{-a}\) e condição \(\varphi(t^a)=t^a\). Em seguida, calcula a representação afim dessas condições sobre os 11 parâmetros binários.

A afinidade não foi presumida: o programa verifica a identidade em todas as \(2^{11}=2048\) tuplas de cada modelo. Também confirma que o sistema afim obtido reproduz exatamente o conjunto aceito pela avaliação direta.

## Resultados

| Modelo | Posto do sistema afim | Dimensão das soluções | Tuplas válidas |
|---|---:|---:|---:|
| M1 | 4 | 7 | 128 |
| M2 | 5 | 6 | 64 |
| M3 | 5 | 6 | 64 |

A verificação exaustiva e a comparação entre o sistema afim e a auditoria direta passaram no CI.

## Correção do registro anterior

A equação de conjugação dupla apresentada em AH.529, isoladamente, não era equivalente às relações completas da apresentação levantada, porque omitia os termos cruzados decorrentes da multiplicação das imagens dos geradores. Por isso, os postos e dimensões de AH.529, bem como as contagens 16/8/8 de AH.531 e 8/2/2 órbitas de AH.532, ficam **substituídos** pelos resultados recalculados com a lei de grupo corrigida.

A auditoria corrigida de AH.531 encontra 128/64/64 tuplas. A enumeração de órbitas AH.532, executada novamente com a mesma lei corrigida, encontra 64/16/16 órbitas, com tamanhos 2 em M1 e 4 em M2/M3. Estas ainda são órbitas do ansatz e da ação de mudança dos levantamentos, não classes de cohomologia.

## Limites e próximo passo

A correção estabelece consistência interna entre a lei de grupo, as relações e o sistema afim extraído. Não prova que o ansatz inclua todas as extensões centrais nem que a equivalência usada esgote todas as equivalências de extensões. A construção de cociclos bar globais e a comparação cohomológica continuam pendentes. A classe de Whitehead em C15 permanece não determinada.
