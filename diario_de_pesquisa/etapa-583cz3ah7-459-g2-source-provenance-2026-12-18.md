# Etapa 583-CZ.3-AH.7.459 — proveniência da figura G2 e requisitos de reconstrução independente

**Data:** 18/12/2026  
**Branch:** `research/ah7-459-g2-source-provenance`  
**Base:** `main` em `f41ed6db5c4a1ad3dd315d4bfb01298cd037fcc7`.

## 1. Verificação da fonte primária

Reaberta a página oficial do trabalho arXiv:2606.22410v1 e inspecionada a renderização integral HTML. O local pertinente é a Proposição 5.12, subseção 5.6, item G2. A renderização textual apresenta a explicação da transformação e a ilustração L=3 como imagens inline sem legenda combinatória.

O texto primário confirma:
- (z_L) e (z_R) são cruzamentos terminais distintos quando (Lgeq3);
- em cada extremidade ocorre um deslizamento (R3) seguido de remoção (R1);
- insere-se depois um par cancelável (R2) de sinais ((s,-s));
- após reindexação, há (L-1) sinais (s) e um sinal (-s).

Esses fatos são afirmações textuais do artigo, não uma transcrição dos cruzamentos da imagem.

## 2. Auditoria de proveniência dos arquivos-fonte

Foram tentados os endpoints públicos usuais de source/e-print do arXiv para a versão v1. Nesta sessão, as tentativas não entregaram o pacote-fonte. Logo, o inventário de arquivos TeX e figuras permanece **desconhecido**.

É essencial não converter indisponibilidade técnica em evidência de inexistência: não concluímos que os autores não tenham enviado TeX, SVG, PDF vetorial ou arquivos de figuras.

Um catálogo secundário (SciXplorer) registra o comentário editorial de que o trabalho tem texto principal de 54 páginas, apêndice de 7 páginas e 17 painéis de figuras. Esse metadado não identifica os nomes nem o conteúdo dos arquivos do pacote-fonte e não foi usado como evidência geométrica.

## 3. Dados mínimos para reconstrução independente

Para validar uma transcrição figura→PD sem circularidade, precisamos obter:
1. desenho vetorial original ou arquivo de figura em resolução suficiente;
2. identificação estável dos cruzamentos;
3. quatro semiarcos incidentes em cada cruzamento;
4. ordem cíclica dos quatro semiarcos;
5. designação over/under;
6. orientação de cada ramo;
7. emparelhamento dos extremos e convenção de colagem da fronteira do disco;
8. correspondência dos cruzamentos e ramos entre painéis;
9. discos de suporte dos movimentos e suas vizinhanças;
10. confirmação de que as isotopias são relativas à fronteira do disco de implantação.

Sem esses dados, qualquer PD produzido apenas a partir do ledger externo seria uma reprodução da hipótese externa, não uma leitura independente da fonte.

## 4. Decisão

**Demonstrado nesta etapa:** o conteúdo textual de G2 e a localização da ilustração L=3 na Proposição 5.12.

**Não demonstrado:** existência ou inexistência de fonte TeX/vetorial recuperável; correspondência entre os desenhos e os três PDs de Barnett; validade ou invalidade da objeção geométrica.

A objeção externa continua em estado **não resolvido**. O próximo passo de maior valor é obter o pacote-fonte por uma via alternativa legítima ou solicitar aos autores esclarecimento direto sobre a figura e sua codificação de cruzamentos.

## 5. Artefatos e CI

- `data/g2_source_provenance_AH7_459.json`
- `scripts/verify_g2_source_provenance_AH7_459.py`
- `scripts/tests/test_g2_source_provenance_AH7_459.py`
- workflow dedicado;
- este diário e índice.

O verificador protege as fronteiras epistêmicas: não permite tratar fonte não recuperada como inexistente, nem converter correspondência não resolvida em confirmação ou refutação.
