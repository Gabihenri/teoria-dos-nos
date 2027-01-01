# AH.7.667-C15 — invariância das margens de separação sob isometrias do cubo adaptado

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após correção de coordenadas.  
**Verificador:** `verificadores/ah7667_c15_separation_margin_cube_isometries.py`  
**CI:** `53086936304` — sucesso.

## Objetivo

Verificar se os lados de separação estrita e as margens exatas dos hiperplanos que não interceptam o domínio permanecem invariantes sob todas as 384 isometrias do cubo adaptado.

## Método

As transformações foram aplicadas nas coordenadas do cubo parâmetro (y\in[0,1]^4), antes do transporte pelo mapa (P). Isso é essencial: o domínio físico é o paralelepípedo (P([0,1]^4)), e permutar/refletir diretamente as coordenadas físicas não preservaria necessariamente esse domínio.

Para cada hiperplano, o normal físico foi transportado para coordenadas parâmetro por (P^T n). As permutações assinadas foram então aplicadas à equação afim, incluindo a alteração exata do termo constante nas reflexões.

## Resultados

- 384 isometrias assinadas verificadas.
- Transportado: 38 hiperplanos excluídos; 36 acima e 2 abaixo.
- Padrão: 8 hiperplanos excluídos; todos acima.
- Margem mínima exata: (1/2) em ambas as famílias.
- Em todas as 384 transformações, os histogramas de lados e os multiconjuntos completos de margens permaneceram idênticos.
- CI terminou com PASS.

## Correção metodológica

A primeira execução tentou aplicar as isometrias diretamente às coordenadas físicas do paralelepípedo e falhou no teste de preservação dos cantos. A causa foi uma confusão entre coordenadas físicas e coordenadas do cubo parâmetro. O verificador foi corrigido para atuar em (y\)-coordenadas, onde as 384 transformações são de fato isometrias do domínio adaptado.

## Interpretação e limites

A separação estrita e as margens são invariantes sob o grupo de isometrias do cubo parâmetro, quando a transformação é aplicada simultaneamente ao domínio e às famílias de hiperplanos. Não há inferência sobre transformações afins gerais, deformações arbitrárias ou equivalência topológica global.

**Conclusão:** AH.667-C15 homologada computacionalmente, com a correção de coordenadas documentada.
