# Etapa 583-CZ.3-AH.7.17 — invariância da matriz C8 por classe e auditoria do desempate top-10

**Data:** 16/12/2026  
**Estado:** protocolo registrado; implementação e CI pendentes.

## Motivação e correção interpretativa

A inspeção dos artefatos AH.7.1, 583-AB e AH.7.13 sugere que componentes da mesma classe exata de isomorfismo têm matrizes conjuntas C8 30×2 idênticas. Se isso se confirmar, os termos KL por componente também são idênticos dentro da classe, pois são funções determinísticas das contagens da matriz e das margens globais.

Nesse caso, a seleção de alguns membros de uma classe no top-10, mas não de todos, pode decorrer apenas do truncamento top-10 e do desempate por `component_root` crescente. A recorrência top-1/top-5/top-10 por raiz não deve ser interpretada como dominância individual.

## Entradas fixas

- AH.7.1: run 49803451685, artifact 17008002286, JSON SHA-256 `42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87`.
- 583-AB: run 49766437176, artifact 16981704053, JSON SHA-256 `52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1`.
- AH.7.16: run 49910985832, artifact 17051836325, JSON SHA-256 `b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206`.
- AH.7.13: run 49908566904, artifact 17050436602, JSON SHA-256 `cc77968ce06604724bfedbd9e044629ec8ae18fe020dd70f37c41b25a00e9e1d`.

## Verificações

1. Reconstituir as 26 classes exatas usando a bijeção AH.7.16 e os perfis 583-AB.
2. Para cada raiz AH.7.1, serializar a matriz esparsa 30×2 como `(C8_total, cells)`.
3. Comparar, em cada classe, a matriz completa e o total C8 entre todos os membros. Exigir exatamente uma matriz distinta por classe; classes singleton são triviais.
4. Reportar componentes, classes, classes repetidas, comparações intraclasse e hashes de matriz por classe.
5. Para cada lista top-10 AH.7.13, agrupar raízes selecionadas por classe. Verificar se os selecionados são exatamente o prefixo de menor `component_root` da classe, até o número selecionado.
6. Repetir a auditoria para todos os grupos, sinais e direções elegíveis, sem misturar positivos e negativos.

## Consequências matemáticas

Se a matriz C8 for constante dentro de cada classe, cada termo KL por componente calculado a partir dessa matriz e das margens globais também será constante dentro da classe. A seleção parcial dos membros no top-10 será, então, um efeito de corte e desempate, não uma diferença de contribuição entre membros isomorfos.

A unidade correta para classificar a contribuição é a classe exata de isomorfismo. Devem ser distinguidos:
- escore por componente, comum a todos os membros da classe;
- contribuição total da classe, igual à multiplicidade vezes o escore por componente.

## Controles

- Cobertura integral: 35.294 componentes AH.7.1, 25 classes com caminhos e 26 classes globais 583-CU.
- Exigir matriz única por classe, reconciliação (sum cells=4C8_{total}), e zero divergência nos prefixos top-10.
- Testes sintéticos para matriz igual/diferente, classe singleton, classe repetida e prefixo correto/incorreto.
- Não reinterpretar frequências de raízes como dominância sem esta verificação.

## Limites

A invariância testada é da matriz conjunta C8 no censo e, por consequência algébrica, dos termos KL definidos a partir dela. Não demonstra equivalência de matrizes sob mudanças gerais de base, conjugação não linear, equivalência geométrica ou invariante topológico do enlace.


## Implementação e homologação

**CI final:** [49911648969 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49911648969).  
**Artefato:** `17050673060`, `borromean-stage583cz3ah7-17-c8-matrix-class-invariance`.  
**SHA-256 ZIP:** `bb244fe320dbf27f9e54b220eb4b96862d0cd7bd1ba663b54f275bcbca874b97`.  
**SHA-256 JSON:** `68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c`, conferido com o manifesto interno.

Quatro testes sintéticos passaram. A CI baixou os quatro artefatos fixos, verificou os hashes, cruzou as classes exatas e auditou todas as listas top-10 elegíveis.

## Invariância da matriz C8

- 35.294 componentes AH.7.1, agrupados em 25 classes com caminhos.
- 26 classes exatas no universo global 583-CU; uma classe não tem componentes no censo com caminhos.
- **25/25 classes com caminhos têm exatamente uma matriz C8 conjunta 30×2 distinta.**
- **35.294/35.294 componentes** apresentam a matriz idêntica à dos demais membros da sua classe.
- Foram comparados todos os pares intraclasse: **60.553.530 comparações**, sem divergência.
- A soma das células continua reconciliando com (4C8_{total}) para cada componente.

## Auditoria do desempate top-10

Em cada lista top-10, os membros selecionados de uma classe são exatamente o prefixo de menores raízes DSU dessa classe. Nenhuma exceção:

| Grupo/sinal/direção | Classes elegíveis | Prefixos verificados | Falhas |
|---|---:|---:|---:|
| Global, positivo, H={1,4} | 15 | 25 | 0 |
| Global, positivo, H={2,3} | 15 | 32 | 0 |
| Global, negativo, H={1,4} | 3 | 3 | 0 |
| Global, negativo, H={2,3} | 3 | 4 | 0 |
| MI local positiva, positivo, H={1,4} | 15 | 25 | 0 |
| MI local positiva, positivo, H={2,3} | 15 | 32 | 0 |
| MI local positiva, negativo, H={1,4} | 3 | 3 | 0 |
| MI local positiva, negativo, H={2,3} | 3 | 4 | 0 |

O complemento de MI local nula não tem classes elegíveis. As contagens de prefixos coincidem com o número de perfis de classe que contribuem para cada lista.

## Consequência e correção das etapas AH.7.13–AH.7.15

Como a matriz C8 por componente é idêntica dentro de cada classe exata, os termos KL calculados deterministicamente a partir dela e das mesmas margens globais também são idênticos para todos os membros da classe. A seleção parcial de membros no top-10 é, portanto, produzida pelo truncamento e pelo desempate por raiz crescente.

Assim:
1. As contagens top-1/top-5/top-10 por raiz em AH.7.13 são reproduzíveis, mas não demonstram dominância individual entre componentes isomorfos.
2. As correlações AH.7.14 entre essas contagens por raiz e atributos estruturais são sensíveis ao desempate e não devem ser interpretadas como associação estrutural substantiva.
3. As participações top-10 por perfil em AH.7.15 também dependem de quantos membros empatados couberam no corte; não representam participação da classe na informação mútua.
4. AH.7.16 permanece válida: a bijeção entre os 26 perfis e as 26 classes exatas está homologada.
5. A unidade correta para a próxima decomposição é a classe exata, distinguindo contribuição por componente (igual em todos os membros) de contribuição total da classe (multiplicidade vezes contribuição por componente).

Os resultados numéricos antigos permanecem no histórico como saídas fiéis do ranking truncado; suas interpretações de dominância por raiz/perfil ficam explicitamente substituídas por esta auditoria.
