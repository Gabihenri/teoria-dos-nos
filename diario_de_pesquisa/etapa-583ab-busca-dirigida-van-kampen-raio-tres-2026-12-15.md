# Etapa 583-AB — busca dirigida exata de Van Kampen em três células, raio 3

**Data:** 15/12/2026  
**Branch:** `main`  
**CI:** [execução 49662680809](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49662680809), concluída com sucesso.  
**Artefato:** `borromean-stage583ab-directed-vankampen-radius3`, ID `16938095113`.

## Objetivo

Testar as 45 terceiras imagens de relatores isoladas na Etapa 583-Y por uma busca dirigida que evite construir o produto completo (D_3). Os alvos foram reconstruídos a partir dos artefatos originais das Etapas 582, 583-A, 583-D, 583-F e 583-Y.

## Reconstrução dos alvos

Para cada um dos 45 mapas, foram recalculadas as imagens dos três geradores pela convenção exata da Etapa 583-Y. As três imagens de relatores foram então reconstruídas por substituição e redução livre. O script conferiu:
- os comprimentos das três imagens contra os comprimentos registrados no certificado 583-Y;
- que a máscara de preenchimento até quatro células tinha exatamente uma posição ausente;
- que o índice da posição ausente coincidia com o relator que a Etapa 583-Y selecionara;
- que cada mapa pertencia às listas de sobreviventes em (S_5) e de automorfismos de (F_3).

Foram reconstruídos 45 alvos, 15 por padrão de sinais. Todas as palavras-alvo têm comprimento reduzido 26.

## Método de busca

Seja (C) o conjunto formado pela identidade e pelas células orientadas distintas
[
c r^{\pm1}c^{-1},
]
em que (r\in\{R_1,R_2,R_3\}) e o conjugador (c) tem comprimento reduzido no máximo 3.

A enumeração produziu:
- 187 conjugadores reduzidos, incluindo a identidade;
- 1.122 células orientadas antes da inclusão da identidade;
- (|C|=1.123);
- comprimento máximo de uma palavra-célula igual a 16.

Para testar (w\in C^3), percorrem-se os pares ((a,b)\in C^2) e calcula-se
[
c=\operatorname{red}((ab)^{-1}w).
]
A pertinência de (c) em (C) é decidida por consulta exata em tabela hash com chaves que codificam as palavras, sem usar hash como critério de igualdade. Uma poda por prefixo usa a condição necessária de comprimento para evitar construir complementos que já excederiam o comprimento máximo 16.

O limite bruto é (1.123^2=1.261.129) pares por alvo. Não se materializam (D_2) ou (D_3).

## Resultados

| Padrão de sinais | Alvos | Encontrados em (C^3) | Não encontrados |
|---|---:|---:|---:|
| ((+1,-1,-1)) | 15 | 0 | 15 |
| ((-1,+1,-1)) | 15 | 0 | 15 |
| ((-1,-1,+1)) | 15 | 0 | 15 |
| **Total** | **45** | **0** | **45** |

A CI também executou 31 controles positivos sintéticos, recuperando e verificando as fatorações, e um controle negativo: uma palavra de comprimento 49, impossível de ser produto de três células de comprimento máximo 16. Todos os controles passaram.

## Interpretação e comparação com a Etapa 583-Y

Nenhuma das 45 terceiras imagens admite fatoração em até três células de raio de conjugador 3, dentro do conjunto (C^3).

Este resultado **não é uma extensão monotônica** da Etapa 583-Y: a etapa anterior permitia até seis células com conjugadores de raio 2; esta permite até três células com raio 3. São regiões diferentes do espaço de busca. Portanto, os dois resultados não devem ser combinados como se um dominasse o outro.

O resultado negativo não prova não-pertença ao fecho normal completo. Uma fatoração pode exigir quatro ou mais células, conjugadores maiores, ou ambos. Também não conclui nada, por si só, sobre preservação periférica, realização geométrica ou existência de homeomorfismo do complemento de Borromeu.

## Reprodutibilidade

- Preparação, reconstrução e certificado: `scripts/borromean_stage583ab_prepare_finalize.py`.
- Busca C++: `scripts/borromean_stage583ab_directed_vankampen.cpp`.
- Workflow: `.github/workflows/borromean-stage583ab-directed-vankampen.yml`.
- Certificado JSON completo, incluindo as 45 palavras-alvo, hashes SHA-256 dos cinco artefatos de origem e resultados individuais: artefato CI `16938095113`.

A execução CI `49662680809` concluiu com sucesso. As etapas de download dos cinco artefatos, reconstrução dos alvos, compilação, busca, validação do certificado e upload do resultado foram aprovadas.

## Próximo passo

A próxima etapa deve escolher uma ampliação que não repita simplesmente a enumeração de pares: por exemplo, busca dirigida em quatro células com raio 3, usando particionamento (C^2\cdot C^2) e limites de comprimento/prefixo. Antes da execução integral, devem ser medidos o custo, a memória e a recuperação de testemunhos em controles positivos.
