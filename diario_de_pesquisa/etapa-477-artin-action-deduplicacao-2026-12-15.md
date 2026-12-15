# Etapa 477 — deduplicação exata pela ação fiel de Artin — 15/12/2026

## Pergunta

Quantas palavras de conjugador enumeradas nas etapas 474–476 representam efetivamente elementos distintos de \(B_n\)? A enumeração lexical conta palavras, não elementos do grupo.

## Método

Implementar a representação de Artin \(B_n\to\operatorname{Aut}(F_n)\), com \(F_n=\langle x_1,\ldots,x_n\rangle\):
\[
\sigma_i(x_i)=x_ix_{i+1}x_i^{-1},\qquad
\sigma_i(x_{i+1})=x_i,
\]
e os demais geradores livres fixos. A imagem de \(\sigma_i^{-1}\) é calculada pela automorfia inversa. Cada imagem de gerador livre é armazenada como palavra livre reduzida; a composição é exata.

A fidelidade da representação de Artin implica que duas tranças têm a mesma assinatura se, e somente se, suas automorfias coincidem. Assim, assinaturas idênticas deduplicam palavras que representam o mesmo elemento de trança, sem recorrer a heurística numérica.

## Testes

- Cancelamento \(\sigma_i\sigma_i^{-1}=1\) em ambas as ordens.
- Comutação \(\sigma_i\sigma_j=\sigma_j\sigma_i\) para \(|i-j|>1\).
- Relação de Yang–Baxter \(\sigma_i\sigma_{i+1}\sigma_i=\sigma_{i+1}\sigma_i\sigma_{i+1}\).
- Enumeração de todas as palavras até comprimento quatro para as larguras presentes nas testemunhas da Etapa 470.
- Contabilidade: palavras brutas = elementos distintos + representações duplicadas.

## Fundamentação bibliográfica

Artin provou que a representação dos grupos de tranças por automorfismos do grupo livre é fiel. Uma fonte de referência acessível é Shpilrain, *Representing braids by automorphisms* (2002), que apresenta uma prova simples da fidelidade da representação padrão: https://arxiv.org/abs/math/0203167. A ação explícita também é descrita em Marin, *On the representation theory of braid groups* (2013): https://ambp.centre-mersenne.org/article/AMBP_2013__20_2_193_0.pdf.

Birman, Ko e Lee (1998) tratam os problemas da palavra e da conjugação por formas normais no grupo de tranças: https://www.math.columbia.edu/~jb/bkl-newpres.pdf. A presente etapa não substitui esses algoritmos de conjugação; resolve apenas a igualdade de elementos entre uma lista finita de palavras curtas.

## Limitações

O limite de comprimento quatro é finito. A etapa não calcula classes de conjugação, não minimiza sobre toda a classe de conjugação e não inclui movimentos de Markov. As palavras-imagem no grupo livre podem crescer rapidamente com o comprimento das tranças.

**Status:** homologada; resultados certificados abaixo.


## Resultado homologado

**CI:** PASS — [workflow 49547299788](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49547299788), job 152551837787.

A ação de Artin foi verificada por cancelamento de geradores inversos, comutação de geradores distantes e relação de Yang–Baxter. As imagens no grupo livre são reduzidas exatamente; pela fidelidade da representação de Artin, assinaturas iguais identificam o mesmo elemento de trança.

| Fios | Palavras brutas | Elementos distintos | Representações duplicadas | Fração duplicada |
|---:|---:|---:|---:|---:|
| 2 | 31 | 9 | 22 | 70,97% |
| 3 | 341 | 115 | 226 | 66,28% |
| 4 | 1.555 | 469 | 1.086 | 69,84% |

O dado mais importante é que a enumeração bruta de conjugadores até comprimento quatro superestima em cerca de dois terços o número de elementos de trança efetivamente distintos. Assim, uma futura otimização deve deduplicar antes de executar avaliações caras do colchete e do perfil DP.

Certificado: [borromean_stage477_artin_action_deduplication.json](../certificados/borromean_stage477_artin_action_deduplication.json).

**Limitação:** a etapa deduplica elementos de trança, não classes de conjugação. Não resolve o problema de conjugação e não inclui estabilização/desestabilização de Markov.
