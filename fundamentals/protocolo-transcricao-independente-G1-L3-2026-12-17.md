# Protocolo de transcrição independente de G1 para L=3

**Estado:** protocolo e molde de dados; nenhuma coordenada geométrica foi inferida.

## 1. Separação de proveniência

G1 e G2 são argumentos distintos da Proposition 5.12. A transcrição externa existente para G2 não pode ser reutilizada como se descrevesse G1. O molde de dados em `data/carmi_cohen_g1_independent_transcription_L3.template.json` é deliberadamente vazio quanto a crossings, arcos e movimentos.

A figura de G1 nas páginas impressas 41–42 é esquemática. A reinspeção anterior identificou os três padrões pretendidos, mas não extraiu crossing IDs, rotações cíclicas, over/under, sinais, nem a ordem dos movimentos. Esses dados permanecem desconhecidos.

## 2. Convenção provisória

O molde reserva os rótulos N/E/S/W para os quatro portos, mas isso é apenas uma convenção de identificação a ser associada à figura após obter uma imagem legível. Não afirma que a figura tenha essa orientação. A ordem cíclica, o sinal dos crossings e a orientação dos fios devem ser calibrados explicitamente.

Cada crossing transcrito deverá conter identificador único, quatro semiarcos com IDs globalmente únicos, ordem cíclica, par que forma o overstrand e sinal orientado +1 ou −1 sob convenção declarada.

Cada arco deverá ligar exatamente dois endpoints (semia rco ou porto) e receber orientação. Cada semiarco de crossing e cada porto deverá ter incidência única.

## 3. Certificado de cada movimento RII

Para cada par candidato A/B, registrar: dois crossings distintos; duas arestas distintas A–B que delimitam o bigon; os dois lados pertencendo a strands diferentes; continuidade de strand ao longo de cada lado; sinais opostos e compatibilidade over/under exigida pelo movimento orientado; face de comprimento dois no mapa planar especificamente formada por A/B; ausência de outros arcos no interior do disco do bigon — dado geométrico que o verificador combinatório, isoladamente, não infere.

O verificador atual valida a estrutura combinatória fornecida. Ele não prova a ausência de arcos adicionais no disco nem a fidelidade da transcrição em relação à figura.

## 4. Registro de R1 e do filme

Depois de cada RII, criar um diagrama intermediário novo, sem sobrescrever o anterior. Para cada R1, identificar o crossing removido, o monogon, a região de suporte e a orientação do fio. A sequência deve funcionar para cada atribuição de sinais de Z prevista no padrão G1, não apenas para um desenho ilustrativo.

## 5. Preservação da fronteira

Em cada etapa, comparar os quatro portos, a ordem cíclica e a assinatura de entrada/saída dos fios. Para afirmar isotopia relativa à fronteira, os movimentos devem ter suporte no interior do disco e a fronteira deve permanecer fixa ponto a ponto. A igualdade da assinatura é necessária, mas não suficiente.

## 6. Critério de aceitação da transcrição L=3

Não marcar G1 como certificado até que existam simultaneamente: imagem-fonte legível arquivada com proveniência; transcrição completa e revisável; mapa planar consistente; certificados dos bigons específicos; sequência RII/R1 com diagramas intermediários; comparação explícita dos quatro portos orientados; revisão independente figura→transcrição.

**Bloqueio atual:** falta a imagem-fonte legível incorporada ao material de trabalho. O próximo passo não é inventar um PD, mas obter a página original em resolução adequada e transcrevê-la crossing por crossing.
