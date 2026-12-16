# Etapa 583-CA — auditoria de suficiência dos dados para propagação afim

**Data:** 16/12/2026  
**Estado:** auditoria automatizada do certificado agregado da Etapa 583-BZ.

## 1. Objetivo

Determinar se o certificado publicado na Etapa 583-BZ contém os dados necessários para executar, de forma exata e reproduzível, a propagação dos espaços afins de soluções por grau de deslocamento.

## 2. Verificações

O verificador reabre o certificado de origem e confirma:
- dimensão da base: 1.579;
- variáveis globais de gauge: 791.676;
- equações escalares: 1.629.156;
- incidências reais entre blocos de operador e gauge: 711;
- verificações de deslocamentos distintos: 411.

Em seguida, audita a presença de dados granulares: variáveis identificadas por deslocamento, equações separadas por grau, linhas esparsas com coeficientes e termos independentes, e mapa de colunas compartilhadas entre X e Y.

## 3. Resultado

O certificado atualmente publicado é um resumo estrutural agregado. Ele confirma as contagens e a triangularidade demonstradas anteriormente, mas não contém as linhas de coeficientes nem a decomposição das variáveis por grau em formato suficiente para escalonamento afim.

Portanto, não é legítimo deduzir posto por camada, consistência ou dimensão do espaço de soluções a partir desse resumo.

## 4. Próximo requisito técnico

A construção que gera o sistema global deverá exportar:
1. identificadores de variáveis de gauge indexados pelo deslocamento, com identidade única compartilhada por X e Y;
2. linhas esparsas completas, incluindo termos independentes;
3. metadados de célula de origem/destino, operador e grau total;
4. ordenação determinística e hashes das entradas.

Somente depois dessa exportação será apropriado iniciar a eliminação exata por camadas, medindo preenchimento e memória.

## 5. Reprodutibilidade

- Script: `scripts/borromean_stage583ca_perfil_graduado_f5.py`.
- Entrada: `certificados/borromean_stage583bz_triangular_gauge_f5.json`.
- Saída: `certificados/borromean_stage583ca_auditoria_propagacao_f5.json`.
- Workflow: será registrado após a execução da CI.

## 6. Ressalvas gerais

Estudo em andamento. Não se faz alegação de originalidade, prioridade ou resultado inédito. A bibliografia permanece preliminar e requer auditoria específica antes de qualquer afirmação de novidade.
