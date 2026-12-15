# Etapa 290 — Fronteiras faciais explícitas e ambiguidade especular — 15/12/2026

## Objetivo

Aprofundar a Etapa 289: não apenas contar as faces, mas registrar as oito órbitas faciais em cada um dos dois sistemas de rotação esféricos encontrados.

## Convenções

- Um dart é escrito (Ck_{U/O,mathrm{in/out}}).
- α emparelha a saída de um encontro com a entrada do próximo encontro na mesma componente orientada.
- σ é a rotação cíclica local em cada cruzamento.
- As fronteiras das faces são as órbitas de φ = σ ∘ α.

## Sistema de máscara 7

As oito fronteiras faciais, como ciclos orientados de darts, são:

1. (C1_{O,in}, C5_{O,out}, C4_{O,in})
2. (C1_{O,out}, C3_{O,out}, C2_{O,out})
3. (C1_{U,in}, C2_{U,out}, C5_{U,out})
4. (C1_{U,out}, C4_{U,out}, C3_{U,in})
5. (C2_{O,in}, C6_{O,out}, C5_{O,in})
6. (C2_{U,in}, C3_{U,out}, C6_{U,out})
7. (C3_{O,in}, C4_{O,out}, C6_{O,in})
8. (C4_{U,in}, C5_{U,in}, C6_{U,in})

## Sistema de máscara 56

As oito fronteiras faciais são:

1. (C1_{O,in}, C5_{O,in}, C2_{O,out})
2. (C1_{O,out}, C3_{O,in}, C4_{O,in})
3. (C1_{U,in}, C2_{U,in}, C3_{U,in})
4. (C1_{U,out}, C4_{U,in}, C5_{U,out})
5. (C2_{O,in}, C6_{O,in}, C3_{O,out})
6. (C2_{U,out}, C5_{U,in}, C6_{U,out})
7. (C3_{U,out}, C6_{U,in}, C4_{U,out})
8. (C4_{O,out}, C6_{O,out}, C5_{O,out})

## Auditoria

Em ambos os sistemas:
- há exatamente oito órbitas faciais;
- cada órbita tem comprimento três;
- o total de ocorrências de darts nas fronteiras é 24;
- a característica de Euler é (6-12+8=2).

Os ciclos são fronteiras orientadas no mapa combinatório. Não os interpretamos como oito triângulos necessariamente distintos no sentido de cliques do grafo abstrato: são palavras de fronteira com darts.

## Comparação e conclusão

As duas escolhas são obtidas pela reversão simultânea das seis rotações locais. Portanto, constituem o par especular, correspondente à troca da orientação global da superfície. A enumeração facial torna a descrição reproduzível, mas não seleciona qual orientação corresponde à convenção geométrica da figura de Meilhan.

A palavra de Gauss com U/O fixa a incidência e as passagens superior/inferior, mas a orientação da superfície e a leitura geométrica local precisam ser fixadas separadamente para escolher uma das duas rotações. Não inferimos writhe.

## Limites mantidos

Não houve extração independente de todas as rotações locais a partir dos pixels da figura; não há atribuição de sinais de writhe; não há isotopia marcada com a triangulação de Ibarra–Mathews–Purcell; e não há identificação de (m_i) com a cúspide *knot strand*.

## Reprodutibilidade e próxima etapa

O verificador `scripts/borromean_meilhan_rotation_system.py` agora imprime e audita as fronteiras das oito faces para as máscaras 7 e 56. Certificado: `certificados/borromean_meilhan_rotation_system_stage290.json`.

Próxima etapa (291): comparar a decomposição facial e a incidência de arestas com a figura original, fixando a orientação da página/projeção apenas quando houver evidência visual suficiente; separar essa escolha de qualquer conclusão sobre sinais de cruzamento e marcações meridianas.

## Classificação

- **Computacionalmente certificado:** as 16 listas de fronteiras faciais (oito em cada sistema), todas de comprimento três.
- **Demonstrado pela construção:** ambos os mapas têm característica de Euler 2.
- **Não determinado:** qual espelho corresponde à convenção geométrica escolhida na fonte.
- **Não reivindicado:** novidade ou prioridade.
