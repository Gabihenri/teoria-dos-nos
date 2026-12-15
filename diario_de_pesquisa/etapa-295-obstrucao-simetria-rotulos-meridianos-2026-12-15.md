# Etapa 295 — Obstrução por simetria à identificação de m_i — 15/12/2026

## Pergunta

Qual dos meridianos m1, m2, m3 do diagrama de Meilhan corresponde à cúspide geométrica knot-strand da triangulação de oito tetraedros?

## Dados já certificados

1. A triangulação semissimplicial tem três cúspides: duas classes de quatro triângulos, correspondentes aos crossing circles, e uma classe de 24 triângulos, identificada documental e combinatoriamente como a knot-strand cusp.
2. Os ciclos periféricos mu_s e lambda_s pertencem a essa cúspide e foram transportados para a apresentação semissimplicial de pi1.
3. Meilhan rotula os três componentes por m1,m2,m3 e fixa a convenção dos meridianos positivos.
4. Ainda não foi construído um mapa marcado que leve o ponto-base e os ciclos periféricos da triangulação aos arcos nomeados do diagrama.

## Auditoria nova: simetria do diagrama completo

A substituição cíclica
m1 -> m2 -> m3 -> m1,
n1 -> n2 -> n3 -> n1
induz a permutação de cruzamentos
(C1 C2 C3)(C4 C5 C6).

O novo script scripts/borromean_strand_component_label_obstruction.py verifica, usando as tabelas já certificadas das Etapas 287 e 288, que:
- a tabela completa de incidências dos seis cruzamentos é preservada equivariantemente;
- as três palavras de Gauss over/under são preservadas equivariantemente;
- a ação tem ordem exata três e é transitiva em {m1,m2,m3}.

A Etapa 285 já havia verificado a preservação exata dos seis relatores de Wirtinger e a permutação cíclica das três longitudes preferidas. A presente etapa amplia a auditoria para as incidências e palavras de Gauss, não apenas para as relações algébricas.

## Conclusão

**Resultado negativo, mas rigoroso:** os dados atuais do diagrama de Meilhan, sem uma identificação marcada com a triangulação, não selecionam um índice único. As três atribuições da knot-strand cusp a m1, m2 ou m3 são indistinguíveis sob a simetria cíclica certificada.

Isso não prova que uma correspondência marcada seja impossível. Prova apenas que ela não pode ser deduzida da tabela de incidências, das palavras de Gauss ou da apresentação de Wirtinger sem acrescentar uma escolha geométrica que quebre a simetria.

## Dado mínimo que falta

É necessário construir um mapa marcado que especifique:
1. qual componente do diagrama corresponde à knot-strand cusp;
2. como sua orientação corresponde à orientação periférica da triangulação;
3. como o meridiano positivo mu_s é transportado ao pequeno laço meridiano de Meilhan;
4. o caminho baseado entre o ponto-base semissimplicial e um arco nomeado m_i;
5. a compatibilidade da longitude periférica.

Sem esses dados, não é legítimo declarar m1, m2 ou m3.

## Classificação

- **Certificado:** simetria cíclica da tabela de incidências e das palavras de Gauss.
- **Demonstrado:** os dados atuais não determinam um índice único.
- **Em aberto:** mapa ambiente marcado entre as duas apresentações.
- **Não alegado:** impossibilidade de construir esse mapa; novidade topológica; identificação de qualquer m_i.

## Próxima etapa

Construir um representante explícito do mapa marcado. Começar por comparar o diagrama geométrico de Ibarra–Mathews–Purcell com a codificação de Gauss de Meilhan e procurar uma bijeção de cruzamentos/arcos que preserve over/under, orientação e rotação local. Se as fontes não fixarem essa bijeção, documentar exatamente a liberdade de simetria que resta, sem escolher um rótulo arbitrariamente.

## Referências

- D. Ibarra, D. V. Mathews e J. S. Purcell, *On Geometric Triangulations of Double Twist Knots*, §2.1, Tabela 2.2 e Figura 2.3(B).
- J.-B. Meilhan, *Linking number and Milnor invariants*, Exemplo 3.6 e nota 2.
- Certificados e scripts das Etapas 285–294.
