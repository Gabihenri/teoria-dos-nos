# Etapa 583-CB — catálogo determinístico das colunas compartilhadas de gauge

**Data:** 16/12/2026  
**Estado:** exportador corrigido para delimitação JSONL real e auditoria independente de leitura adicionada; CI de revalidação pendente; artefato anterior não deve ser considerado validado.

## 1. Objetivo

Construir a primeira estrutura concreta necessária à exportação coeficiente-a-coeficiente: um catálogo determinístico das incógnitas escalares de gauge. A identidade de cada coluna é global e única, não duplicada por operador.

## 2. Definição

Para cada par de células (T,S) com (T\geq S) coordenada a coordenada e (T\neq S), o bloco (N[T,S]) possui (d_Td_S) entradas escalares. Cada entrada recebe um identificador inteiro sequencial, segundo a ordem lexicográfica de (T), (S), coordenada de destino e coordenada de origem.

O registro inclui deslocamento, grau total e a indicação de que a coluna é compartilhada pelas equações dos operadores X e Y.

## 3. Verificações

O script confere as dimensões das 25 células contra o certificado 583-BZ e exige:
- soma das dimensões celulares igual a 1.579;
- total de colunas igual a 791.676;
- soma das contagens por deslocamento igual ao total global;
- hash SHA-256 do fluxo JSONL descompactado e do artefato comprimido.

O catálogo é produzido como JSONL gzip para evitar manter centenas de milhares de registros simultaneamente em memória.

## 4. Limites

Esta etapa fixa a identidade e a ordenação das incógnitas, mas ainda não exporta linhas de equações ou coeficientes. Não calcula posto, consistência, nulidade ou espaço afim de soluções. A próxima etapa deverá gerar as linhas esparsas de X e Y referenciando exatamente os mesmos IDs de coluna.

## 5. Reprodutibilidade

- Script: `scripts/borromean_stage583cb_catalogo_colunas_gauge_f5.py`.
- Entrada: `certificados/borromean_stage583bz_triangular_gauge_f5.json`.
- Artefato esperado: `borromean_stage583cb_gauge_columns_f5.jsonl.gz` e manifesto SHA-256.
- Workflow: `verify-stage583cb.yml`.

## 6. Ressalvas gerais

Estudo em andamento. Não se faz alegação de originalidade, prioridade ou resultado inédito. A bibliografia permanece preliminar e requer auditoria específica antes de qualquer afirmação de novidade.
