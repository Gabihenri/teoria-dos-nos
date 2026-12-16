# Etapa 583-CZ.3-AH.7.16 — equivalência entre perfis estruturais e classes de isomorfismo exato

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação

AH.7.15 agregou a recorrência KL por 26 perfis estruturais do censo 583-AB, mantendo a ressalva de que igualdade de perfil não é, isoladamente, certificado de isomorfismo. A Etapa 583-CU já homologou 26 classes exatas de isomorfismo dos grafos bipartidos rotulados: 22 coortes repetidas confirmadas por VF2 e quatro fingerprints 1-WL singleton distintos.

A AH.7.16 verifica formalmente se a partição pelos 26 perfis 583-AB coincide, em cardinalidade e multiplicidades, com a partição por isomorfismo exato 583-CU. Se a assinatura 583-AB for invariável sob o isomorfismo preservador de lados e rótulos, e ambas as partições cobrirem os mesmos 40.709 componentes em 26 blocos não vazios, então a aplicação das classes de isomorfismo aos perfis é uma bijeção.

## Argumento de partição

1. Cada componente tem assinatura (S=(r,c,e,H_R,H_C,H_{F_5})), preservada por isomorfismo bipartido que mantém os lados e os rótulos de aresta em F5.
2. 583-AB particiona os 40.709 componentes não triviais em 26 classes de assinatura.
3. 583-CU cobre os mesmos 40.709 componentes e certifica 26 classes exatas de isomorfismo: 22 classes repetidas, com VF2 positivo para todas as comparações dentro de cada coorte, e quatro classes singleton com fingerprints estáveis 1-WL distintos.
4. Cada classe exata de isomorfismo está contida em uma classe de assinatura. Como ambas as partições têm exatamente 26 blocos não vazios, a aplicação sobre os perfis é sobrejetiva entre conjuntos de mesma cardinalidade e, portanto, bijetiva.
5. A bijeção permite reinterpretar os perfis AH.7.15 como classes exatas de isomorfismo dos grafos bipartidos rotulados, sem promover a raiz DSU a identificador canônico.

## Controles computacionais

- 583-AB: run 49766437176, artifact 16981704053, JSON SHA-256 `52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1`.
- 583-CU: run 49720789983, artifact 16964402440, ZIP SHA-256 `5b885d248946bf14b150ba1aba149f964647340d0f15c772fbb5c9dde2b59390`; certificado versionado em `certificados/borromean_stage583cu_exact_isomorphism_f5.json`.
- AH.7.15: run 49910444190, artifact 17050527546, JSON SHA-256 `882edc472171568abe67f72651e326987ced5b0799ff0b8d7e2e7fdc02f415cf`.
- Exigir 40.709 componentes, 26 perfis, 22 coortes repetidas, quatro singleton classes.
- Comparar o multiconjunto das 22 multiplicidades repetidas e os triplos (linhas, colunas, multiplicidade) entre 583-AB e 583-CU.
- Verificar que os quatro perfis singleton restantes correspondem em cardinalidade aos quatro fingerprints singleton.
- Verificar que as 26 assinaturas AH.7.15 são as mesmas 26 classes reconstruídas de 583-AB.
- Testes sintéticos para partições com cardinalidades iguais/diferentes, coortes duplicadas, assinaturas não invariantes e correspondência repetida/singleton.

## Resultado a produzir

Certificado de bijeção entre perfil estrutural e classe de isomorfismo exato, com correspondência para as 22 coortes repetidas e identificação separada das quatro singleton. O relatório preserva os resultados de recorrência AH.7.15, agora indexados por classes exatas de isomorfismo.

## Limites

A conclusão é exclusivamente sobre isomorfismo dos grafos bipartidos de incidência que preserva os lados e os rótulos de aresta em F5. Não implica equivalência de matrizes por mudanças gerais de base, conjugação não linear, equivalência geométrica ou invariância topológica do enlace de Borromeu.
