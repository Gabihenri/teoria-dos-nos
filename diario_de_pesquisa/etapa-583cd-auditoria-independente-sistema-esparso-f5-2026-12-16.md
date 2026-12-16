# Etapa 583-CD — auditoria independente dos artefatos esparsos sobre F5

**Data:** 16/12/2026  
**Estado:** auditoria independente concluída; entradas 583-CB e 583-CC estruturalmente validadas. Nenhuma redução de linhas ou conclusão sobre posto/consistência foi realizada.

## 1. Homologação das etapas de entrada

- 583-CB: CI `49709988807` aprovada; artefato `borromean-stage583cb-shared-gauge-columns-f5`, ID `16958773076`.
- 583-CC: CI `49709895701` aprovada; artefato `borromean-stage583cc-sparse-equations-f5`, ID `16957779751`.
- Ambos usam a entrada original com SHA-256 `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.

## 2. Auditoria cruzada independente

O verificador `scripts/borromean_stage583cd_auditar_artefatos_f5.py` foi executado sobre os ZIPs efetivamente baixados dos artefatos do GitHub Actions. A leitura foi independente da rotina de exportação e verificou:

- integridade gzip e enquadramento JSONL com quebra de linha real;
- sequência dos 791.676 IDs de coluna e compartilhamento X/Y;
- sequência das 1.629.156 linhas de equação;
- ordenação determinística das linhas e dos coeficientes;
- coeficientes e termos independentes em \\(\\mathbb F_5\\);
- todos os IDs de coluna dentro do catálogo;
- concordância entre contagens, manifestos e hashes comprimidos/descomprimidos.

O certificado resultante está em `certificados/borromean_stage583cd_auditoria_entrada_f5.json`.

## 3. Perfil esparso observado

A varredura integral dos registros encontrou:

| Indicador | Resultado |
|---|---:|
| Colunas globais | 791.676 |
| Linhas escalares | 1.629.156 |
| Linhas de X | 814.303 |
| Linhas de Y | 814.853 |
| Coeficientes não nulos | 2.984.225 |
| Linhas com RHS não nulo | 1.051 |
| Linhas com vetor de coeficientes nulo | 602.382 |
| Linhas nulas com RHS não nulo | 0 |
| Máximo de coeficientes em uma linha | 56 |

As 602.382 linhas com vetor de coeficientes nulo têm RHS nulo. As 1.051 linhas com RHS não nulo possuem coeficientes; portanto, a auditoria não encontrou contradição imediata do tipo (0=b\ne0). Isso **não** demonstra consistência global, pois combinações lineares de linhas ainda podem produzir contradições.

A distribuição das colunas mostra 4.350 colunas sem incidência em qualquer equação; todas pertencem ao deslocamento ((4,4)). As outras 787.326 colunas aparecem ao menos uma vez. A ausência de incidência identifica variáveis livres no sistema exportado, mas não determina, sozinha, a dimensão do espaço de soluções: a consistência do restante do sistema ainda precisa ser estabelecida.

Perfil por operador:

| Indicador | X | Y |
|---|---:|---:|
| Linhas nulas | 300.955 | 301.427 |
| Não nulos | 1.384.372 | 1.599.853 |
| RHS não nulo | 310 | 741 |
| Média de não nulos por linha | 1,7001 | 1,9634 |
| Mediana | 2 | 2 |
| Percentil 90 | 2 | 2 |
| Percentil 99 | 16 | 18 |
| Máximo | 53 | 56 |

## 4. Limites e próximo passo

A auditoria confirma a integridade estrutural dos dados e a compatibilidade dos dois artefatos. Não calcula posto, não testa consistência por eliminação, não determina nulidade efetiva e não prova existência de conjugador.

A próxima etapa deve explorar redução esparsa exata sobre \\(\\mathbb F_5\\), removendo apenas linhas comprovadamente nulas, preservando o acoplamento global X/Y e mantendo as 4.350 colunas isoladas explicitamente no registro de variáveis. A ordem de pivoteamento e o crescimento de fill-in devem ser medidos antes de uma execução integral.

## 5. Reprodutibilidade

- Verificador: `scripts/borromean_stage583cd_auditar_artefatos_f5.py`.
- Certificado de integridade: `certificados/borromean_stage583cd_auditoria_entrada_f5.json`.
- Perfil de esparsidade: `scripts/borromean_stage583cd_perfil_esparso_f5.py` e `certificados/borromean_stage583cd_perfil_esparso_f5.json`.
- Decomposição em componentes: Etapa 583-CE.
- CI 583-CB: `49709988807`.
- CI 583-CC: `49709895701`.

Nenhuma alegação de originalidade ou prioridade é feita. A bibliografia permanece sujeita a auditoria específica.
