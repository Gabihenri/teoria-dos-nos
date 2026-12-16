# Etapa 583-CT — prolongamento do refinamento 1-WL rotulado por coeficientes

**Data:** 16/12/2026  
**Estado:** homologada na CI 49719529098; artefato 16963746119 baixado e inspecionado.

## Objetivo
Estender o refinamento 1-WL da Etapa 583-CS, que havia alcançado o limite de oito rodadas sem estabilizar, para até 32 rodadas, preservando o mesmo grafo bipartido e os rótulos de aresta em F5.

## Resultado auditado
A partição estabilizou exatamente na **rodada 16**. O número de classes cresceu de 19.959 na primeira rodada para 288.351 na décima quinta; na rodada 16 permaneceu em 288.351, com zero classes antigas divididas e zero vértices em classes divididas. Como cada assinatura inclui a cor anterior, o refinamento não funde classes; igualdade no número de classes confirma igualdade da partição, apesar de renumeração canônica dos identificadores.

A execução levou 198,819 s e completou 16 das 32 rodadas permitidas. O grafo de entrada contém 1.629.156 vértices de linha, 791.676 vértices de coluna e 2.984.225 incidências rotuladas. Foram identificados 647.441 componentes no total, dos quais 40.709 não triviais.

## Fingerprints finais
A partição estabilizada produz 26 fingerprints distintos entre os 40.709 componentes não triviais. Vinte e duas classes de fingerprints são repetidas, cobrindo 40.705 componentes; quatro componentes têm fingerprint singleton. As classes repetidas coincidem em quantidade, dimensão e contagem com as 22 coortes repetidas agregadas registradas em 583-CQ/583-CR, embora fingerprints iguais não provem isomorfismo.

## Reprodutibilidade
- Entrada original: `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.
- Equações comprimidas: `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`.
- ZIP do artefato: SHA-256 `3f3fb94b82969c31d00c67046ec759e2bd159911dc16567a7f724effb4710ba5`.
- Certificado: `certificados/borromean_stage583ct_wl_estabilizacao_f5.json`.

## Próxima etapa
Testar isomorfismo exato, preservando bipartição e rótulos F5, dentro das 22 classes repetidas. Priorizar coortes grandes e comparar componentes de mesma dimensão; usar invariantes e backtracking com certificado de correspondência ou de não correspondência.

## Limites
Estabilidade de 1-WL não é prova de isomorfismo. Fingerprints iguais indicam apenas que o refinamento equitativo não distinguiu os componentes. Ainda não há certificado canônico de isomorfismo, equivalência matricial, base canônica do núcleo, equivalência geométrica ou conjugação não linear.
