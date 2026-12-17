# Protocolo de transcrição independente de G1 para L=3

**Estado:** protocolo e molde de dados; nenhuma coordenada geométrica foi inferida.

## 1. Separação de proveniência

G1 e G2 são argumentos distintos da Proposition 5.12. A transcrição externa existente para G2 não pode ser reutilizada como se descrevesse G1. O molde de dados em `data/carmi_cohen_g1_independent_transcription_L3.template.json` é deliberadamente vazio quanto a crossings, arcos e movimentos.

A figura de G1 nas páginas impressas 41–42 contém os três padrões de redução; a página 42 desenha os resultados esquemáticos. A reinspeção confirma os números de movimentos anunciados no texto: um RII para os tipos I/II e dois RII para o tipo III, seguidos de kinks R1. Os desenhos ainda não foram transcritos em crossing IDs, rotações cíclicas, over/under e diagramas intermediários. Esses dados permanecem desconhecidos até a transcrição.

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

**Bloqueio atual:** a imagem-fonte está localizada no PDF (páginas 41–42), mas ainda falta uma transcrição digital revisável e validada figura→dados para L=3. O próximo passo é converter os esquemas da fonte em registros explícitos, mantendo unknown nos detalhes não determinados; não inventar um PD.


## 7. Limite da fonte para a instância L=3

A reinspeção direta dos painéis oficiais G1_1–G1_6b estabeleceu que G1_2 representa a máquina genérica com o bloco residual Z opaco. O desenho não especifica a composição interna de Z nem uma expansão particular com três crossings. Logo, não existe base documental para atribuir crossing IDs ou rotações cíclicas a uma instância L=3 específica dos autores.

O trabalho deve prosseguir em duas camadas:
1. **Máquina genérica:** preservar Z como caixa opaca e transcrever apenas portas, clasps esquemáticos, orientações e afirmações explicitamente legíveis.
2. **Exemplo auxiliar L=3:** somente se for útil, construir um Z concreto como exemplo independente, rotulado como construção nossa e não como transcrição da figura nem como prova da afirmação uniforme para todo Z.

O protocolo de aceitação de G1 não pode ser relaxado. Uma construção auxiliar não substitui a prova para Z arbitrário.
