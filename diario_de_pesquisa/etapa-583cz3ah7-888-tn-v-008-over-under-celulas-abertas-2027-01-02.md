# AH.7.888 — auditoria exata da ordem over/under nas células abertas

**Data:** 02/01/2027  
**Escopo:** cruzamentos genéricos da família PL TN-V-008 nos interiores das células abertas do parâmetro.  
**Estado:** verificador implementado; homologação condicionada à CI.

A AH.886 certifica que há exatamente um ponto de cruzamento projetado por par de fios em cada uma das 109 células abertas. A AH.881 fornece níveis espaciais constantes distintos: z_A=2, z_B=1 e z_C=0. Esta etapa combina os dois fatos em uma verificação executável: em cada célula, reconstrói o ponto de interseção próprio por aritmética racional exata, confirma unicidade geométrica e registra a ordem vertical do par.

A ordem esperada é A sobre B, A sobre C e B sobre C, pois os níveis são estritamente decrescentes nessa ordem. O verificador não infere essa ordem apenas dos nomes: calcula a diferença dos níveis para cada observação.

## Limites

O certificado cobre os cruzamentos próprios nos interiores das células abertas. Não classifica os instantes algébricos de evento, não demonstra por si só a coerência de uma isotopia planar global e não substitui a auditoria completa AH.854. A separação vertical de AH.881 garante que os fios distintos não colidem espacialmente; este teste verifica a ordem sobre/baixo nos pontos de cruzamento projetado genérico.

Verificador: `verificadores/tn_v_008_generic_cell_over_under.py`.  
Workflow: `.github/workflows/tn-v-008-generic-cell-over-under.yml`.


## Resultado CI — 02/01/2027

CI `53230244035`: **success**. Em cada uma das 109 células abertas, o verificador reconstruiu exatamente um ponto de cruzamento próprio para cada par de fios, totalizando 327 observações de cruzamento. A ordem vertical foi constante em todas as observações: A sobre B, A sobre C e B sobre C, compatível com os níveis fixos z_A=2, z_B=1 e z_C=0. Os cálculos das interseções foram feitos com aritmética racional exata.

**Limite:** a certificação cobre os interiores das células abertas. Não classifica diretamente os instantes algébricos de evento, não prova a auditoria completa AH.854 e não substitui a análise de isotopia ambiente já registrada em AH.881/AH.885.

## Reexecução após correção do polinômio de orientação — 02/01/2027

A partição anterior em 109 células dependia da fórmula de orientação incorreta identificada na auditoria AH.854. O verificador AH.888 foi atualizado para usar a função corrigida e agora espera **443 células abertas**, correspondentes aos 221 instantes algébricos globais da partição corrigida. A expectativa de 443 observações por par foi ajustada; os níveis espaciais permanecem (z_A=2,z_B=1,z_C=0).

A CI AH.888 run 2 (`53269226452`) está executando a reconstrução racional dos cruzamentos e a checagem da ordem over/under nas 443 células. A aprovação anterior de 109 células é histórica e não é usada como evidência da partição corrigida. O resultado atual será registrado somente após a CI concluir.

### Ajuste da contagem de células — 02/01/2027

A primeira tentativa de reexecução (run 2, `53269226452`) imprimiu células numeradas de 0 a 221 e falhou apenas porque a expectativa havia sido definida incorretamente como 443. A função `event_cells` gera os intervalos entre raízes globais distintas; com 221 raízes interiores, o número correto de intervalos é **222**, não 443. A contagem 443 reportada por AH.886 corresponde a uma contabilidade de verificações de células adjacentes/eventos, não ao número de intervalos globais retornados por `event_cells`.

O verificador AH.888 foi corrigido para 222 células e 222 observações por par (666 no total). A CI run 3 foi disparada. O run 2 não encontrou falha de cruzamento nem de ordem vertical; terminou na asserção de contagem de células. A nova CI precisa confirmar a execução integral com a expectativa corrigida.

## Resultado revalidado — run 4 (02/01/2027)

CI AH.888 run 4 (`53269302894`): **success**. O verificador executou sobre a partição corrigida:
- 222 células abertas entre os 221 instantes algébricos globais;
- 666 observações de cruzamento (um por par AB, AC e BC em cada célula);
- ordem vertical estável em todas: A sobre B, A sobre C e B sobre C;
- níveis (z_A=2,z_B=1,z_C=0), sem igualdade de alturas.

A saída de cada célula reconstrói o ponto de interseção próprio por aritmética racional exata. Assim, a ordem over/under nos interiores das 222 células está revalidada com a interpolação PL corrigida. O teste não classifica diretamente os instantes algébricos; a conclusão nos instantes de evento depende da análise espacial/PL complementar e não homologa AH.854.
