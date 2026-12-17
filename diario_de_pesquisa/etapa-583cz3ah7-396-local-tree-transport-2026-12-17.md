# Etapa 583-CZ.3-AH.7.396 — transporte das mudanças de árvores geradoras locais

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

A equivalência entre a apresentação do grafo de espaços e a apresentação celular global persiste quando se alteram, independentemente, as árvores geradoras locais das quatro superfícies-vértice? As inclusões das cinco circunferências de colagem continuam compatíveis?

## Alterações de implementação

1. `cellular_fundamental_group(complex_data, tree_edges=None)` em AH.381 aceita uma árvore geradora explícita e valida:
   - exatamente (V-1) arestas;
   - identificadores válidos;
   - ausência de ciclos;
   - conectividade.
2. `graph_of_surfaces_presentation(..., local_trees=None)` em AH.385 propaga uma árvore local por superfície ao construir os grupos-vértice e as palavras das fronteiras.
3. AH.394 propaga as mesmas árvores aos caminhos conectores, aos laços dos geradores locais e aos laços associados às letras estáveis. Isso evita comparar apresentações construídas com árvores diferentes das usadas no mapa geométrico.

## Experimento exaustivo finito

Para cada uma das quatro superfícies-vértice, foram construídas duas árvores geradoras determinísticas distintas pela ordenação direta e reversa das arestas. Foram avaliadas todas as (2^4=16) combinações.

Em todas as 16 configurações:
- apresentação com 118 geradores e 113 relatores;
- 113 eliminações unitárias de Tietze;
- cinco geradores sobreviventes e nenhum relator;
- todos os 113 relatores mapeiam à identidade na base celular;
- as cinco relações de identificação de fronteira mapeiam à identidade;
- as imagens dos cinco geradores sobreviventes geram o grupo livre celular (F_5), confirmado pelo grafo de Stallings dobrado ser a rosa de posto 5.

As 16 configurações produziram **16 conjuntos distintos de palavras para os geradores sobreviventes**. Portanto, a mudança de árvores locais não é meramente nominal: ela altera efetivamente as palavras que representam as bases na apresentação celular.

A superfície quociente permanece orientável de gênero 2, com duas componentes de fronteira e posto livre (2g+b-1=5).

## Conclusão matemática

Para cada configuração, as eliminações de Tietze identificam a apresentação de origem com uma apresentação livre de posto 5. O mapa induzido envia os cinco geradores livres a uma família que gera o (F_5) celular. Assim, obtém-se um epimorfismo (F_5\to F_5); pela propriedade de Hopf dos grupos livres finitamente gerados, esse epimorfismo é um isomorfismo.

A verificação é exaustiva para as 16 escolhas especificadas na fixture AH.386, não para todas as árvores geradoras possíveis de superfícies arbitrárias.

**Limite:** não foi produzido nesta etapa um mapa inverso explícito em palavras de Nielsen para cada uma das 15 configurações não canônicas. O certificado de inversa explícita da AH.394 permanece válido para a configuração canônica. A presente etapa certifica, para as alternativas, a anulação de relações e o isomorfismo por sobrejetividade + Hopficidade, não uma sequência de Nielsen exibida.

## Arquivos

- `scripts/verify_stage583cz3ah7_396_local_tree_transport.py`
- `scripts/tests/test_stage583cz3ah7_396_local_tree_transport.py`
- `.github/workflows/verify-stage583cz3ah7-396.yml`
- Atualização de `scripts/verify_stage583cz3ah7_381_fundamental_group_presentations.py`
- Atualização de `scripts/verify_stage583cz3ah7_385_finite_graph_of_surfaces.py`
- Atualização de `scripts/verify_stage583cz3ah7_394_full_graph_to_cellular_isomorphism.py`

## CI

[Execução AH.396 50061862951](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50061862951): sucesso; verificador principal aprovado e quatro testes aprovados.

Regressões AH.394 e AH.395 passaram após as alterações de compatibilidade nas rotinas compartilhadas:
- [AH.394 — 50061755145](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50061755145)
- [AH.395 — 50061755144](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50061755144)

Etapa homologada para a fixture AH.386 e para as 16 combinações locais enumeradas.
