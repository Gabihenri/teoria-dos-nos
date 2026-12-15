# Etapa 207 — Peso nove: completamento modular exploratório e rede explícita — 14/12/2026

## 1. Construção da matriz

A partir dos relatores Wirtinger fixados na Etapa 186, expandimos f_i=E(R_i)-1 até grau nove. Cada relator tem 994 monômios não nulos nos graus três a nove. Os multiplicadores bilaterais relevantes são u f_i v, com |u|+|v|≤6, totalizando 21.324 colunas.

A matriz truncada tem 9.841 coordenadas inferiores (graus zero a oito) e 19.683 coordenadas homogêneas de grau nove.

## 2. Postos exploratórios em corpo finito

Uma eliminação esparsa em F_1.000.003 produziu:
rank(A)=3754 e rank([A;B])=12888. Acrescentando a base de Lyndon de L_9(3), o posto combinado foi 13.828. A diferença formal dos postos no corpo finito indica interseção de dimensão 1.244.

Esses postos modulares são limites inferiores para os postos racionais correspondentes. Portanto, a diferença calculada no corpo finito não é, por si só, uma prova da dimensão da interseção sobre Q. Não se declara completude racional nesta etapa.

## 3. Rede explícita de relações

Partindo dos 648 levantamentos de peso oito, comutamos cada um com os três meridianos. Obtemos 1.944 levantamentos de peso nove. Seus termos iniciais são os 1.944 comutadores de Lie correspondentes.

A eliminação esparsa com Fraction calculou o posto racional exato dessa matriz de candidatos: rank_Q(R_9)=1244. Como os levantamentos provêm do fecho normal dos relatores, eles fornecem 1.244 direções racionais de relações efetivas em peso nove.

## 4. O que permanece em aberto

Ainda não foi certificado que o posto racional da matriz completa de multiplicadores e o posto combinado com L_9(3) coincidam com os valores modulares observados. Sem essa etapa, não podemos concluir que as 1.244 relações explícitas esgotam o núcleo racional.

Também não foi calculada a forma normal de Smith da rede de relações de peso nove. Assim, não há conclusão sobre primitividade, torção ou a estrutura integral de G_9/G_10.

## 5. Reprodutibilidade

O script scripts/borromean_g9_completion_exploration.py reconstrói os relatores, monta as colunas de multiplicadores, executa a eliminação modular esparsa e calcula com aritmética racional exata o posto dos 1.944 levantamentos explícitos. A saída deve ser interpretada com as ressalvas acima.

## 6. Próxima etapa

Etapa 208 — buscar um certificado racional de completude para a interseção em peso nove. Estratégias possíveis incluem eliminação esparsa fracionária com pivôs estruturais, certificados de dependência para as colunas restantes e comparação por vários primos com reconstrução racional. A forma de Smith só deve ser tentada depois de fixado o posto integral relevante.
