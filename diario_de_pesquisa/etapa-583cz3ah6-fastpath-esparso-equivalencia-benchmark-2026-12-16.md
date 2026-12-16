# AH.6 — primeiro fast path esparso: equivalência e benchmark sintético

**Branch:** `experimental/ah6-joint-kernel-profiling`  
**CI:** [run 49792695224](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49792695224) — sucesso.  
**Commit do workflow validado:** `d35fe0d326b9650851171fc4c108f3ed2482fd95`.

## 1. Implementação experimental

Novo header: `scripts/borromean_stage583cz3ah6_cached_kernel.hpp`.

A estrutura `CachedPath` constrói, uma vez por slice:

- histograma total esparso de 32 estados;
- histogramas esparsos por linha;
- histogramas esparsos por coluna;
- histogramas esparsos por coordenada exata.

O construtor recebe as ordenações por linha e por coluna já existentes no enumerador, evitando reordenar cada slice. As exclusões de endpoints são calculadas como união exata por estado. As interseções compartilhadas são acumuladas separadamente por linha, coluna e coordenada exata; a correção final é `linha + coluna − exata`, com verificações de underflow.

O kernel de referência AH.3 permanece intacto. O novo header ainda não foi integrado ao laço de produção AH.6.

## 2. Testes diferenciais

Novo teste: `scripts/tests/test_stage583cz3ah6_cached_kernel.cpp`.

CI executou 501 casos determinísticos/aleatórios e aprovou:

- igualdade célula a célula das 1.024 posições da tabela 32×32;
- igualdade célula a célula da tabela classificada 30×2;
- cenários com coordenadas duplicadas, linhas/colunas compartilhadas e endpoints proibidos.

A primeira versão do fixture de teste usava vetores independentes para A e B na chamada da referência, embora a API de referência interprete os dois slices dentro de arrays compartilhados por offsets. O fixture foi corrigido para reproduzir o contrato real; a execução final passou. Não foi necessário alterar o kernel de referência.

## 3. Benchmark pareado sintético

Novo programa: `scripts/benchmarks/bench_stage583cz3ah6_cached_kernel.cpp`.

Ambiente: runner GitHub Actions Ubuntu 26.04, compilação C++20, `-O3`. Dois slices sintéticos de 2.400 registros cada; 400 consultas repetidas sobre o mesmo par de slices. Antes da medição, todas as 400 respostas foram comparadas integralmente entre referência e cache.

Resultados observados nessa execução:

| Métrica | Resultado |
|---|---:|
| Construção das duas caches | 0,594491 ms |
| 400 consultas — referência | 126,070 ms |
| 400 consultas — cache | 39,6673 ms |
| Aceleração de consultas | 3,17818× |
| Construção + consultas em cache | 40,2618 ms |
| Buffers/capacidades contabilizados das duas caches | 619.984 bytes |

A contagem de memória inclui capacidades dos vetores e estruturas de grupos, mas não contabiliza overhead do alocador, runtime ou memória transitória. Não deve ser interpretada como RSS.

## 4. Interpretação e limites

O teste demonstra que a estratégia esparsa pode reduzir o custo de consultas repetidas sobre os mesmos path-pairs neste cenário sintético. A aceleração de 3,18× não é ainda uma estimativa do ganho no censo real: a distribuição de tamanhos, grau de reutilização, quantidade de grupos e pressão de memória dos componentes reais pode ser muito diferente.

Ainda faltam:

1. perfil estratificado de joins reais por tamanho de slice e frequência de reutilização;
2. integração experimental do cache ao enumerador AH.6, sem substituir a referência;
3. comparação pareada em amostra real e medição de RSS;
4. avaliação de limite de memória por componente antes de qualquer censo ampliado.

**Decisão:** aprovar o fast path como protótipo matematicamente equivalente nos testes executados e com ganho sintético medido. Não homologar desempenho real, não executar censo integral e não promover para `main`.
