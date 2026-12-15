# Etapa 583-Z — auditoria de crescimento para conjugadores de raio três

**Data:** 15/12/2026  
**Branch:** `main`  
**Estado:** auditoria computacional local reproduzida; homologação por CI ainda pendente.

## Objetivo

Antes de ampliar a busca da terceira imagem de relator dos 45 automorfismos da Etapa 583-Y, medir exatamente o crescimento da enumeração quando o comprimento reduzido máximo dos conjugadores de célula passa de 2 para 3. Esta etapa é um estudo de viabilidade, não uma nova busca de pertinência no fecho normal.

## Método

O verificador C++ enumera todas as palavras reduzidas em (F_3) de comprimento até o raio escolhido, conjuga os três relatores e seus inversos, codifica as palavras sem perda e constrói os dicionários por concatenação reduzida.

A implementação também reconstrói a referência de raio 2 e exige exatamente 222 células orientadas e (|D_2|=49.279), conforme a base previamente usada na Etapa 583-Y. Para raio 3, mede o conjunto (D_1) e constrói (D_2) por igualdade exata de palavras. Não materializa (D_3).

## Resultados reproduzidos localmente

| Quantidade | Resultado |
|---|---:|
| Conjugadores reduzidos até raio 2 | 37 |
| Células orientadas em raio 2 | 222 |
| (|D_2|) em raio 2 (controle) | 49.279 |
| Conjugadores reduzidos até raio 3 | 187 |
| Células orientadas em raio 3 | 1.122 |
| (|D_1|) em raio 3 | 1.123 |
| (|D_2|) exato em raio 3 | 1.258.837 |
| Pares brutos (D_2\times D_1) para gerar (D_3) | 1.413.673.951 |
| Carga de chaves de 16 bytes se todos esses pares fossem distintos | 22.618.783.216 bytes |

A compilação com `g++ -O3 -std=c++17 -Wall -Wextra -pedantic` e a execução local terminaram com código de saída 0. O pico de memória observado para construir (D_2) foi aproximadamente 162.048 KiB.

## Interpretação e decisão computacional

O aumento do raio de 2 para 3 multiplica o número de células orientadas por aproximadamente 5,05 e produz um (D_2) com 1.258.837 palavras distintas. A geração ingênua de (D_3=D_2D_1) exige até 1.413.673.951 consultas de concatenação; se todos os pares produzissem palavras distintas, só a carga bruta de chaves de 16 bytes seria aproximadamente 22,6 GB, sem contar tabelas hash, alocação e índices.

Esse número é um limite superior para a quantidade de palavras distintas de (D_3), não uma contagem observada. (D_3) não foi construído, e nenhuma imagem de relator foi testada com raio 3 nesta etapa. Portanto, não há resultado positivo ou negativo de pertinência a registrar.

A decisão é **não executar a materialização integral de (D_3)**. A próxima etapa deve desenhar uma busca dirigida aos 45 alvos, com poda por comprimento/prefixo e enumeração sob demanda, ou uma estratégia de particionamento externo. A estratégia deverá ser medida antes de qualquer busca completa.

## Arquivos e reprodutibilidade

- Verificador: `scripts/borromean_stage583z_radius_growth.cpp`.
- Workflow: `.github/workflows/borromean-stage583z-radius-growth.yml`.
- O workflow contém os controles de raio 2 e raio 3 e recusa explicitamente a materialização de (D_3).

A execução local foi reproduzida no ambiente de trabalho. Na consulta ao GitHub Actions associada ao commit do workflow, ainda não havia uma execução retornada; por isso, esta etapa **não está homologada por CI**. Não se afirma que a CI tenha sido aprovada.

## Limitações

- A auditoria mede crescimento combinatório, não testa os 45 mapas.
- Não calcula (|D_3|) exato.
- Não prova impossibilidade de preenchimento com raio 3.
- Não decide pertença ao fecho normal completo nem descida ao grupo de Borromeu.
- Os resultados locais precisam ser repetidos em CI para homologação.

## Próximo passo

Desenvolver e testar uma busca direcionada por alvo para as 45 terceiras imagens, evitando construir integralmente (D_3). A busca só deverá avançar para a família completa após controle independente de exatidão, memória e tempo.
