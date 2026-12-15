# Etapa 569 — levantamento assinado da simetria C3 à apresentação de Wirtinger — 15/12/2026

## Objetivo

Investigar se a correção de orientação identificada na Etapa 412 pode ser levantada ao grupo fundamental do enlace Borromeano. Começamos pela classe explícita de mapas cíclicos assinados dos geradores de Wirtinger, sem presumir que um resultado em H1 determine um automorfismo do grupo.

## 1. Dados de entrada

Usamos a apresentação de três meridianos e três reladores R1,R2,R3 do certificado da Etapa 329. A Etapa 421 já havia verificado que o ciclo não assinado m1→m2→m3→m1 permuta os reladores bijetivamente, a menos de conjugação cíclica.

Para cada tripla de sinais (a,b,c) testamos:
\[
m_1\mapsto m_2^a,\qquad
m_2\mapsto m_3^b,\qquad
m_3\mapsto m_1^c.
\]
O mapa é de ordem três exatamente quando abc=+1.

## 2. Teste no grupo apresentado

Para cada uma das oito triplas, substituímos os geradores em cada relator e reduzimos palavras livres. A condição suficiente adotada para certificar o automorfismo nessa classe é que as imagens dos três reladores correspondam bijetivamente aos reladores de origem, admitindo conjugação cíclica e inversão; o mapa inverso também é testado.

Resultado:
- 8 mapas assinados testados;
- 4 têm ordem três;
- 4 têm ordem seis;
- somente o ciclo não assinado (a,b,c)=(+1,+1,+1) preserva bijetivamente o conjunto de reladores;
- os outros três ciclos de ordem três falham no teste de reladores.

## 3. Relação com a correção de H1 da Etapa 412

A conjugação da ação cíclica por uma reversão de exatamente um meridiano produz um ciclo assinado com dois sinais negativos nas setas do ciclo. Há três escolhas, uma para cada meridiano. As três têm ordem três em H1, mas nenhuma preserva a apresentação de Wirtinger por uma permutação assinada simples dos geradores.

Assim, a correção homológica da Etapa 412 **não se levanta por um mapa monomial assinado** dos geradores de Wirtinger.

## 4. O que não foi demonstrado

Este resultado negativo é restrito à classe testada. Não prova que inexista um automorfismo mais geral do grupo. Ainda podem existir imagens dos meridianos que envolvam palavras conjugadas ou palavras mais longas, não apenas geradores ou inversos.

Também não identificamos de forma independente as longitudes algébricas transportadas na Etapa 421 com as longitudes preferidas das três cúspides geométricas. O levantamento simultâneo de meridianos, longitudes e caminhos periféricos permanece aberto.

## Conclusão

A simetria cíclica não admite a correção de orientação da Etapa 412 dentro da classe dos oito ciclos assinados simples. O único automorfismo dessa forma que preserva os reladores é o ciclo não assinado. O próximo avanço deve permitir conjugadores e palavras não triviais nas imagens dos geradores.

## Próxima etapa

Etapa 570: ampliar a busca para automorfismos de Wirtinger com imagens conjugadas, testar a preservação dos reladores e comparar a ação induzida em H1 com as três correções de sinal da Etapa 412.

## Homologação

CI aprovada: execução `49631133658`, job `verify` concluído com `success`; o teste de oito mapas assinados e a checagem independente do certificado passaram.
