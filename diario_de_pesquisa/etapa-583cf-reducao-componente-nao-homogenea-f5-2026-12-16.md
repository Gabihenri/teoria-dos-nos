# Etapa 583-CF — redução exata da componente não homogênea sobre F5

**Data:** 16/12/2026  
**Estado:** redução exata concluída em duas ordens de desempate; componente não homogênea consistente. A consistência do sistema linear global exportado segue por decomposição em componentes. Posto global e nulidade global ainda não determinados.

## 1. Componente processada

A Etapa 583-CE identificou uma única componente que contém termos independentes não nulos. Ela possui:
- 59.950 linhas;
- 49.281 colunas;
- 240.468 coeficientes não nulos;
- 1.051 linhas com RHS não nulo.

As demais 40.708 componentes são homogêneas e, portanto, admitem a solução nula.

## 2. Método

Foi aplicada eliminação gaussiana esparsa exata em \\(\\mathbb F_5\\), com escolha dinâmica da coluna de menor grau ativo e linha pivô de menor peso. A redução foi repetida com dois desempates determinísticos opostos:
- colunas e linhas em ordem crescente;
- colunas e linhas em ordem decrescente no desempate.

As sequências de pivôs diferem, mas os invariantes finais coincidem. Não houve crescimento do número total de coeficientes ativos: o pico permaneceu em 240.468.

## 3. Resultado

| Indicador | Ambas as reduções |
|---|---:|
| Postos/pivôs | 42.079 |
| Colunas livres da componente | 7.202 |
| Linhas dependentes reduzidas a zero | 17.871 |
| Linhas contraditórias | 0 |
| Coeficientes ativos máximos | 240.468 |

As duas ordens produziram 42.079 pivôs, 7.202 colunas livres e nenhuma linha (0=b\ne0). Os hashes das sequências de pivôs são diferentes e estão registrados no certificado.

## 4. Consequência global

Como a componente que contém todos os 1.051 termos independentes é consistente e todas as demais componentes são homogêneas, o sistema linear global exportado na Etapa 583-CC é **consistente sobre F5**.

A nulidade global ainda não foi calculada. Entretanto, já há pelo menos 11.552 graus de liberdade: 7.202 da componente não homogênea e 4.350 colunas isoladas do deslocamento (4,4). As componentes homogêneas podem acrescentar mais graus de liberdade.

Este resultado é sobre o sistema linearizado de gauge definido nos artefatos 583-CB/CC. Não demonstra, por si só, conjugação não linear, equivalência das representações originais ou qualquer conclusão além desse sistema.

## 5. Reprodutibilidade

- Script: `scripts/borromean_stage583cf_reduzir_componente_nao_homogenea_f5.py`.
- Certificado: `certificados/borromean_stage583cf_reducao_componente_nao_homogenea_f5.json`.
- Entrada: artefato 583-CC homologado, run `49709895701`.
- Auditoria de entrada: Etapa 583-CD.
- Decomposição em componentes: Etapa 583-CE.

## 6. Próxima etapa

Calcular os postos das 40.708 componentes homogêneas, aproveitando a independência por componentes. O objetivo é obter o posto global e a nulidade exata, sem misturar variáveis ou linhas de componentes diferentes.
