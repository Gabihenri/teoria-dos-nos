# Etapa 583-AV — amostra de viabilidade para sete células

**Data:** 15/12/2026  
**Estado:** execução de amostragem concluída; certificado auditado; resultado exploratório, não exaustivo.

## Objetivo

Avaliar a viabilidade de uma busca por fatorações de sete células para os três alvos da trilha Borromeana, usando o conjunto finito C de conjugados dos relatores com conjugadores de raio no máximo 3 e o conjunto D₂ = C C de produtos reduzidos de duas células.

## Domínio e procedimento

- |C| = 1.123, incluindo a identidade.
- |D₂| = 1.258.837.
- Índice integral de prefixos construído sobre D₂.
- Para cada alvo, amostrados 32 valores de c entre os 1.123 possíveis e 64 valores de p entre os 1.258.837 possíveis por c, totalizando 2.048 consultas por alvo.
- O validador verifica formato, contagens, consistência de testemunhas e um controle positivo sintético.

## Resultados certificados

| Alvo | Consultas | Pares candidatos | Acertos |
|---|---:|---:|---:|
| 0 | 2.048 | 851 | 0 |
| 1 | 2.048 | 853 | 0 |
| 2 | 2.048 | 851 | 0 |

Nenhuma testemunha de sete células foi encontrada na amostra. O controle positivo sintético foi recuperado (recovered=yes; comprimento do alvo 70), confirmando que a rotina reconhece o caso construído para teste.

Artefato: borromean_stage583av_c7_sample.json, GitHub Actions artifact ID 16939954975.  
Execução CI: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49672676590, concluída com sucesso.  
Commit da correção do parser: https://github.com/Gabihenri/teoria-dos-nos/commit/222f9870871c53cdb4c700338029c544fe34bb77.

## Limites lógicos

A amostra cobre apenas 32/1.123 escolhas de primeira célula c e 64/1.258.837 escolhas de p por c. Portanto, zero acertos não prova que os alvos não pertençam a C⁷, nem decide pertinência ao fecho normal completo. O controle positivo valida a capacidade de detectar uma testemunha sintética, não a completude da amostragem.

A conclusão desta etapa é estritamente de viabilidade: a implementação integral do índice e a validação passaram, mas a busca amostral não encontrou testemunhas.

## Próximo passo

A etapa seguinte deve melhorar a cobertura amostral de forma reprodutível e documentar a seleção dos índices (incluindo viés de ordenação lexicográfica), antes de qualquer inferência sobre ausência de fatoração. Uma eventual busca negativa continuará sendo apenas evidência limitada enquanto não houver cobertura exaustiva do domínio declarado.
