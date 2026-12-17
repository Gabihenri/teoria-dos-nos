# Protocolo — comparação empírica de serialização das três representações

A partir do mesmo censo finito de trocas válidas, comparamos três objetos:
(1) suporte bivariado \((X,Y)\), (2) projeção de Laurent \(d=X-Y\), e
(3) chave radix \(n=X+10Y\). Cada registro inclui a multiplicidade e a assinatura da classe.

Medimos bytes UTF-8 de JSON compacto com chaves ordenadas e CSV com cabeçalho,
bem como gzip determinístico de cada arquivo. Antes da medição, reconstruímos
cada histograma a partir dos registros serializados em memória; radix deve
decodificar sem perda, enquanto Laurent é deliberadamente uma projeção que
pode agregar pares diferentes.

O resultado é específico aos esquemas e dados desta experiência. Não representa
um benchmark universal nem inclui custos de banco de dados, índices ou transporte.
