# Etapa 583-CC — exportação esparsa do sistema acoplado de gauge

**Data:** 16/12/2026  
**Estado:** entrada arquivada restaurada e hash-gate incorporado ao workflow; auditoria independente de JSONL adicionada ao exportador; execução CI e artefato ainda não confirmados; etapa não homologada.

## 1. Objetivo

Gerar a representação coeficiente-a-coeficiente do sistema linearizado global sobre \\(\\mathbb F_5\\), usando a identidade única das 791.676 incógnitas estabelecida no catálogo 583-CB.

## 2. Equações

Para cada operador (G\in\{X,Y\}), cada bloco comparável proibido ((T,S)) e cada entrada escalar, exporta-se a equação correspondente a

\[
G[T,S]+\sum_U G[T,U]N[U,S]-\sum_U N[T,U]G[U,S]=0.
\]

Os coeficientes são reduzidos em \\(\\mathbb F_5\\). As duas famílias de operadores referenciam a mesma numeração global de colunas. Linhas sem coeficientes e com termo independente nulo também são preservadas.

## 3. Ordenação e formato

O fluxo é JSONL gzip, com uma linha por equação escalar. A ordenação é determinística: operador X antes de Y; depois células de destino/origem e coordenadas escalares em ordem lexicográfica. Cada registro inclui ID da linha, metadados celulares, lista esparsa \\( [\\text{coluna},\\text{coeficiente}] \\), termo independente e corpo.

O manifesto registra totais por operador, contagem de não nulos e hashes SHA-256 do fluxo descompactado e do arquivo comprimido.

## 4. Verificações estruturais esperadas

A reconstrução parte dos módulos de Fox e das ações no quociente, sem depender de dimensões celulares presumidas em um certificado agregado. O script exige 1.579 dimensões totais, 791.676 colunas compartilhadas e 1.629.156 linhas escalares (814.303 para X e 814.853 para Y).

## 5. Limites

Esta etapa exporta o sistema, mas não executa eliminação. Não afirma posto, consistência, nulidade, dimensão afim nem existência de conjugador. A primeira execução (run 49709174071) falhou antes da exportação porque `stage583bg_inputs.txt` não estava materializado na raiz do checkout. A investigação recuperou a fonte arquivada já versionada em `certificados/stage583bg_inputs.txt.gz.b64`, usada pela Etapa 583-BY. O workflow foi corrigido para decodificar/descompactar essa entrada e exigir o SHA-256 previamente registrado `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533` antes de executar o exportador. Assim, a falha de disponibilidade foi endereçada sem recriar nem substituir os dados originais. A atualização subsequente do workflow continha inicialmente uma quebra de linha literal incorreta no filtro de caminhos; duas execuções sem jobs foram observadas durante essa correção. O YAML foi então corrigido, e uma alteração inócua no script foi enviada para provocar nova verificação. Após a correção final do YAML, foi enviado o commit `caa027d485710d2f5ad7d272eee892c7eb04a032`, alterando o script monitorado pelo filtro `push`. A consulta de execuções para esse SHA também retornou lista vazia. Isso indica que a execução automática não está confirmada pelo conector; não se deve interpretar ausência de registro como sucesso ou falha do cálculo. Portanto, ainda não há confirmação de hash validado, reconstrução nem geração do JSONL; a etapa permanece não homologada até CI aprovada. O custo de armazenamento, tempo e memória deverá ser observado antes de qualquer escalonamento global.

## 6. Reprodutibilidade

- Script: `scripts/borromean_stage583cc_exportar_equacoes_esparsas_f5.py`.
- Artefato: `artifacts/borromean_stage583cc_sparse_equations_f5.jsonl.gz`.
- Manifesto: `artifacts/borromean_stage583cc_sparse_equations_f5.manifest.json`.
- Workflow: `.github/workflows/verify-stage583cc.yml`.

## 7. Ressalvas gerais

Estudo em andamento. Não se faz alegação de originalidade, prioridade ou resultado inédito. A bibliografia permanece preliminar e requer auditoria específica antes de qualquer afirmação de novidade.
