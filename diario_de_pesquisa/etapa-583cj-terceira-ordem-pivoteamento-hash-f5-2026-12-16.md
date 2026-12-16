# Etapa 583-CJ — terceira ordem determinística de pivoteamento

**Data:** 16/12/2026  
**Estado:** script e workflow publicados; execução de reprodução pendente.

## 1. Motivação

As Etapas 583-CH e 583-CI mostraram que duas ordens de desempate distintas produzem 96.372 coordenadas livres, mas compartilham apenas 14.496 IDs. A dimensão do núcleo permanece igual; a escolha de coordenadas livres não é estável sob essas duas heurísticas.

## 2. Novo teste

Foi implementada uma terceira regra determinística:
1. selecionar a coluna de menor grau ativo;
2. em empates, ordenar por prioridade SHA-256 de `stage583cj:<column_id>`;
3. selecionar a linha ativa de menor peso;
4. em empates, usar prioridade SHA-256 de `stage583cj:<row_id>`.

A aritmética permanece exata em F5. O script verifica novamente posto 695.304, 331.470 linhas dependentes, ausência de contradições e nulidade 96.372 antes de publicar a lista de coordenadas livres.

## 3. Reprodutibilidade

- Script: `scripts/borromean_stage583cj_classificar_pivoteamento_hash_f5.py`.
- Workflow: `.github/workflows/verify-stage583cj.yml`.
- Entradas: artefatos homologados das Etapas 583-CB e 583-CC.
- Artefato esperado: `borromean-stage583cj-hash-pivot-classification`.

## 4. Questão de investigação

Após a execução, comparar a terceira lista com as listas crescente e decrescente. A interseção tripla será uma evidência de estabilidade apenas sob três heurísticas específicas; não deverá ser chamada de base canônica ou núcleo geométrico invariante sem demonstração independente.

## 5. Limites

O teste não modifica a matriz nem o campo, e não produz nova conclusão sobre conjugação não linear. Seu propósito é medir sensibilidade algorítmica da parametrização livre.
