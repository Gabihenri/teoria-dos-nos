# Etapa 583-E — auditoria independente do certificado de quatro células

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49646047200](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49646047200), concluída com sucesso.  
**Artefato:** `borromean-stage583e-independent-four-cell-certificate-audit` (ID 16930480702; SHA-256 do ZIP: `643c6276b234421ea7c482be624d97d598c58131d6b0342227557d2d1873150d`).

## Objetivo

Realizar uma auditoria independente do certificado produzido na Etapa 583-D, conciliando os 684 sobreviventes de (S_4), a classificação por padrões de sinais, as contagens de pertinência limitadas e os testemunhos explícitos armazenados.

Esta etapa não repete os 101.120.508 probes da busca meet-in-the-middle. Ela verifica de modo independente a estrutura do certificado, reconstrói as imagens dos relatores para os exemplos testemunhados e confirma as igualdades de palavras fornecidas pelos preenchimentos.

## Verificações

- Os 684 candidatos da Etapa 583-D foram reconciliados com as listas de sobreviventes das Etapas 582 e 583.
- Os 594 automorfismos de (F_3) foram reconciliados com a classificação de Stallings da Etapa 583-A; os outros 90 não são sobrejetivos em (F_3).
- As 2.052 imagens de relatores foram reconciliadas.
- A partição dos resultados foi conferida separadamente nos três padrões de sinais.
- Os seis preenchimentos positivos armazenados no certificado foram reconstruídos: a imagem do relator coincide com a palavra-alvo registrada e o produto reduzido das células conjugadas é exatamente essa palavra.
- Foram confirmados os parâmetros combinatórios da busca original: 222 células orientadas, dicionário com 49.279 palavras, limite de quatro células e 101.120.508 probes.

## Resultado

| Padrão de sinais | Candidatos | Automorfismos de (F_3) | Máscaras de aprovação |
|---|---:|---:|---|
| ((+,-,-)) | 228 | 198 | 101: 15; 100: 183; 000: 30 |
| ((-,+,-)) | 228 | 198 | 010: 183; 000: 30; 110: 15 |
| ((-,-,+)) | 228 | 198 | 001: 183; 000: 30; 011: 15 |

As máscaras registram, na ordem, se as imagens de (R_1,R_2,R_3) passam no orçamento de quatro células. No total, 213 imagens de cada relator passam individualmente, mas nenhum candidato passa simultaneamente nos três.

**Os seis testemunhos positivos foram verificados novamente.** O CI da Etapa 583-E concluiu com sucesso e publicou o certificado de auditoria.

## Limites

Esta auditoria confirma a consistência interna do certificado 583-D e dos seis testemunhos guardados; não reexecuta a busca completa de 101.120.508 consultas. A conclusão matemática continua limitada a conjugadores de células de comprimento reduzido até 2 e produtos de até quatro células.

Não encontrar preenchimento nesse orçamento não demonstra não-pertinência no fecho normal completo. Também não classifica automorfismos gerais do grupo de Borromeu nem estabelece transporte periférico ou homeomorfismo geométrico.

## Reprodutibilidade

- Verificador independente: `scripts/borromean_stage583e_independent_four_cell_certificate_audit.py`.
- Workflow: `.github/workflows/borromean-stage583e-independent-four-cell-certificate-audit.yml`.
- Entrada principal: artefato da Etapa 583-D, run `49644483622`.
- Entradas auxiliares: Etapas 582, 583 e 583-A.
- CI: run `49646047200`, job `verify`, success.

## Próximo passo

Antes de ampliar o raio dos conjugadores de célula, estimar o crescimento do dicionário e escolher uma estratégia de indexação que mantenha a busca exaustiva verificável. Em paralelo, avaliar uma implementação compilada para a enumeração de quocientes finitos maiores, sem iniciar uma busca cujo custo não esteja previamente estimado.
