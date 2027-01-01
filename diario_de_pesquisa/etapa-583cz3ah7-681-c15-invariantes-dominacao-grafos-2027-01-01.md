# AH.7.681-C15 — invariantes de dominação dos grafos de adjacência

**Data:** 01/01/2027  
**Estado:** homologada computacionalmente  
**CI:** [53097455561](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097455561)

## Pergunta

Qual é o número de dominação dos dois grafos finitos de adjacência e quantos conjuntos dominantes mínimos existem?

## Método

A verificação constrói, para cada componente conexa, as vizinhanças fechadas como máscaras de bits e enumera exatamente subconjuntos por cardinalidade crescente. A primeira camada que cobre todos os vértices fornece o número de dominação da componente e a contagem de conjuntos dominantes mínimos. Para componentes desconexas, os números são somados e as contagens multiplicadas. Uma testemunha global é validada diretamente contra todos os vértices.

O mesmo fluxo reexecuta a auditoria independente de Cramer que reconstrói os dois grafos a partir dos dados geométricos, preservando a cadeia de dependência.

## Resultados

- **Grafo transportado:** 48 vértices, 30 arestas. A componente não trivial tem 10 vértices, número de dominação 2 e 24 conjuntos dominantes mínimos. Os 38 vértices isolados contribuem com 38. Portanto, `γ(G_t)=40`, com exatamente **24** conjuntos dominantes mínimos.
- **Grafo padrão:** 31 vértices, 156 arestas. A componente não trivial tem 23 vértices, número de dominação 2 e 21 conjuntos dominantes mínimos. Os 8 vértices isolados contribuem com 8. Portanto, `γ(G_s)=10`, com exatamente **21** conjuntos dominantes mínimos.
- As testemunhas têm tamanhos 40 e 10 e foram verificadas como dominantes.

## Interpretação e limites

Os valores são invariantes exatos dos dois grafos simples finitos produzidos pela construção e pela convenção de adjacência adotada. A diferença entre os números de dominação não demonstra, por si, equivalência ou não-equivalência topológica dos objetos subjacentes. Não identifica nem resolve a classe pertinente de torção de Whitehead em C15. A conclusão permanece combinatória e computacionalmente certificada, não topológica.

## Reprodutibilidade

- Verificador: `verificadores/ah7681_c15_domination_invariants.py`
- Workflow: `.github/workflows/ah7681-c15-domination-invariants.yml`
- Execução aprovada: [GitHub Actions 53097455561](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53097455561)