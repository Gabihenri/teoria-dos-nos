# AH.7.463 — certificado de preservação da ordem de fronteira

## Definição do patch
Um patch planar orientado recebe uma palavra cíclica de portos distintos na fronteira do disco e um emparelhamento dos portos por fios/arcos internos. A orientação da fronteira é fixa. A palavra não tem porto inicial privilegiado, portanto duas palavras representam a mesma ordem orientada quando uma é rotação cíclica da outra.

## Critério certificado
Para estados antes/depois, o verificador exige:
1. o mesmo conjunto de rótulos de portos, sem repetição;
2. a mesma ordem cíclica orientada, módulo rotação;
3. o mesmo emparelhamento de terminais, tratando cada par como não orientado;
4. cada porto ocorre exatamente uma vez no emparelhamento.

A reflexão da ordem cíclica não é aceita como preservação: ela inverte a orientação da fronteira. Se a aplicação pretendida inverter a orientação, isso precisa ser modelado como uma operação distinta e explicitamente autorizada, não como preservação.

## Significado
O certificado é combinatório e relativo aos dados fornecidos. Ele verifica que a ordem cíclica marcada e o emparelhamento terminal são invariantes entre dois registros de patch. Não demonstra que os registros representam embeddings geometricamente realizáveis, que a transformação é uma isotopia no disco, nem que uma imagem fonte foi transcrita corretamente.

## Relação com R3
Uma fixture abstrata de seis portos representa três fios com os mesmos pares de terminais antes/depois. O rearranjo interno padrão de R3 não altera a ordem dos portos na fronteira nem a conexão de cada fio entre os terminais. A fixture não codifica crossing signs nem relações over/under; esses dados permanecem sob o verificador de patch R3 próprio.

## Fixtures
Todas as entradas são sintéticas e independentes da figura G2.
