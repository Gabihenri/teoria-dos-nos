# Etapa 583-CZ.3-AH.7.497 — limite inferior e optimalidade em largura fixa

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão
A AH.496 fornece uma codificação reversível para caixas finitas de vetores inteiros. Esta etapa determina o limite inferior universal de bits para qualquer codificação binária injetiva de comprimento fixo e compara-o com a codificação mista.

## Teorema
Para um conjunto finito de cardinalidade \(N\), uma codificação injetiva em palavras binárias de comprimento fixo \(L\) exige \(2^L\ge N\), logo \(L\ge\lceil\log_2N\rceil\). É consequência direta da contagem das palavras possíveis.

Para a caixa com limites \(M_i\), \(N=\prod_i(M_i+1)\). A AH.496 cobre exatamente os inteiros \(0,\ldots,N-1\). O inteiro pode ser representado com \(\lceil\log_2N\rceil\) bits (com convenção de zero bits apenas para o conjunto unitário, ou um bit em formatos byte/bit endereçáveis). Assim, atinge o limite inferior de comprimento fixo.

## Verificação
O verificador percorre caixas pequenas, calcula cardinalidade, maior código, largura mínima e confirma que a imagem é o intervalo completo. Inclui casos com cardinalidade potência de dois e não potência de dois, e caixa unitária.

## Estado
Demonstração combinatória analítica registrada. CI e testes da implementação pendentes.

## Limites
A optimalidade vale somente para códigos binários injetivos de comprimento fixo para o domínio especificado. Não implica menor JSON/CSV, menor tamanho gzip, optimalidade de códigos variáveis, nem existência de redundância explorável entre coordenadas. Não se trata de invariante topológico.


## Homologação computacional

- Workflow: [50125565269](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50125565269) — concluído com sucesso.
- Job `fixed-width-bound`: verificador, resumo, publicação do artefato e testes unitários concluídos com sucesso.
- Artefato: `ah497-fixed-width-bound`, ID `17148582777`, SHA-256 `ec3bb83246648606ef94c512d7ed7c3e4b030d2f5fa5bfce4630f42be85d811b`.
- Escopo da homologação: caixas finitas enumeradas e implementação do limite de largura fixa. A prova geral é o argumento de cardinalidade registrado acima.
