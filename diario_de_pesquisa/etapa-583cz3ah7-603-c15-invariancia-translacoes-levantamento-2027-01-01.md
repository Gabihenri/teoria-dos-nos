# AH.7.603-C15 — invariância sob translações inteiras dos levantamentos

**Data:** 01/01/2027

## Objetivo

Verificar a independência das uniões normalizadas sob mudanças inteiras do levantamento escolhido para o segmento-âncora, incluindo translações que não correspondem a outro registro da enumeração.

## Método

Para cada classe finita de suportes, cada segmento é usado como âncora. Seu ponto inicial é transladado por vetores inteiros de teste: zero, múltiplos positivos e negativos dos vetores da base canônica, e combinações com coordenadas de magnitudes distintas. Os demais intervalos são alinhados à nova reta-âncora pela rotina exata de AH.594. A coordenada do ponto-base transladado é subtraída na normalização; as uniões resultantes são comparadas em \(\mathbb Q\).

A identidade algébrica subjacente é que substituir a âncora \(p\) por \(p+w\), com \(w\in\mathbb Z^4\), altera a translação de alinhamento por \(-w\) (a menos de um múltiplo inteiro da direção primitiva) e altera a origem do parâmetro pela mesma quantidade, cancelando-se na coordenada normalizada.

## Critério

Todas as uniões devem coincidir exatamente para cada âncora e cada vetor de translação listado. O teste não depende de uma translação arbitrária ter sido incluída na enumeração original.

## Limites

A execução verifica uma família finita de vetores inteiros; a invariância geral decorre da identidade de cancelamento descrita, desde que a rotina de alinhamento represente corretamente as classes de translação. A etapa permanece restrita às classes derivadas dos segmentos enumerados em AH.583 e não demonstra completude do 1-esqueleto toroidal.

## Próximo passo

AH.604: formalizar a independência de levantamento por uma identidade simbólica geral e auditar a compatibilidade da normalização com reversão da orientação da direção primitiva.
