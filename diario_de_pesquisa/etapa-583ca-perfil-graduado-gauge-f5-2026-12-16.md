# Etapa 583-CA — perfil graduado das dependências do sistema global de gauge

**Data:** 16/12/2026  
**Estado:** verificação computacional automatizada; interpretação estrutural restrita.

## 1. Objetivo

Dar continuidade à decomposição triangular da Etapa 583-BZ, quantificando por grau total de deslocamento o tamanho de cada camada do sistema global acoplado. O objetivo imediato é organizar a futura propagação afim sem confundir ordem triangular com solução.

## 2. Método

O verificador lê o certificado homologado da Etapa 583-BZ e reagrupa as variáveis de gauge e as equações por grau (q=|d|_1). Para cada camada, calcula o número acumulado de variáveis de gauge em graus estritamente menores. Confere novamente os totais globais e as incidências entre blocos.

A checagem usa aritmética inteira para contagens e validações estruturais; não executa eliminação sobre a matriz global.

## 3. Resultado e interpretação

O perfil graduado registra, camada a camada:
- variáveis de gauge disponíveis de graus anteriores;
- equações escalares de X e Y;
- blocos de saída e incidências não nulas de cada operador.

Os totais devem coincidir com o certificado de origem: 791.676 variáveis globais, 1.629.156 equações escalares e 711 incidências reais entre blocos de operador e gauge. O escalonamento é compatível com a dependência estrita em grau menor estabelecida na Etapa 583-BZ.

## 4. Limites

Esta etapa **não** resolve o sistema afim, não calcula o posto, não prova consistência e não determina a dimensão do espaço de soluções. O número de variáveis elegíveis numa camada é apenas uma contagem de disponibilidade estrutural, não o posto nem o número de variáveis efetivamente independentes naquela camada.

A próxima etapa deverá construir e testar a propagação exata dos espaços afins, mantendo as mesmas variáveis de gauge compartilhadas por X e Y. A viabilidade de memória e preenchimento precisa ser medida antes de escalar para o sistema completo.

## 5. Reprodutibilidade

- Script: `scripts/borromean_stage583ca_perfil_graduado_f5.py`.
- Entrada: `certificados/borromean_stage583bz_triangular_gauge_f5.json`.
- Saída: `certificados/borromean_stage583ca_perfil_graduado_f5.json`.
- Workflow: será registrado após a execução da CI.

## 6. Ressalvas gerais

Estudo em andamento. Não se faz alegação de originalidade, prioridade ou resultado inédito. A bibliografia permanece preliminar e requer auditoria específica antes de qualquer afirmação de novidade.
