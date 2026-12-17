# AH.7.501 — codificação reversível por órbitas de reversão

## Objetivo
Testar se a simetria AH.500 permite armazenar menos dados sem perder nenhum histograma.

## Transformação
A involução atua por
[
(a,b,g,u; x,y)mapsto(b,a,g,u; y,x).
]
As oito classes dividem-se em quatro órbitas fixas e duas órbitas de tamanho dois. Para uma classe fixa, a igualdade (H(x,y)=H(y,x)) permite guardar apenas o triângulo (x\le y). Para cada par não fixo, guarda-se um histograma representante e reconstrói-se o parceiro por transposição.

## Formato
Cada registro armazenado contém a assinatura representante, modo de codificação, termos guardados e cardinalidade do suporte original. O cabeçalho identifica versão e ação de reversão. A reconstrução é determinística.

## Métrica
Comparar JSON compacto e gzip determinístico do formato integral de oito classes com o formato por órbitas, incluindo metadados, assinaturas, modo e contagem de suporte. Economia só será afirmada se a contagem de bytes efetiva for menor.

## Verificação
O verificador reconstrói o censo AH.494, codifica e decodifica todos os histogramas, exige igualdade exata e mede bytes. A etapa depende da simetria exata testada em AH.500.

## Limites
Resultado restrito ao censo finito AH.494 e ao esquema especificado. Não constitui compressão universal nem invariante topológico de nós/links.
