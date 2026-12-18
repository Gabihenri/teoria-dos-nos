# AH.7.666 — auditoria unificada dos certificados geométricos R1/R2/R3

**Data:** 18/12/2026  
**Branch:** \`main\`

## 1. Objetivo

Unificar a leitura dos certificados geométricos locais de Reidemeister I, II e III sem apagar as diferenças matemáticas entre os movimentos e sem substituir seus verificadores nativos.

## 2. Interface comum

Criados:
- \`scripts/audit_reidemeister_geometry.py\`
- \`scripts/tests/test_audit_reidemeister_geometry.py\`

A estrutura imutável \`ReidemeisterGeometryAudit\` expõe:
- tipo do movimento e validade;
- erros retornados pelo verificador nativo;
- contagem de cruzamentos antes/depois;
- chaves dos pares de strands (ou auto-cruzamento em R1);
- sinais determinantes orientados;
- dados over/under;
- preservação dos attachments;
- preservação do exterior;
- indicação de coordenadas racionais exatas.

A função pública \`audit_reidemeister_geometry(move, certificate)\` despacha para os verificadores nativos R1, R2 ou R3. Um tipo de certificado incompatível é rejeitado explicitamente. Erros nativos são preservados, nunca reinterpretados como sucesso.

## 3. Comparação normalizada

| Movimento | Cruzamentos antes → depois | Sinais depois | Estrutura over |
|---|---:|---|---|
| R1 | 0 → 1 | (+1) | ramo/segmento over |
| R2 | 0 → 2 | (+1, −1) | P over |
| R3 | 3 → 3 | (+1, +1, +1) | A>B, A>C, B>C |

Os valores acima correspondem aos certificados canônicos atualmente registrados. A interface aceita certificados nativos válidos, não afirma que todo R2 tenha P como over ou todo R3 tenha esses sinais específicos.

## 4. Testes

Cinco testes cobrem:
1. resumo normalizado de R1;
2. resumo normalizado de R2;
3. resumo normalizado de R3;
4. rejeição de tipo incompatível;
5. propagação de certificado nativo inválido.

O workflow \`verify-oriented-tangle-transcription.yml\` foi atualizado para executar a nova suíte em push e pull request.

## 5. Auditoria matemática e limites

**Preservado pelos verificadores locais:** attachments, dados exteriores, número e incidência dos crossings, dados over/under e sinais determinantes, conforme o movimento e o modelo específico.

**Não estabelecido por esta interface:** uma noção universal de sinal de crossing independente de convenção; equivalência de qualquer par de diagramas; detecção automática de patches em diagramas arbitrários; construção de isotopia ambiente parametrizada; suficiência global de uma sequência de certificados locais.

A interface é uma camada de auditoria e normalização de relatórios. A inspeção dos três módulos confirma que todos calculam o sinal como `sgn(det(v_over, v_under))`, com as tangentes tomadas no sentido de percurso das strands. A convenção algébrica é compatível nos três verificadores; isso não significa invariância sob reversão isolada da orientação de uma strand ou reflexão do plano. Ela não prova que as convenções de sinais dos três módulos sejam invariantes sob todas as reorientações/reflexões, nem converte coordenadas de uma imagem em certificado.

## 6. Estado da pesquisa

R1, R2 e R3 dispõem de realizações poligonais concretas e verificadores específicos. A AH.7.666 adiciona uma visão comparativa, mas mantém as três provas locais separadas.

G2 permanece sem homologação geométrica independente. O passo seguinte deve investigar a compatibilidade das convenções de sinais e, em seguida, construir operações de substituição de patches em mapas combinatórios globais, antes de aplicar a estrutura ao diagrama G2.
