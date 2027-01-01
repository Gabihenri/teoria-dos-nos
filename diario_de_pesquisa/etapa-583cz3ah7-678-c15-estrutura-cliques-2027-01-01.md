# AH.7.678-C15 — Estrutura de cliques dos grafos de adjacência

**Data:** 2027-01-01  
**Estado:** homologada computacionalmente; CI aprovada.

## Objetivo
Calcular a estrutura de cliques maximais dos dois grafos simples de adjacência definidos e auditados nas etapas AH.675–677. A enumeração usa Bron–Kerbosch e valida, para cada clique listado, a condição de maximalidade.

## Resultados
- **Transportado:** 48 cliques maximais; histograma por tamanho {1:38, 2:1, 3:2, 4:4, 5:3}; número de clique 5; três cliques máximos. Os três perfis de graus são (5,7,8,8,8).
- **Padrão:** 130 cliques maximais; histograma {1:8, 4:9, 5:32, 6:35, 7:46}; número de clique 7; 46 cliques máximos.

A validação independente dos grafos de entrada reproduziu 48 nós/30 arestas no transportado e 31 nós/156 arestas no padrão, com os histogramas de graus e multiplicidades de testemunhos já auditados.

## Interpretação e limites
Os números de clique diferem (5 contra 7), assim como a distribuição de cliques maximais. Isso é uma distinção combinatória dos grafos finitos nesta representação. Não é, por si só, um invariante do complemento topológico, nem demonstra equivalência ou não-equivalência dos espaços associados. Não determina a classe pertinente de torção de Whitehead em C15; essa questão permanece aberta.

## Reprodutibilidade
Verificador: `verificadores/ah7678_c15_clique_structure.py`.  
Workflow: `.github/workflows/ah7678-c15-clique-structure.yml`.  
CI: [53095979546](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53095979546), concluída com sucesso em 2027-01-01.
