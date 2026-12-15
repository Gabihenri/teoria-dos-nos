# Etapa 583-B — filtro estrito de conjugação dos relatores

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução [49643403257](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49643403257), concluída com sucesso.  
**Artefato:** `borromean-stage583b-strict-relator-conjugacy-filter` (ID 16927233950).

## Pergunta

Entre os 3.626 mapas que a Etapa 583-A certificou como automorfismos do grupo livre (F_3), algum preserva a apresentação de Wirtinger do enlace de Borromeu por uma permutação estrita das classes de conjugação dos três relatores?

## Critério

Seja (G=F_3/N), onde (N) é o fecho normal de (R_1,R_2,R_3). Para cada automorfismo livre (phi), substituímos as imagens dos geradores em cada relator. O filtro aceita somente quando as três palavras (phi(R_i)) são, individualmente, conjugadas em (F_3) a algum (R_j^{pm1}), e a correspondência dos três índices é bijetiva.

Esse critério é suficiente: nesse caso, (phi) permuta as classes de conjugação dos relatores e, portanto, preserva (N), induzindo um automorfismo do grupo apresentado.

O critério não é necessário. Uma automorfia do grupo apresentado pode enviar um relator a um produto de conjugados dos relatores sem que esse produto seja conjugado a um único relator.

## Resultado

| Padrão de sinais | Automorfismos livres testados | Passam no critério estrito |
|---|---:|---:|
| ((+,-,-)) | 1.184 | 0 |
| ((-,+,-)) | 1.258 | 0 |
| ((-,-,+)) | 1.184 | 0 |
| **Total** | **3.626** | **0** |

A auditoria foi executada sobre os índices de candidatos certificados pela Etapa 583-A, usando as palavras-relator da apresentação explícita da Etapa 329. Controles positivos verificam a identidade e os dois ciclos cíclicos não assinados; um controle negativo verifica uma aplicação que não satisfaz o critério.

## Interpretação e limites

- Nenhum dos 3.626 automorfismos livres examinados preserva os relatores por uma permutação individual de suas classes de conjugação.
- Isso elimina apenas essa forma estrita de levantamento para a família de conjugadores de raio 2.
- Não prova que esses mapas não preservem o fecho normal: a imagem de um relator ainda pode ser um produto de conjugados dos relatores.
- Não classifica automorfismos gerais do grupo de Borromeu, nem estabelece transporte dos pares periféricos ou homeomorfismo dos complementos.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583b_strict_relator_conjugacy_filter.py`.
- Workflow: `.github/workflows/borromean-stage583b-strict-relator-conjugacy-filter.yml`.
- Entrada Stage 582: artefato da execução `49638601743`.
- Certificado Stallings Stage 583-A: artefato da execução `49642903414`.
- Certificado Stage 583-B: artefato `16927233950`, digest `sha256:a0b41e2d13d94f9cc2ef35851a78d538449fd5b94d44cf6540e8f64824ebcd57`.

## Próximo passo

Testar a pertinência das imagens dos relatores ao fecho normal por certificados explícitos de van Kampen, ampliando o orçamento com poda segura. A falha deste filtro estrito não deve ser convertida em alegação de não-descida.
