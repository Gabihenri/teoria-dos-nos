# AH.7.688-C15 — perfil de graus e interface do separador

**Data:** 01/01/2027  
**Estado:** homologada por CI  
**CI:** [53101150870](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53101150870)  
**Verificador:** `verificadores/ah7688_c15_separator_interface_profile.py`  
**Workflow:** `.github/workflows/ah7688-c15-separator-interface-profile.yml`

## Objetivo

Refinar a descrição combinatória do separador mínimo de três vértices, decompondo o grau total de cada vértice em contribuições da componente residual maior, do subgrafo induzido pelo separador e da adjacência ao vértice isolado.

## Resultado certificado

A CI confirmou, para cada vértice (v) do separador, a identidade
[
d_G(v)=d_{L}(v)+d_S(v)+1,
]
em que (L) é a componente residual maior e (S) é o separador. O termo (1) corresponde à aresta incidente ao vértice isolado.

- **Grafo transportado:** graus totais ordenados ([7,8,8]); incidências com (L), ([6,6,6]); (S) induz uma aresta. Perfis por vértice ((d_G,d_L,d_S)): ([(8,6,1),(8,6,1),(7,6,0)]).
- **Grafo padrão:** graus totais ([13,15,19]); incidências com (L), ([10,12,16]); (S) induz um triângulo. Perfis por vértice: ([(13,10,2),(15,12,2),(19,16,2)]).

A identidade foi verificada individualmente em todos os vértices nos dois grafos. A CI terminou com sucesso.

## Interpretação e limite

O resultado confirma que os perfis de grau observados são exatamente explicados pela interface com a componente maior, pelas arestas internas do separador e pela ligação ao vértice isolado. Isso distingue quantitativamente as duas estruturas finitas: uma interface interna com uma aresta no grafo transportado e uma interface triangular no padrão.

A conclusão é exclusivamente combinatória, relativa aos grafos de adjacência finitos construídos. Não demonstra equivalência nem inequivalência topológica das configurações, e não resolve a questão da classe de Whitehead.

## Próxima etapa

Prosseguir para AH.7.689-C15 com uma verificação combinatória independente do perfil rotulado das arestas incidentes ao separador, mantendo explícita a distinção entre evidência de grafo finito e conclusão topológica.
