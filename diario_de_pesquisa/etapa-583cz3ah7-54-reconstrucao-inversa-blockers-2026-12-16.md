# Etapa 583-CZ.3-AH.7.54 — reconstrução inversa a partir dos blockers

**Data:** 16/12/2026  
**Estado:** TEOREMA INVERSO FORMALIZADO E VERIFICADOR IMPLEMENTADO; HOMOLOGAÇÃO PENDENTE DE CI E CONFERÊNCIA DO ARTEFATO.

## Pergunta

Dada a família de blockers
\[
\mathcal B=
\{\{c\}:c\in C\}\cup\{\{l,r\}:l\in L,r\in R\},
\]
com L,R,C não vazios e disjuntos, é possível recuperar unicamente o hipergrafo original?

## Teorema inverso

Sim. O blocker de B é
\[
\boxed{b(\mathcal B)=\{L\cup C,\ R\cup C\}.}
\]

### Prova via vertex covers

Um transversal T de B precisa conter cada c∈C, pois {c} é uma hiperaresta de B. Além disso, T∩(L∪R) deve cobrir todas as arestas do grafo bipartido completo K_{m,n}.

Se X⊆L∪R é um vertex cover de K_{m,n}, então necessariamente L⊆X ou R⊆X. Com efeito, se existissem l∈L\\X e r∈R\\X, a aresta {l,r} não seria coberta. Reciprocamente, L e R são vertex covers. Como m,n≥1, ambos são inclusion-minimal, e todo vertex cover que contenha L ou R estritamente não é minimal. Logo os únicos vertex covers mínimos são L e R.

Assim, os únicos transversais mínimos de B são C∪L e C∪R. A reconstrução é exata.

## Unicidade e ressalvas

A unicidade é afirmada na classe de hipergrafos finitos representados como clutters, no universo ativo declarado, com L,R,C não vazios e grafo de pares exatamente um K_{m,n}. A ordem dos lados é irrelevante: trocar L e R apenas troca a ordem das duas hiperarestas.

O operador blocker não retém vértices isolados adicionados artificialmente ao universo, pois eles nunca pertencem a um transversal mínimo. Portanto, não se pode inferir a presença ou ausência de vértices isolados fora do suporte da família. A reconstrução recupera o clutter ativo, não um universo ambiente arbitrariamente ampliado.

A condição de completude do grafo é essencial para este teorema específico. Um grafo bipartido incompleto pode ter vários vertex covers mínimos e, portanto, gerar mais de duas hiperarestas na segunda aplicação do blocker.

## Aplicação AH.7.52

Para L={P01,P10,P13,P17}, R={P04,P05,P11,P18}, C={P20,P24}, a família de blockers contém 18 elementos. A aplicação do blocker novamente recupera exatamente:
\[
\{P01,P10,P13,P17,P20,P24\},
\]
\[
\{P04,P05,P11,P18,P20,P24\}.
\]
A reconstrução recupera os dois sextuplos originais, até permutação.

## Implementação e testes

O script:
- constrói o blocker direto;
- recebe uma família de singletons e pares;
- recupera as duas classes bipartidas por coloração;
- exige conectividade e completude de K_{m,n};
- calcula independentemente o segundo blocker por enumeração exaustiva;
- compara a fórmula inversa com a enumeração;
- valida SHA-256 e proveniência do manifesto.

Testes cobrem K4,4 com núcleo de tamanho dois, caso assimétrico K1,3, remoção de aresta, grafo não bipartido, grafo desconexo, blocker de ordem superior e universo incompleto.

Arquivos:
- scripts/analyze_stage583cz3ah7_54_inverse_blocker_reconstruction.py
- scripts/tests/test_stage583cz3ah7_54_inverse_blocker_reconstruction.py
- .github/workflows/verify-stage583cz3ah7-54.yml

## Limites

A reconstrução não afirma unicidade para blockers arbitrários. Ela vale na classe caracterizada pela presença de singletons C e de pares formando exatamente um K_{m,n} conectado. O resultado é combinatório, não topológico.

## Próxima questão

AH.7.55 deve relaxar a completude de K_{m,n}: estudar grafos bipartidos conectados G=(L,R,E) incompletos e determinar o número, a estrutura e a multiplicidade das hiperarestas em b(B). Em particular, comparar os blockers de G com os vertex covers mínimos e classificar quando a reconstrução ainda produz exatamente duas hiperarestas.
