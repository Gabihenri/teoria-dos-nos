# Etapa 583-L — teste do quociente PSL(2,8)

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49650011794](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49650011794), concluída com sucesso.  
**Artefato:** `borromean-stage583l-psl28-candidate-obstructions` (ID 16931178178).

## Objetivo

Testar os 612 candidatos que sobreviveram a (S_5), (S_6) e (GL(3,2)) em outro grupo simples que não é subgrupo de (S_6): (PSL(2,8)), de ordem 504.

Como o corpo (mathbb F_8) tem característica 2, (PSL(2,8)=PGL(2,8)). O grupo foi construído por matrizes (2\times2) invertíveis sobre (mathbb F_8), módulo escalares, com ação fiel na reta projetiva de nove pontos.

## Enumeração exata

A primeira relação exige que a imagem de (m_1) centralize (bc^{-1}b^{-1}c). Para cada par ((b,c)), o algoritmo percorreu esse centralizador e testou as duas relações restantes. Em seguida, reduziu os homomorfismos por conjugação simultânea, preservando a trivialidade de todas as palavras.

## Resultado

| Quantidade | Resultado |
|---|---:|
| Ordem de (PSL(2,8)) | 504 |
| Grau da ação fiel | 9 |
| Pares ((b,c)) examinados | 254.016 |
| Triplos que satisfazem a condição de centralizador | 4.286.520 |
| Homomorfismos válidos | 1.057.896 |
| Homomorfismos não abelianos | 1.020.600 |
| Homomorfismos abelianos | 37.296 |
| Órbitas por conjugação simultânea | 2.634 |
| Pares candidato–órbita testados | 1.612.008 |

**Nenhum dos 612 candidatos foi separado por (PSL(2,8)).** Todos sobreviveram às 2.634 órbitas, que cobrem os 1.057.896 homomorfismos válidos.

A CI reconstruiu independentemente o corpo (mathbb F_8), a multiplicação matricial, a ação fiel na reta projetiva, os inversos e os relatores. Também reavaliou os três relatores de todos os candidatos em todas as órbitas.

## Interpretação e limites

Os 612 candidatos sobrevivem aos testes em (S_5), (S_6), (GL(3,2)\cong PSL(2,7)) e (PSL(2,8)). Isso é evidência finita mais ampla, mas não prova que as imagens dos relatores pertençam ao fecho normal completo.

Nenhuma conclusão sobre automorfismos do grupo, preservação periférica ou homeomorfismo geométrico é estabelecida.

## Reprodutibilidade

- Preparação: `scripts/borromean_stage583l_prepare_candidates.py`.
- Verificador C++: `scripts/borromean_stage583l_psl28_candidate_test.cpp`.
- Workflow: `.github/workflows/borromean-stage583l-psl28-candidate-test.yml`.
- Entradas: artefatos das Etapas 582 e 583-F.
- CI: run `49650011794`, job `verify`, success.
- Certificado: `certificados/borromean_stage583l_psl28_candidate_obstructions.json`.

## Próximo passo

Testar (PSL(2,11)), de ordem 660 e ação fiel de grau 12. Sua construção por matrizes sobre (mathbb F_{11}), com determinante em classe quadrática apropriada, permite uma nova enumeração exata por centralizadores.
