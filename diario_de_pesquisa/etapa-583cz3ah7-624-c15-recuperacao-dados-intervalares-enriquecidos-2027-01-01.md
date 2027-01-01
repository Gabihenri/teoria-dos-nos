# AH.7.624-C15 — recuperação de dados intervalares com informação enriquecida

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente após CI 53073847145 (success), no escopo finito declarado.

## Questão

A união geométrica não determina a decomposição em intervalos (AH.623). Investiga-se qual informação adicional é suficiente para recuperar a família finita de intervalos orientados no nível unidimensional.

## Dados enriquecidos

Cada registro mantém:
- identificador do registro;
- extremo esquerdo e extremo direito na coordenada racional alinhada;
- sinal de orientação em relação à direção canônica da classe.

A reconstrução ordena os triplos (extremo esquerdo, extremo direito, orientação), preservando multiplicidades. O identificador distingue registros durante a auditoria, mas não é necessário para a igualdade de multiconjuntos.

## Testes

O verificador confirma que os dados enriquecidos recuperam exatamente o multiconjunto de intervalos orientados da família finita. Em seguida, substitui cada intervalo por duas metades com a mesma orientação: a assinatura da união permanece idêntica, mas o multiconjunto enriquecido muda.

## Conclusão e limites

A decomposição orientada é recuperável quando se preservam os pares ordenados de extremos e suas multiplicidades. A união sem decomposição perde essa informação.

**Não se afirma** que esses dados reconstruam os vértices originais no toro, slots de incidência, cruzamentos, diagrama de nós ou tipo topológico do link. Para isso, são necessários dados adicionais de incidência e identificação de vértices.

## Classificação

**Em verificação computacional:** recuperação do multiconjunto finito de intervalos orientados.  
**Demonstrado por definição:** a ordenação de um multiconjunto de registros não altera o próprio multiconjunto.  
**Em aberto:** reconstrução da estrutura combinatória global a partir de dados intervalares enriquecidos.
