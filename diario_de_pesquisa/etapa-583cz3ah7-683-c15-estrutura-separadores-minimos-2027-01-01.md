# AH.7.683-C15 — Estrutura dos separadores mínimos

Data: 01/01/2027

## Objetivo
Caracterizar os separadores mínimos de vértices dos componentes não triviais dos grafos de adjacência transportado e padrão, previamente auditados em AH.7.676 e AH.7.682.

## Método
Reconstrução independente dos grafos por auditoria de Cramer; busca exaustiva de subconjuntos de vértices por cardinalidade crescente; identificação do separador mínimo único; cálculo das componentes conexas residuais e das incidências entre separador e componentes.

## Resultados certificados
A execução GitHub Actions 53098534025 foi concluída com sucesso.

- Transportado: 48 vértices, 30 arestas no grafo completo; separador mínimo único de 3 vértices; 1 aresta induzida no separador; após remoção, duas componentes residuais de tamanhos 1 e 6. Cada vértice do separador incide nas duas componentes. As contagens de arestas do separador para as componentes, na ordem impressa pelo verificador, são [1,6] para cada vértice.
- Padrão: 31 vértices, 156 arestas no grafo completo; separador mínimo único de 3 vértices; 3 arestas induzidas no separador (o separador induz um triângulo); após remoção, duas componentes residuais de tamanhos 1 e 19. Cada vértice do separador incide nas duas componentes. As contagens de arestas para as componentes são [1,10], [1,12] e [1,16].

As chaves exatas dos vértices do separador foram impressas e verificadas pelo CI:
- Transportado: ((0,0,1,0),1), ((1,0,0,0),1), ((1,0,1/3,0),0).
- Padrão: ((0,0,1,-2),-4), ((1,-1/3,2/3,0),-2/3), ((1,0,0,1),2).

## Interpretação e limites
Os dois grafos têm separadores mínimos únicos de cardinalidade 3 e ambos se dividem em duas componentes residuais após sua remoção. A estrutura induzida no separador difere: uma aresta no caso transportado e um triângulo no padrão. As dimensões das componentes residuais também diferem.

Essas observações são propriedades dos grafos finitos definidos pelo procedimento de adjacência. Não demonstram equivalência ou não equivalência topológica, não identificam uma classe de torção de Whitehead e não resolvem a questão topológica C15.

## Verificação
Verificador: `verificadores/ah7683_c15_separator_structure.py`
Workflow: `.github/workflows/ah7683-c15-separator-structure.yml`
Run: 53098534025 — success.
