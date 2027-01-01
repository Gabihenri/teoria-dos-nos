# AH.7.696-C15 — conectividade por vértices dos núcleos

**Data:** 01/01/2027  
**Estado:** homologada por CI  
**Execução:** [GitHub Actions 53105789289](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53105789289)

## Resultados certificados
- **Transportado:** conectividade por vértices 3; existe um único corte mínimo encontrado, formado pelos três vértices do lado do separador. A remoção produz seis componentes unitárias.
- **Padrão:** conectividade por vértices 2; foram encontrados dois cortes mínimos de tamanho 2. O corte exibido como testemunha é S0,S2; sua remoção produz componentes de tamanhos [1,1,1,1,1,1,10].

## Interpretação e limites
Os núcleos diferem na conectividade por vértices: 3 no transportado e 2 no padrão. A CI confirmou a enumeração dos cortes de tamanhos até o primeiro nível em que ocorre desconexão. A etapa seguinte deverá caracterizar individualmente os dois cortes mínimos do padrão, sem extrapolar a conclusão para os objetos topológicos originais.

## Reprodutibilidade
Verificador: verificadores/ah7696_c15_incidence_core_vertex_connectivity.py. CI 53105789289 concluída com sucesso. Resultado restrito aos grafos finitos bipartidos de incidência.
