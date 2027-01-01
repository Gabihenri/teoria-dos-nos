# Etapa editorial Livro Volume I — 009: verificação exata dos cruzamentos do Reidemeister II

**Data:** 2027-01-01  
**Escopo:** auditoria dos dados geométricos de TN-V-007.  
**Estado:** fórmulas de Bézier explícitas no verificador; CI aprovada. A revisão topológica independente continua pendente.

## 1. Curvas do SVG

O ramo subpassante do painel After é composto por dois segmentos cúbicos que cruzam o ramo horizontal y=300. Para os parâmetros t=1/2:

- Primeiro segmento: pontos de controle (860,210), (900,210), (900,390), (940,390). O ponto é (900,300) e a tangente é (60,270).
- Segundo segmento: pontos de controle (1200,390), (1240,390), (1240,210), (1300,210). O ponto é (1242.5,300) e a tangente é (75,-270).
- A tangente do sobrepassante horizontal é (1,0).

Os determinantes orientados são +270 e −270. Ambos os cruzamentos são transversais e os sinais são opostos para as orientações declaradas.

## 2. Correção da auditoria

Uma revisão intermediária introduziu coordenadas incorretas (905 e 1237.5) por erro aritmético na avaliação dos pontos médios. A CI detectou a divergência. Recalculando a fórmula cúbica de Bézier em t=1/2, os valores corretos são (900,300) e (1242.5,300). O verificador foi corrigido para calcular as posições e derivadas diretamente, em vez de apenas assumir os sinais.

## 3. Homologação

- Execução com teste incorreto: **53171067264**, falhou na etapa geométrica.
- Reexecução do mesmo conteúdo incorreto: **53171102641**, falhou na mesma asserção.
- Verificador corrigido: commit **e8a6a911a3ef72f6609d81d40f8a2ee9c86a1463**.
- Correção documental e valores exatos: commit **935ab051bd83a6ecffc1eb624f71b425b313d5e6**.
- CI editorial **53171272991**, job **164653737560**: sucesso; as etapas “Verify editorial dossier” e “Audit Reidemeister crossing geometry” concluíram com sucesso.

## 4. Limites

Esta etapa reforça a auditoria geométrica do movimento II. Não prova por si só a isotopia ambiente nem substitui a revisão independente dos três diagramas. A aprovação editorial final continua pendente.

A identificação da colagem C15 e Wh(C15) permanece em aberto e não é afetada por esta etapa.
