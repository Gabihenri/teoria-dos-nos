# AH.7.698-C15 — perfis de folhas dos cortes mínimos

**Data:** 01/01/2027  
**CI:** [53106444989](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53106444989) — sucesso  
**Escopo:** núcleo bipartido de incidência padrão sem pontes.

## Objetivo
Classificar a decomposição residual dos dois cortes mínimos de vértices de cardinalidade 2, distinguindo folhas isoladas e componente não trivial, e registrar os graus dos vértices removidos.

## Resultados certificados
- Corte {S0,S2}: graus removidos [10,15]; seis componentes unitárias; uma componente não trivial de tamanho 10.
- Corte {S1,S2}: graus removidos [9,15]; cinco componentes unitárias; uma componente não trivial de tamanho 11.
- Os rótulos exatos dos seis e dos cinco vértices isolados foram impressos pelo verificador e conferidos pela CI.
- Os dois cortes partilham S2, mas removem conjuntos de folhas diferentes e deixam componentes não triviais de ordens distintas.

## Interpretação e limites
A classificação reforça que os dois cortes mínimos não são intercambiáveis como decomposições do grafo finito: diferem tanto no número de componentes unitárias quanto no tamanho do bloco restante. Isso não constitui invariante topológico do espaço original, não prova inequivalência dos objetos topológicos e não resolve a classe de torção de Whitehead.

## Reprodutibilidade
Verificador: `verificadores/ah7698_c15_minimum_cut_leaf_profiles.py`  
Workflow: `.github/workflows/ah7698-c15-minimum-cut-leaf-profiles.yml`  
Run: [53106444989](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53106444989)  
Commit do verificador/workflow: `301435342829e7b0dd21277f38b05aeeecdf9489`.

**Conclusão:** AH.7.698-C15 homologada após CI bem-sucedida.
