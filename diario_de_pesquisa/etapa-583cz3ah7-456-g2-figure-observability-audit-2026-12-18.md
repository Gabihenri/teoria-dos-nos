# Etapa 583-CZ.3-AH.7.456 — auditoria de observabilidade da prancha G2, L=3

**Data:** 18/12/2026  
**Branch:** `research/ah7-456-g2-figure-observability-audit`  
**Fonte:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, página impressa 46, PDF índice zero-based 45.

## 1. Inspeção direta da prancha

A página foi aberta diretamente no PDF oficial. A prancha é organizada em três linhas por duas colunas, totalizando seis renderizações. A leitura sequencial distingue quatro estados topológicos ilustrados:
- P1: estado inicial, palavra residual ((s,s,s));
- P2: resultado de (2R3), ainda ((s,s,s));
- P3: repetição do estado anterior como entrada visual da etapa (2R1);
- P4: resultado de (2R1), com um crossing residual ((s));
- P5: repetição desse estado como entrada da etapa (R2);
- P6: resultado de (R2), palavra ((-s,s,s)).

Assim, seis desenhos não significam seis estados distintos: P3 e P5 funcionam como painéis repetidos de transição. A sequência visual é consistente com (2R3\to2R1\to R2).

## 2. Observações diretamente visíveis

A prancha mostra dois fios externos aproximadamente verticais, ambos com setas dirigidas para cima na imagem, e uma trajetória central sinuosa com setas de orientação. As regiões destacadas em verde localizam alterações nos dois extremos nas primeiras duas transições e a região do twist residual na última.

Essas observações são descrições visuais de alto nível. Não atribuem identificadores persistentes aos crossings.

## 3. Confronto com a transcrição externa

A main contém `data/carmi_cohen_g2_external_port_transcription_L3.json`, explicitamente atribuída a Caleb Barnett e marcada como importação externa. Ela inclui sete crossings, incidências e pares over/under. Seu próprio caveat afirma que a figura não foi redesenhada independentemente neste repositório.

A comparação da prancha original permite conferir a sequência dos estados e a organização geral, mas não basta para validar cada incidência, cada par over/under ou o sistema de rotação do mapa importado. Nesta etapa, portanto, a transcrição externa continua sendo uma hipótese de trabalho com proveniência identificada, não uma confirmação independente.

## 4. Limites de observabilidade

A prancha não fornece, por si só, uma lista textual de crossing IDs, semiarcos, incidências ou um PD code. Os desenhos esquemáticos e as setas não bastam para produzir uma tabela combinatória completa auditável sem ambiguidade. Não foi atribuído qualquer código PD novo.

Consequentemente, continuam não certificados:
- o shadow global completo;
- a ordem cíclica dos quatro semiarcos em cada um dos sete crossings;
- a conectividade exata entre os 28 portos locais e os quatro portos da fronteira;
- a tabela over/under independente;
- os discos de suporte formais de cada movimento;
- a isotopia relativa à fronteira obtida por certificado computacional.

## 5. Artefatos e CI

- `data/g2_l3_figure_observability_L3.json`: inventário dos seis painéis, quatro estados e observações visuais.
- `scripts/verify_g2_l3_figure_observability.py`: verificador de consistência do ledger.
- `scripts/tests/test_g2_l3_figure_observability.py`: seis testes de salvaguarda.
- `.github/workflows/verify-g2-l3-figure-observability.yml`: CI dedicada.

A verificação automatizada não valida geometria, incidências ou isotopia.

## 6. Próxima etapa — AH.7.457

A próxima etapa não deve tentar inferir um PD diretamente do raster. Deve confrontar, cruzamento por cruzamento, a transcrição externa com a figura original, exigindo evidência visual local para cada incidência. Onde o traço não distinguir o ramo contínuo ou o over/under, registrar a célula como indeterminada. O objetivo é classificar a transcrição importada em: corroborada visualmente, incompatível com a figura ou não decidível pela fonte disponível.

**Estado epistemológico:** sequência de painéis e quatro estados observados diretamente; transcrição combinatória independente e equivalência relativa à fronteira ainda não demonstradas.


## CI

Execução GitHub Actions `50191720343` concluída com `success`. O verificador de observabilidade e os seis testes `unittest` passaram. A CI valida a consistência do inventário dos painéis e preserva os limites epistemológicos; não certifica o shadow ou a isotopia.
