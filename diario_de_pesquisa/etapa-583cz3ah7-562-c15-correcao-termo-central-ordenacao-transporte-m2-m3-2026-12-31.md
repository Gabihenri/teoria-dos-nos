# AH.7.562-C15 — correção do termo central de ordenação no transporte M2–M3

**Data:** 31/12/2026

## Diagnóstico da falha AH.561

A CI `53061870209` identificou divergência no expoente central ao comparar \(F\circ\varphi_{M3}\) com \(\varphi_{M2}\circ F\). A causa estava na fórmula usada por AH.553 para calcular o termo central de \(F(t'^{H_{M3}e_j})\).

O cálculo anterior substituía o produto ordenado das imagens dos geradores pela palavra canônica de expoente \(P^{-1}H_{M3}e_j\). Essas expressões têm os mesmos expoentes vetoriais, mas podem diferir por um fator central devido às relações de comutação.

## Correção

O cálculo agora forma explicitamente

\[
F(t'^{H_{M3}e_j})=\prod_{k=0}^{3}F(t'_k)^{(H_{M3})_{kj}},
\]

na ordem canônica, usando a lei de grupo de classe dois. O expoente central decorrente das reordenações é, assim, incluído antes de determinar o novo parâmetro \(b'_j\).

## Verificação

A nova CI AH.562 executa AH.553, AH.554, AH.555 e AH.560 em sequência. A etapa só será homologada após a CI passar. A falha anterior permanece registrada e não é apagada.

## Escopo

A correção diz respeito ao transporte de parâmetros no ansatz de apresentação de classe dois. Mesmo com CI aprovada, isso não demonstrará a completude do ansatz, não identificará todas as classes de \(H^2\) e não determinará a classe de Whitehead.
