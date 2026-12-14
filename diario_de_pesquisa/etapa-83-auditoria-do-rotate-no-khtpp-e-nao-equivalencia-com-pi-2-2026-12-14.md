# Etapa 83 — Auditoria de `Arcs::rotate` no kht++ e distinção da rotação de pi/2 — 14/12/2026

## 1. Descoberta no código-fonte

A busca no repositório oficial cbz20/khtpp encontrou `Arcs::rotate(const TE& top)` em `sources/headers/Cob.h`, implementada em `sources/modules/Cob.cpp`.

A documentação do método é explícita: ele converte uma representação de arcos de tangle de um lado para uma representação de dois lados (ou vice-versa), girando os primeiros `top` endpoints em 180 graus. A implementação:

1. reverte a ordem dos primeiros `top` elementos da lista `arcs`;
2. relabela cada entrada a<top por top−1−a.

Fonte: https://github.com/cbz20/khtpp/blob/main/sources/headers/Cob.h
Implementação: https://github.com/cbz20/khtpp/blob/main/sources/modules/Cob.cpp

## 2. Descrição algébrica da rotina

Seja ρ a permutação de {0,…,top−1} dada por ρ(i)=top−1−i, estendida pela identidade nos demais endpoints. A rotina transforma a involução de emparelhamento α dos arcos por conjugação:

α' = ρ ∘ α ∘ ρ.

Como ρ²=id, esta operação é involutiva: aplicar `rotate(top)` duas vezes devolve o emparelhamento original. Ela é uma mudança de coordenadas dos endpoints na representação de um objeto crossingless, não uma descrição completa de uma isotopia de um tangle com cruzamentos.

Para `top=4`, a permutação é (0 3)(1 2); para `top=2`, é (0 1).

## 3. Por que isso não resolve a rotação de KWZ24

KWZ24 §7.8 diz que uma das cópias de T_{4_1} é girada por pi/2 antes da soma que produz T_b. A rotina `Arcs::rotate` do kht++ implementa expressamente uma rotação de 180 graus no bloco de endpoints de um objeto de arcos crossingless.

Logo, não é legítimo identificar essa função com a rotação de pi/2 da construção de T_b. Tampouco se pode aplicar a rotina diretamente à palavra Morse de T_{4_1}: a assinatura recebe uma representação `Arcs` de um objeto crossingless, não uma sequência de slices `x,y,l,r,u`.

Fonte para a construção de T_b: KWZ24, §7.8, https://doi.org/10.1112/S0010437X24007152

## 4. O que a descoberta permite e o que não permite

**Permite:** excluir uma falsa identificação entre o helper `Arcs::rotate` e a rotação de pi/2 de KWZ24; compreender exatamente a transformação de emparelhamentos realizada pelo helper.

**Não permite:** obter a palavra Morse do tangle girado; determinar a classe em Mod(S²₄); identificar o mapa de slopes; nem validar a matriz condicional [[0,1],[-1,4]] da Etapa 80.

## 5. Consequência para a reconstrução

Precisamos localizar no artigo/atlas a convenção diagramática da rotação de pi/2 e reconstruir a isotopia/identificação da fronteira no nível do tangle marcado. O código kht++ só poderá ser usado depois que essa apresentação girada estiver codificada como um tangle Morse válido com orientação de endpoints compatível.

Não se deve procurar uma chamada genérica `rotate` no código e assumir que ela representa qualquer rotação espacial: cada operação deve ser interpretada pelo seu domínio e pela definição matemática documentada.

## 6. Classificação

- **Fato de código confirmado:** `Arcs::rotate(top)` gira 180 graus os primeiros `top` endpoints da representação de arcos crossingless.
- **Dedução algébrica:** a operação é conjugação do emparelhamento pela involução ρ(i)=top−1−i e, portanto, é involutiva.
- **Fato documental:** KWZ24 §7.8 usa uma rotação de pi/2 na construção de T_b.
- **Conclusão negativa demonstrada:** `Arcs::rotate` não é, por sua definição, a operação de pi/2 procurada.
- **Não determinado:** mapa de fronteira e palavra Morse da cópia girada.

Nenhuma alegação de novidade.