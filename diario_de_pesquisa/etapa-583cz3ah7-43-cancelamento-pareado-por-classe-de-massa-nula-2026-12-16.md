# Etapa 583-CZ.3-AH.7.43 — cancelamento pareado por classe de massa nula

**Data:** 16/12/2026  
**Estado:** PROTOCOLO REGISTRADO — execução pendente; não homologada.

## Motivação

A AH.7.42 certificou 54 produtos racionais unitários em {2,3}, formando o bloco 6×9 das classes P03, P06, P08, P12, P15, P19, P21, P22 e P26. A AH.7.38 já indicava que essas nove classes têm suporte matricial igual a um e massa nula em {2,3}, mas massa positiva em {1,4}.

A hipótese estrutural é que, em {2,3}, excluir ou não excluir uma dessas classes não altera nenhuma marginal. Logo, os 64 termos de cada diferença de sexta ordem podem cancelar em pares E e E∪{a}, com sinais opostos.

## Objetivos

1. Recalcular as matrizes C8 das nove classes e certificar que cada uma possui exatamente uma célula positiva, situada na coluna de holonomia {1,4}, com massa total exatamente zero em {2,3}.
2. Para cada uma das 54 células do bloco 6×9, comparar exatamente R(E) e R(E∪{a}) para todos os 32 subconjuntos E do sextuplo que não contêm a classe inserida a.
3. Certificar se as 32 igualdades racionais ocorrem em cada uma das 54 células de {2,3}, totalizando 1.728 cancelamentos pareados.
4. Fazer a mesma contagem em {1,4}, onde a classe inserida tem massa positiva, para quantificar quantos pares deixam de ser iguais.
5. Verificar que o cancelamento pareado implica diretamente o produto racional unitário da AH.7.42, sem depender apenas da multiplicação global dos 64 termos.
6. Comparar com as seis classes inseridas que têm massa positiva nas duas holonomias, para mostrar o contraste de suporte.

## Método e controles

Serão usados os mesmos dados inteiros AH.7.1, 583-AB, AH.7.16, AH.7.17 e AH.7.20, com hashes validados, além dos certificados AH.7.42. As razões R(E) serão calculadas como frações reduzidas. Para cada E⊆Q\{a}, comparar-se-á R(E) com R(E∪{a}) por igualdade exata de frações.

Se a classe a tem massa nula em uma holonomia, a remoção de a não altera N, n_w nem n_c, logo R(E)=R(E∪{a}). Como os sinais da sexta diferença são opostos para os dois termos, o cancelamento ocorre par a par. A etapa verificará todas essas igualdades, não apenas a consequência final.

## Critério de conclusão

A etapa só poderá ser homologada após:
- identificação exata da única célula positiva das nove classes;
- 1.728 comparações pareadas em {2,3};
- contagem equivalente em {1,4};
- reconciliação com os 54 produtos unitários AH.7.42;
- testes sintéticos, CI aprovada e artefato baixado/conferido por SHA-256.

## Limites interpretativos

O cancelamento é uma consequência algébrica da massa nula dessas classes na holonomia {2,3} para a matriz rotulada utilizada. Não demonstra invariância por isotopia, causalidade topológica ou universalidade.
