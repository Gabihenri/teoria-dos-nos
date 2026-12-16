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
