# Etapa 82 — Semântica exata do `--sum` no kht++ — 14/12/2026

## 1. Resultado principal

A documentação e o código-fonte do kht++ permitem precisar a operação chamada de tangle sum. Em `sources/headers/Complex.h`, a declaração de `Complex<BNObj,BNMor,Coeff>::operator+` documenta explicitamente:

`Take the tensor product between two complexes corresponding to taking the (vertical) tangle sum, ie stack two 2-2-tangles. cx2 is the lower one.`

Portanto, `cx1 + cx2` é o produto tensorial dos complexos correspondentes à soma vertical de dois tangles 2-2, com `cx2` como o tangle inferior.

Fonte: https://github.com/cbz20/khtpp/blob/main/sources/headers/Complex.h

## 2. Fluxo efetivo do comando --sum

O arquivo `sources/headers/tanglesums.h` implementa o fluxo:

1. lê os dois arquivos de curvas indicados por `summand1` e `summand2`;
2. converte cada conjunto de curvas em um complexo de Bar-Natan;
3. calcula `sum = cx1 + cx2`;
4. verifica o complexo;
5. cancela geradores/diferenciais por `sum.cancel()`;
6. verifica novamente, executa `sum.clean_up()` e converte o resultado em cadeias/curvas para a saída.

Fonte: https://github.com/cbz20/khtpp/blob/main/sources/headers/tanglesums.h

O `--sum` não lê diretamente duas palavras Morse para descobrir uma rotação tridimensional. Recebe dois arquivos de invariantes já calculados. A operação de rotação e a marcação da cópia girada precisam estar codificadas no invariante do primeiro ou segundo summand antes de aplicar a soma vertical.

## 3. Verificação na implementação de operator+

O código `sources/modules/Complex.cpp`, na implementação de `Complex<BNObj,BNMor,Coeff>::operator+`, constrói geradores indexados por pares de geradores dos complexos de entrada e monta os diferenciais correspondentes. A estrutura é compatível com a declaração de produto tensorial. A implementação não introduz, por si só, uma rotação da fronteira nem uma ação modular extra.

Fonte: https://github.com/cbz20/khtpp/blob/main/sources/modules/Complex.cpp

## 4. Consequência geométrica para T_b

KWZ24 §7.8 descreve T_b como a soma vertical de duas cópias de T_{4_1}, uma delas girada por pi/2. Para reproduzir a construção com o kht++, precisamos distinguir:

- o tangle base T_{4_1} com sua marcação original;
- o tangle girado, com a palavra/complexo correspondente à rotação e à nova identificação de fronteira;
- a ordem vertical dos summands, pois `cx2` é o summand inferior;
- a compatibilidade das orientações nas quatro extremidades coladas.

A operação `--sum` só realiza o último estágio algébrico da soma vertical sobre os complexos fornecidos. Não escolhe o summand que deve ser girado nem determina sua marcação.

## 5. Correção e refinamento das etapas anteriores

A Etapa 81 dizia que o `--sum` combina complexos e cancela termos; isso estava correto, mas incompleto. Agora sabemos exatamente que o operador `+` representa produto tensorial associado à soma vertical de dois tangles 2-2, e que o segundo complexo corresponde ao tangle inferior.

A Etapa 80 continua condicional: não podemos inferir a matriz da rotação comparando os slopes de T_{4_1} e T_b sem identificar primeiro o complexo do summand girado. A Etapa 82 não valida a matriz [[0,1],[-1,4]]; apenas especifica a operação de soma que deverá ser reproduzida.

## 6. Próxima experiência computacional

1. Recuperar os arquivos brutos kht++ do atlas para T_{4_1} e T_b, incluindo as orientações.
2. Determinar a ação de rotação no diagrama do tangle e produzir uma apresentação marcada do tangle girado.
3. Calcular o complexo do tangle girado, sem inferir a transformação a partir dos slopes finais.
4. Usar os complexos na ordem correta no `--sum` e comparar o resultado com o invariante publicado de T_b.
5. Se houver discrepância, investigar primeiro a marcação, orientação e framing; não ajustar a matriz por tentativa.

## 7. Classificação

- **Fato documentado no código:** `operator+` é o produto tensorial que representa a soma vertical de dois tangles 2-2; o segundo é o inferior.
- **Fato documentado no código:** `--sum` carrega complexos, soma-os, cancela e limpa o resultado.
- **Fato documentado no código:** a rotina não executa a rotação de pi/2 por conta própria.
- **Consequência:** o tangle girado precisa ser representado antes da soma, com sua marcação e orientação corretas.
- **Não demonstrado:** qual é a palavra Morse marcada que representa a cópia girada de T_{4_1} na construção de KWZ24.
- **Não demonstrado:** que a matriz da Etapa 80 representa a rotação efetiva.

Nenhuma alegação de novidade.