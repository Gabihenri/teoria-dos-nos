# AH.7.849 — inventário de auto-interseções da candidata PL linear

**Data:** 01/01/2027  
**Escopo:** TN-V-008, candidata de interpolação da AH.834.  
**Estado:** inventário algébrico e amostragem racional; CI pendente.

## Pergunta

As etapas anteriores controlaram interseções entre fios distintos. Uma isotopia de cada fio também exige que cada arco individual permaneça simples. A AH.849 amplia a auditoria para pares de segmentos não adjacentes pertencentes ao mesmo fio durante a candidata linear (H_i(t)=(1-t)P_i^-+tP_i^+).

## Método

A partir das poligonais transportadas pela AH.833 e da subdivisão racional comum da AH.834, o verificador enumera todos os pares de segmentos não adjacentes de cada fio. Para cada par, constrói os quatro polinômios exatos de orientação, de grau no máximo dois, e isola seus intervalos de raízes em (0<t<1). Escolhe amostras racionais nas células complementares e testa exatamente a interseção dos segmentos finitos.

Segmentos adjacentes não são testados como colisões: compartilham por construção o vértice comum da própria poligonal.

## Limite lógico

A ausência de auto-interseções nas amostras racionais não classifica, por si só, os instantes algébricos isolados. A etapa é um inventário e um filtro da candidata, não um certificado de isotopia. Uma classificação completa precisa decidir a incidência nos instantes algébricos, tratar degenerescências e combinar esse resultado com a auditoria entre fios distintos.

Verificador: `verificadores/tn_v_008_self_intersection_event_inventory.py`. Workflow: `.github/workflows/tn-v-008-self-intersection-event-inventory.yml`.


## Resultado homologado da CI — 01/01/2027

Workflow AH.849, run `53194618353`: **success**. Foram examinados 169 pares de segmentos móveis não adjacentes do mesmo fio. O inventário isolou 34 intervalos distintos de eventos de orientação e gerou 67 amostras racionais nas células complementares. Nenhuma auto-interseção própria foi encontrada nessas amostras.

A homologação é estritamente a do inventário e da amostragem. Os 34 intervalos algébricos ainda não foram classificados nos instantes críticos; por isso, não se conclui que a candidata linear mantenha cada fio simples em todo instante.
