# AH.7.617-C15 — assinaturas invariantes das componentes finitas

**Data:** 01/01/2027  
**Estado:** correção registrada; CI pendente.

## Correção motivada pela CI

A primeira versão falhou em M2, classe 1, ao trocar a âncora. A partição dos segmentos e a componente geométrica permaneciam, mas os rótulos dos segmentos que testemunhavam os extremos mudavam. O alinhamento escolhe uma origem/corte na coordenada da reta; os extremos absolutos e seus testemunhos rotulados não são invariantes sem fixar esse corte.

A falha foi preservada como evidência e a definição do certificado foi corrigida: não se chamam canônicas as coordenadas absolutas, mas sim a **assinatura invariante por escolha de âncora**.

## Assinatura

Para cada classe:
- blocos de segmentos que pertencem a cada componente;
- comprimento racional de cada componente;
- comprimentos racionais das lacunas;
- multiconjunto dos comprimentos dos segmentos.

Os blocos são identificados pelos índices dos segmentos, não pela posição absoluta. As coordenadas dos extremos e os rótulos dos testemunhos de extremidade dependem da escolha de corte.

## Critério

A assinatura deve coincidir exatamente para cada segmento usado como âncora alternativa. A aritmética permanece em \(\mathbb Q\).

## Classificação e limites

**Verificado computacionalmente, condicionado à CI:** invariância da assinatura finita definida acima.  
**Não demonstrado:** existência de coordenadas absolutas canônicas dos extremos sem escolha adicional de corte; completude global da enumeração; estrutura CW global do toro.

A assinatura é um invariante finito útil, mas não deve ser confundida com um certificado geométrico completo de arestas do quociente.
