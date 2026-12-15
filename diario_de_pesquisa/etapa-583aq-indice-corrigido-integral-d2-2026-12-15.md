# Etapa 583-AQ — construção integral do índice corrigido em D₂

**Data:** 15/12/2026  
**CI:** [execução 49670466601](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49670466601), sucesso.  
**Artefato:** `borromean-stage583aq-full-d2-index`, ID `16941240802`.

Foi construído o índice corrigido sobre todas as 1.258.837 palavras de (D_2):
- 13.779.286 chaves de prefixo;
- 37.748.185 postings;
- pico RSS medido: 4.908.392 KiB (aprox. 4,68 GiB);
- tempo de parede: 17,78 s.

Para cada alvo, quatro valores de (p) foram comparados com força bruta em todos os (1.258.837) valores de (r): 5.035.348 pares por alvo. Os conjuntos coincidiram exatamente; ambos encontraram 628 candidatos de comprimento admissível por alvo. O controle positivo sintético também passou.

**Limite:** o índice completo foi construído, mas a igualdade de consulta foi testada em quatro valores de (p) por alvo. Isso não é busca integral em (D_2^2) e não decide (C^6).
