# Protocolo — auditoria empírica de ranking esparso no censo AH.492

## Objetivo
Aplicar o ranking combinádico AH.498 aos histogramas reais de trocas dirigidas usados na AH.494 e comparar a serialização resultante com a representação radix já medida.

## Universo e indexação
O censo AH.492 usa \(0\le x,y\le9\), base radix 10. O universo ordenado de pares tem \(K=100\) posições, indexadas por
\[
i=x+10y.
\]
Cada classe de incidência é tratada separadamente; sua assinatura permanece explícita.

## Esquema esparso
Para cada classe, o codificador registra:
- assinatura da classe;
- tamanho do suporte \(s\);
- multiplicidade total \(T\);
- ranking combinádico do suporte;
- ranking combinádico da composição das multiplicidades.

Os rankings são armazenados em bytes de largura fixa determinada pelos limites combinatórios, depois codificados em Base64 para transporte JSON sem perda de precisão de inteiros grandes. O decodificador recupera os pares \((x,y)\) por divisão euclidiana da posição \(i\).

## Comparação justa
O verificador constrói novamente os histogramas a partir do gerador de AH.494, produz a serialização radix de referência com o mesmo conteúdo de classes e mede:
1. JSON compacto bruto;
2. gzip determinístico do JSON;
3. largura teórica dos dois rankings por classe.

A comparação inclui metadados do esquema esparso e as assinaturas de classe. Não inclui código do decodificador, bibliotecas, armazenamento externo de metadados nem custos de transmissão fora do objeto JSON.

## Critério
A economia só é afirmada se os bytes medidos forem menores. A reversibilidade precisa ser exata em cada classe e a soma das multiplicidades deve permanecer 828.696. Resultado favorável neste esquema e neste censo não implica compressão universal.

## Escopo
São estatísticas auxiliares de trocas em árvores geradoras. Não são invariantes topológicos de nós ou links.
