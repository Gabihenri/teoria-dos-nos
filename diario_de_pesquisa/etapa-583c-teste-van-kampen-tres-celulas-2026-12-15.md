# Etapa 583-C — teste de van Kampen com até três células nos sobreviventes de S4

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução [49643921397](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49643921397), concluída com sucesso.  
**Artefato:** `borromean-stage583c-three-cell-van-kampen-audit` (ID 16926789729; digest `sha256:1cff32eeff0de26c4e981af3279d15d6e96fd1052e9e8fb63bfbaf4f709dd45f`).

## Objetivo

Refinar os 684 candidatos que sobreviveram a todas as 3.168 representações válidas (G\to S_4), verificando se as imagens dos três relatores pertencem ao fecho normal por certificados explícitos de van Kampen com até três células.

## Método exato

Foram usados os 37 conjugadores reduzidos de comprimento no máximo 2 para cada célula. Para cada um dos três relatores e suas inversas, isso produz 222 conjugados orientados.

O dicionário de produtos ordenados de uma ou duas células contém 49.279 palavras distintas. Para testar até três células, uma palavra (W) é aceita se:
1. (W) já está no dicionário de uma ou duas células; ou
2. existe uma última célula (c) tal que (Wc^{-1}) pertence ao dicionário.

Assim, todos os produtos ordenados de até três conjugados permitidos são cobertos sem materializar uma tabela de milhões de palavras de três células.

## Resultado

Dos 684 sobreviventes de (S_4):
- 594 também são automorfismos de (F_3), certificados por Stallings;
- 90 não são sobrejetivos em (F_3);
- 2.052 imagens de relatores foram testadas (três por candidato);
- 213 imagens de cada relator, consideradas separadamente, admitem preenchimento no orçamento de três células;
- **nenhum dos 684 candidatos** tem simultaneamente as três imagens dos relatores certificadas no fecho normal dentro desse orçamento.

| Sinais | Candidatos | Automorfismos de (F_3) | Passam R1 | Passam R2 | Passam R3 | Passam os três |
|---|---:|---:|---:|---:|---:|---:|
| ((+,-,-)) | 228 | 198 | 198 | 0 | 15 | 0 |
| ((-,+,-)) | 228 | 198 | 15 | 198 | 0 | 0 |
| ((-,-,+)) | 228 | 198 | 0 | 15 | 198 | 0 |
| **Total** | **684** | **594** | **213** | **213** | **213** | **0** |

As 45 ocorrências que passam em dois relatores estão distribuídas em 15 por padrão; 549 passam em exatamente um relator e 90 não passam em nenhum. Nenhum mapa passa nos três.

## Auditoria metodológica da Etapa 571

A revisão identificou que a rotina histórica `inverse_map` usava (phi(w_i)), embora a equação da inversa exija (phi^{-1}(w_i)). Portanto, a parte do teste da Etapa 571 que afirmava verificar também as imagens pela aplicação inversa não é confiável.

A reauditoria independente do sentido direto, porém, examinou novamente os **151.959 mapas** da família completa e encontrou **zero** candidatos cujas três imagens de relatores pertencessem ao dicionário de até duas células. Assim, a conclusão negativa de duas células permanece sustentada pelo teste direto, sem depender da rotina incorreta de inversão.

O controle explícito usa a automorfia
[
phi(x_1)=x_1x_2x_1^{-1},\
phi(x_2)=x_3,\
phi(x_3)=x_1,
]
cuja inversa é
[
phi^{-1}(x_1)=x_3,quad
phi^{-1}(x_2)=x_3^{-1}x_1x_3,quad
phi^{-1}(x_3)=x_2.
]
A fórmula antiga não recupera (phi^{-1}(x_2)). Esse erro está registrado no novo certificado e não foi reutilizado na Etapa 583-C.

## Interpretação e limites

O resultado exclui a descida ao grupo apresentado apenas dentro do orçamento testado: conjugadores de célula de comprimento até 2 e produtos de até 3 conjugados de relatores. Não demonstra que as palavras não pertençam ao fecho normal completo, pois podem existir diagramas de van Kampen com mais células ou conjugadores maiores.

A etapa também não classifica automorfismos gerais do grupo de Borromeu, nem demonstra transporte periférico ou homeomorfismo dos complementos.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583c_three_cell_van_kampen_audit.py`.
- Workflow: `.github/workflows/borromean-stage583c-three-cell-van-kampen-audit.yml`.
- Entradas: artefatos das execuções `49638601743` (Etapa 582), `49641941291` (Etapa 583) e `49642903414` (Etapa 583-A), além da apresentação da Etapa 329.
- CI: run `49643921397`, job `verify`, success.

## Próximo passo

Aumentar o orçamento para quatro células com busca meet-in-the-middle e poda por comprimento, preservando certificados explícitos e mantendo separados os resultados necessários, suficientes e inconclusivos.
