# Etapa 583-X — auditoria de Van Kampen até seis células

**Data:** 15/12/2026  
**Branch:** `main`  
**CI:** [execução 49660727873](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49660727873), concluída com sucesso.  
**Artefato:** `borromean-stage583x-six-cell-van-kampen-audit`, ID 16936721461.

## Objetivo

Reconciliar a família de 684 candidatos que sobreviveu aos testes completos em (S_4) com a separação de 72 candidatos em (S_5), e ampliar a busca de Van Kampen para os candidatos mais difíceis que ainda sobreviveram a (S_5).

A extensão para cinco e seis células foi aplicada somente aos 18 sobreviventes cujas três imagens de relatores não tinham preenchimento na busca de até quatro células. Os outros 594 sobreviventes já possuíam pelo menos uma imagem de relator preenchível no orçamento de quatro células; não foram ampliados nesta etapa.

## Reconciliação dos 684 candidatos

A partição por padrão de sinais é:

| Padrão ((arepsilon_1,arepsilon_2,arepsilon_3)) | S4 sobreviventes | Separados em S5 | Sobreviventes S5 |
|---|---:|---:|---:|
| ((+1,-1,-1)) | 228 | 24 | 204 |
| ((-1,+1,-1)) | 228 | 24 | 204 |
| ((-1,-1,+1)) | 228 | 24 | 204 |
| **Total** | **684** | **72** | **612** |

O cruzamento com o certificado de Stallings da Etapa 583-A confirma que os 72 separados em (S_5) são não-sobrejetivos como endomorfismos de (F_3). Entre os 612 que sobrevivem a (S_5), há 594 automorfismos de (F_3) e 18 endomorfismos não-sobrejetivos.

## Reauditoria das quatro células

O verificador reconstrói a família de 684 candidatos a partir dos arquivos de entrada e calcula as imagens de (R_1,R_2,R_3). O resultado reproduz exatamente os histogramas da Etapa 583-D:

| Padrão de sinais | Máscara | Quantidade |
|---|---|---:|
| ((+1,-1,-1)) | 100 | 183 |
|  | 101 | 15 |
|  | 000 | 30 |
| ((-1,+1,-1)) | 010 | 183 |
|  | 110 | 15 |
|  | 000 | 30 |
| ((-1,-1,+1)) | 001 | 183 |
|  | 011 | 15 |
|  | 000 | 30 |

A máscara indica quais imagens de relatores pertencem ao conjunto de produtos de até quatro células permitidas. A máscara 000 significa que nenhuma das três imagens foi preenchida nesse orçamento.

Os 72 candidatos separados em (S_5) estão todos na classe 000. Os 612 sobreviventes de (S_5) repartem-se em:
- 549 candidatos com exatamente uma imagem de relator preenchível em até quatro células;
- 45 candidatos com exatamente duas imagens preenchíveis;
- 18 candidatos com nenhuma imagem preenchível.

Não há candidato com as três imagens preenchíveis nesse orçamento.

## Extensão exata para cinco e seis células

Os 18 candidatos restantes são precisamente os 18 endomorfismos não-sobrejetivos de (F_3) que sobreviveram a (S_5), seis por padrão de sinais.

A busca utiliza:
- 222 células orientadas, conjugados de (R_1,R_2,R_3) e seus inversos;
- conjugadores de célula com comprimento reduzido no máximo 2;
- (D_2), conjunto de produtos de zero a duas células, com 49.279 palavras reduzidas distintas;
- (D_3), conjunto de produtos de zero a três células, com 10.889.335 palavras reduzidas distintas.

As fatorações são exatas:
- até quatro células: (D_2D_2);
- até cinco células: (D_2D_3);
- até seis células: (D_3D_3).

A busca de seis células usa indexação por comprimento e prefixo. Se (A) é o primeiro fator e (W) o alvo, então
[
|A^{-1}W|=|A|+|W|-2,operatorname{lcp}(A,W).
]
A condição necessária sobre o comprimento do complemento fornece o limite inferior de prefixo. Ela elimina apenas pares impossíveis; os pares restantes são conferidos por igualdade exata de palavras compactadas em 128 bits. Testes internos de ida e volta da codificação e de produtos positivos conhecidos foram aprovados.

### Resultado dos 18 candidatos

Foram testadas 54 imagens de relatores em cada um dos dois novos orçamentos:

| Orçamento | Imagens de relatores preenchíveis | Candidatos com ao menos uma imagem preenchível |
|---|---:|---:|
| Até 4 células | 0 de 54 | 0 de 18 |
| Até 5 células | 0 de 54 | 0 de 18 |
| Até 6 células | 0 de 54 | 0 de 18 |

Portanto, nenhum dos 18 candidatos apresenta sequer uma imagem de relator que admita preenchimento com até seis células, sob o limite de comprimento 2 para os conjugadores das células.

## Interpretação

A Etapa 583-X reforça a separação entre duas famílias:
1. Os 594 automorfismos de (F_3) que sobrevivem a (S_5), mas para os quais a busca de quatro células ainda não preenche simultaneamente os três relatores.
2. Os 18 endomorfismos não-sobrejetivos de (F_3) que sobrevivem a (S_5), mas cujas três imagens de relatores continuam sem preenchimento até seis células.

O segundo grupo é agora excluído de qualquer certificado de descida que esteja dentro do orçamento examinado. Isso **não** demonstra que as imagens não pertençam ao fecho normal completo dos relatores. Também não decide se algum desses mapas induz um endomorfismo do grupo de Borromeu.

## Limitações

- O limite de comprimento dos conjugadores de célula permanece 2.
- Os testes de cinco e seis células foram feitos apenas nos 18 candidatos com máscara 000 em quatro células.
- Os 594 automorfismos de (F_3) não foram ampliados para cinco ou seis células.
- Falha em um orçamento finito não é prova de não pertencimento ao fecho normal completo.
- Não há classificação de automorfismos do grupo, levantamento periférico completo nem homeomorfismo ambiente construído.

## Reprodutibilidade

- Preparação e reconciliação: `scripts/borromean_stage583x_prepare_finalize.py`.
- Verificador exato: `scripts/borromean_stage583x_six_cell_van_kampen.cpp`.
- Workflow: `.github/workflows/borromean-stage583x-six-cell-van-kampen.yml`.
- Entradas: artefatos das Etapas 582, 583-A, 583-D e 583-F.
- Certificado: `certificados/borromean_stage583x_six_cell_van_kampen_audit.json`.
- CI: run `49660727873`, job `verify`, success.

## Próximo passo

A linha de investigação mais informativa é ampliar seletivamente os preenchimentos dos 594 automorfismos de (F_3), começando pelos 45 que já preenchem duas imagens de relatores em quatro células. Para esses candidatos, basta procurar a terceira imagem, sem repetir as duas fatorações positivas. Em paralelo, os 18 endomorfismos não-sobrejetivos devem permanecer separados, pois o resultado até seis células ainda é limitado e não decide a descida ao quociente.
