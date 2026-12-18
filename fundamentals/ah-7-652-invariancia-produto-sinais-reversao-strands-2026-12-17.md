# AH.7.652 — invariância do produto dos sinais sob reversão das strands

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo

Auditar se a relação observada na AH.7.651 entre o produto dos três sinais orientados e a paridade da ordem de altura depende da orientação escolhida para cada strand.

## Enunciado delimitado

Na fixture planar R3 atualmente implementada, para cada uma das seis ordens totais de altura e para cada uma das oito escolhas de reversão independente das strands A, B e C, o produto dos sinais calculados nos crossings AB, AC e BC é igual ao sinal da permutação da ordem de altura relativamente à ordem-base (A,B,C):

\[
\varepsilon_{AB}\varepsilon_{AC}\varepsilon_{BC}
=\operatorname{sgn}(\pi).
\]

A relação é preservada tanto no estado `before` quanto no estado `after`, e os sinais correspondentes permanecem iguais entre os dois estados.

## Justificativa combinatória

Reverter a orientação de uma strand troca o sentido do vetor tangente dessa strand nos seus dois crossings incidentes. Em cada um desses crossings, o determinante orientado muda de sinal. Portanto, a reversão de uma strand multiplica o produto total por \((-1)^2=+1\). Reverter qualquer subconjunto das três strands também preserva o produto.

A mudança da ordem de altura altera qual tangente ocupa o primeiro argumento do determinante em cada par. Ao permutar a ordem total das três strands, a paridade da permutação contabiliza o número de trocas de ordem entre pares; cada troca inverte um sinal. Na fixture, a ordem-base tem produto +1, resultando na relação acima.

## Auditoria computacional acrescentada

Novo teste: `test_height_parity_product_is_invariant_under_all_strand_reversals`.

O teste percorre:
- as seis permutações de altura;
- os oito subconjuntos de strands cuja orientação é revertida;
- os estados `before` e `after`;
- os três crossings em cada estado.

São verificadas a paridade esperada do produto, sua invariância sob reversões independentes e a igualdade dos vetores de sinais entre `before` e `after`.

Arquivo alterado: `tests/test_verify_r3_planar_embedding.py`.  
Commit do teste: `556688416fb8e8712d7d9177de66cd94bff0d110`.

## Escopo e limites

O argumento de invariância por reversão é combinatório, condicionado a cada strand incidir exatamente em dois crossings do R3 considerado e à convenção de sinal por determinante orientado adotada no verificador.

A identidade completa foi testada na fixture finita, não em todos os diagramas R3 possíveis. Ela não reconstrói a ordem de altura nem os sentidos das strands a partir da figura publicada, não certifica isotopia relativa à fronteira e não valida geometricamente G2.

**Homologação CI:** execução `50204546581`, job `verify-r3`: compilação concluída e 39 testes aprovados, incluindo a nova enumeração. O teste confirma o resultado na fixture e no universo finito descrito; não amplia o escopo matemático indicado acima. G2 permanece não homologada nem refutada.
