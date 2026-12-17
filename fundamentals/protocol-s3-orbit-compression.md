# AH.7.505 — codificação sem perdas por órbitas de S3

## Objetivo
Explorar a covariância tridimensional homologável na AH.504 para armazenar apenas um histograma canônico por órbita de assinaturas, reconstruindo os demais por permutações coordenadas.

## Construção
As assinaturas são ((a,b,c,u)), com (a,b,c\in\{0,1\}). A ação de (S_3) permuta as três primeiras coordenadas e preserva (u). Existem quatro órbitas, determinadas por (a+b+c\in\{0,1,2,3\}), com representantes canônicos ordenados:
- ((0,0,0,u));
- ((0,0,1,u));
- ((0,1,1,u));
- ((1,1,1,u)).

Para cada assinatura, o verificador encontra uma permutação que leva o representante à assinatura-alvo e aplica a mesma permutação aos índices do histograma ((x,y,z)). A reconstrução de cada uma das oito classes é comparada termo a termo com o censo integral AH.504.

## Contabilidade
A comparação inclui:
- JSON compacto determinístico com todas as chaves e metadados de reconstrução;
- gzip determinístico com `mtime=0`;
- quantidade de termos de suporte armazenados e reconstruídos.

Não se presume economia: ela será reportada somente se os bytes efetivos forem menores. A representação comprimida precisa preservar as oito classes integralmente.

## Limites
Codificação sem perdas apenas para o censo auxiliar finito de trocas em árvores geradoras. Não é invariante topológico de nós/links nem teorema universal de compressão.
