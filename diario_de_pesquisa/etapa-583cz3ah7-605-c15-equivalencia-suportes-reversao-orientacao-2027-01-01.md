# AH.7.605-C15 — compatibilidade da equivalência de suportes com reversão

**Data:** 01/01/2027

## Objetivo

Verificar que a relação de equivalência de suportes módulo translações inteiras não depende da orientação escolhida para representar cada segmento.

## Método

Cada registro \((p,q,d,[a,b])\) é substituído por seu reverso \((q,p,-d,[-b,-a])\). Define-se a comparação não orientada pela direção primitiva canônica e pelo teste exato de alinhamento por translação inteira. Para cada par de segmentos, compara-se a relação antes e depois de reverter o primeiro, o segundo e ambos. Também se compara a relação não orientada com a relação canônica herdada de AH.595.

## Critério

A relação deve permanecer invariável sob cada reversão individual e simultânea. Os extremos e intervalos são transformados conjuntamente, evitando confundir orientação com suporte geométrico.

## Limites

A auditoria incide sobre a família finita enumerada em AH.583 e a rotina de alinhamento de AH.594. Não prova completude do conjunto de suportes no toro nem identifica, por si só, componentes maximais de intervalos.

## Próximo passo

AH.606: separar formalmente classes de suportes de classes de segmentos não orientados e auditar a projeção dos intervalos sobre o quociente geométrico.
