# Etapa 583-AU — busca exata particionada de seis células

**Data:** 15/12/2026  
**CI:** [execução 49671796188](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49671796188), sucesso.  
**Artefato agregado:** `borromean-stage583au-full-c6-search`, ID `16941761899`.

## Domínio e método

Foram construídos:
- (C): 1.123 conjugados reduzidos dos três relatores e inversos, com conjugadores de raio até 3;
- (D_2=C^2): 1.258.837 palavras distintas, máximo de 32 letras.

Todo produto de seis células de (C) pode ser agrupado como
[
w=p,r,q,qquad p,r,q\in D_2.
]
Fixados (p,r), o complemento é calculado por redução livre literal:
[
q=\operatorname{red}((\operatorname{red}(pr))^{-1}w).
]
O índice de prefixos corrigido enumera todos os pares ((p,r)) cujo complemento tem comprimento no máximo 32. Cada complemento é então testado por pertinência exata em (D_2).

A consulta foi particionada em 16 intervalos disjuntos de (p) por alvo: 48 shards no total. A agregação verificou cobertura sem lacunas nem sobreposições.

## Resultado

| Alvo | Valores de p esgotados | Pares candidatos após filtro | Acertos em D₂ |
|---:|---:|---:|---:|
| 0 | 1.258.837 | 1.963.650 | 0 |
| 1 | 1.258.837 | 1.963.650 | 0 |
| 2 | 1.258.837 | 1.963.650 | 0 |

Total: 3.776.511 valores de (p) examinados e 5.890.950 pares candidatos submetidos à verificação exata do complemento. Nenhum dos três alvos admite fatorização em (C^6) no domínio finito especificado.

## Conclusão delimitada

Os três alvos estão fora de (C^6), onde (C) contém apenas conjugadores de raio até 3. Isso, junto à busca corrigida em (C^5), exclui preenchimentos de até seis células nessa família finita.

**Não** prova não-pertença ao fecho normal completo: permanecem possíveis sete ou mais células, conjugadores de raio maior ou outras famílias de conjugados. Também não conclui preservação periférica nem realização geométrica.
