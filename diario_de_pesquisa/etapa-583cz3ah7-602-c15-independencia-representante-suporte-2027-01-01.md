# AH.7.602-C15 — independência da escolha do representante de suporte

**Data:** 01/01/2027

## Objetivo

Verificar se a união normalizada dos intervalos de uma classe de suportes transladados depende do segmento escolhido como representante.

## Método

Para cada classe finita, cada segmento é escolhido sucessivamente como âncora. Os demais intervalos são alinhados à reta da âncora por translações inteiras, e o parâmetro é normalizado subtraindo a coordenada da própria âncora. As uniões são calculadas por aritmética racional exata e comparadas como listas ordenadas de intervalos.

Também se verifica que todos os membros reunidos em cada classe são mutuamente equivalentes pela relação binária implementada.

## Critério

A etapa exige igualdade exata das uniões normalizadas para todas as escolhas de representante dentro de cada classe.

## Limites

O resultado vale para a família finita enumerada em AH.583 e para a relação de suportes módulo translações implementada em AH.594–595. Não demonstra que essa família seja o conjunto completo das arestas do arranjo no toro. A CI ainda precisa confirmar a execução.

## Próximo passo

AH.603: auditar a independência das classes e uniões sob translações inteiras arbitrárias dos representantes, não apenas sob a troca entre segmentos já enumerados.
