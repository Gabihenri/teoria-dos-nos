# Etapa 583-CJ — terceira ordem determinística de pivoteamento

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49713803651; certificado e artefato conferidos.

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

## 6. Resultado da execução homologada

A CI `49713803651` concluiu com sucesso. O artefato `16960218823` foi baixado e o certificado JSON foi conferido. A redução reproduziu:
- posto 695.304;
- nulidade 96.372;
- 331.470 linhas dependentes;
- zero contradições;
- pico de 2.984.225 coeficientes ativos;
- 2.300.695 eliminações de linhas e 5.471.289 atualizações escalares.

A distribuição das coordenadas livres por deslocamento coincidiu com a ordem crescente da Etapa 583-CH em todos os deslocamentos até (3,4), mas diferiu na borda:
- (4,0): 4.927;
- (4,1): 4.275;
- (4,2): 4.218;
- (4,3): 4.177;
- (4,4): 4.350.

O arquivo de coordenadas livres tem SHA-256 descompactado `12394a12cd9e151d7bcf890f52a2514fade7e5d9a2f6696ed49d62fbeb991cde`.

## 7. Interpretação

A terceira heurística preserva a mesma dimensão do núcleo e novamente seleciona uma carta de coordenadas diferente. A coincidência de contagens por deslocamento com a ordem crescente em grande parte do catálogo não implica coincidência dos IDs livres; a comparação de conjuntos é o teste apropriado. A etapa seguinte compara diretamente as três listas.
