# Etapa 583-AA — busca dirigida exata de três células

**Data:** 15/12/2026  
**Branch:** `main`  
**Estado:** protótipo exato e controles locais aprovados; homologação da CI pendente.

## Objetivo

Desenvolver uma alternativa à materialização integral de (D_3), para verificar se uma palavra-alvo (w) admite fatoração em até três células orientadas de raio de conjugador 3.

## Redução algorítmica

Seja (C) o conjunto de células orientadas distintas, acrescido da identidade. A pergunta é se existe (a,b,c\in C) com
[
w=abc
]
em (F_3). Para cada par ((a,b)\in C^2), calcula-se
[
c=\operatorname{red}((ab)^{-1}w)
]
e consulta-se a pertinência de (c) em uma tabela hash exata de (C). A redução livre é aplicada em cada concatenação; as palavras são codificadas sem hash probabilístico como chaves de bytes. Se houver solução, o algoritmo pode devolver o testemunho ((a,b,c)).

Com 1.123 elementos em (C), incluindo a identidade, o limite bruto é
[
|C|^2=1.261.129
]
pares por alvo. Não se constrói (D_2) nem (D_3).

## Controles locais

Compilação: `g++ -O3 -std=c++17 -Wall -Wextra -pedantic`.

| Controle | Resultado |
|---|---:|
| Conjugadores reduzidos até raio 3 | 187 |
| Células orientadas antes da deduplicação | 1.122 |
| Células distintas + identidade | 1.123 |
| Testes positivos com fatoração construída e testemunho recuperado | 31/31 |
| Palavra negativa de comprimento 49 | rejeitada |

O controle negativo é válido porque cada célula tem comprimento no máximo 16; produto de três células não pode ter comprimento reduzido maior que 48. O verificador rejeitou a palavra (x_1^{49}).

O processo local terminou com código de saída 0. O limite de 1.261.129 pares por alvo foi confirmado.

## Limites desta etapa

- Os 45 alvos reais da Etapa 583-Y ainda não foram testados pelo novo algoritmo.
- Os 31 casos positivos são controles sintéticos construídos a partir de células, não candidatos da pesquisa.
- A busca é exata apenas para (C^3), isto é, até três células com conjugadores de comprimento reduzido no máximo 3.
- Não decide a pertença ao fecho normal completo.
- Um resultado negativo em (C^3) não exclui preenchimentos com mais células ou conjugadores maiores.

## Arquivos

- `scripts/borromean_stage583aa_directed_vankampen.cpp`
- `.github/workflows/borromean-stage583aa-directed-vankampen.yml`

A CI foi adicionada para recompilar o código e repetir os controles. Na consulta de status feita ao registrar esta etapa, ainda não havia execução associada ao novo commit; portanto, a homologação por CI permanece pendente.

## Próximo passo

Integrar os 45 alvos reais da Etapa 583-Y como entrada reproduzível, preservar as palavras-testemunho quando houver preenchimento e executar a busca dirigida (C^3). A origem de cada alvo deve ser recalculada a partir dos artefatos de candidatos e dos mapas, e não transcrita manualmente.
