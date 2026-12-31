# Programa e método matemático

## 1. Objeto central

Um nó será tratado como uma classe de embeddings
$$
K:S^1\hookrightarrow S^3,
$$
sob isotopia ambiente. Um enlace com m componentes é a imagem de um embedding da união disjunta de m círculos. Para problemas com extremidades, o objeto adequado pode ser um arco próprio ou um tangle; não se deve fechar um arco de modo arbitrário e transportar conclusões do enlace resultante de volta ao problema relativo.

A escolha entre as categorias suave e PL é parte dos dados matemáticos. Uma prova na categoria suave não é, sem argumento adicional, uma prova PL; analogamente, resultados para embeddings tame não cobrem embeddings selvagens.

## 2. Hierarquia de afirmações

| Rótulo | Significado | O que não autoriza |
|---|---|---|
| Definição | Fixação de um objeto ou convenção | Conclusões além da definição |
| Lema / proposição | Afirmação demonstrada sob hipóteses explícitas | Generalização sem prova |
| Teorema | Resultado demonstrado com dependências verificáveis | Alegação de novidade automática |
| Verificado computacionalmente | Código/testes confirmam instâncias ou propriedades especificadas | Prova de uma afirmação universal |
| Evidência numérica | Padrão observado em dados ou simulação | Exatidão ou demonstração |
| Conjectura | Afirmação ainda sem prova | Tratar como resultado |
| Em investigação | Questão ou construção incompleta | Conclusão positiva ou negativa |

Uma execução de CI só tem significado em relação ao conteúdo do teste, às hipóteses codificadas, à independência do verificador e ao commit executado.

## 3. Estrutura mínima de uma demonstração

Cada resultado matemático desenvolvido como capítulo deverá conter:

1. **Contexto e motivação:** qual problema está sendo tratado e por que surge.
2. **Definições e convenções:** espaços, categorias, orientações, parametrizações e equivalências.
3. **Hipóteses:** todas as condições usadas, incluindo genericidade, compacidade, regularidade e condições de fronteira.
4. **Enunciado:** quantificadores e conclusão sem ambiguidade.
5. **Prova:** cadeia de implicações, justificativa de cada passagem e indicação de resultados externos.
6. **Dependências:** lemas anteriores e referências bibliográficas.
7. **Exemplos e contraexemplos:** teste de alcance e limites.
8. **Auditoria:** código, dados, certificados e testes, quando houver.
9. **Limitações:** o que a prova não estabelece.

## 4. Linhas matemáticas e suas interfaces

### 4.1 Topologia de nós e enlaces

A equivalência é a isotopia ambiente. Diagramas regulares são representações planas com dados de sobre/baixo. O teorema de Reidemeister relaciona equivalência de enlaces tame a sequências finitas de movimentos locais I, II e III, além de isotopia planar. O repositório mantém argumentos suave e PL separados.

### 4.2 Arcos próprios e tangles

Para fios abertos, a fronteira e os extremos fazem parte do problema. A isotopia relativa à fronteira é mais forte que uma equivalência obtida depois de fechar os arcos. Qualquer fechamento auxiliar deve vir acompanhado de uma demonstração de que a conclusão independe da escolha do fechamento.

### 4.3 Geometria PL e vizinhanças regulares

Uma triangulação abstrata de uma bola PL não identifica, por si só, um embedding espacial específico com um arco padrão. É necessário verificar a realização concreta, as interseções dos simplexos, a compatibilidade das faces e a extensão da equivalência ao ambiente.

### 4.4 Ações e estabilizadores

Quando um grupo de tranças atua sobre classes de tangles ou multicurvas, é preciso especificar o grupo, o espaço de objetos, o homomorfismo de ação, o núcleo e o estabilizador. Um estabilizador calculado para um invariante pode ser maior que o estabilizador geométrico do objeto; invariantes incompletos não classificam automaticamente tangles.

## 5. Política de síntese

Os registros AH permanecem como caderno técnico cronológico. A publicação integrada deverá selecionar famílias coerentes de resultados, reconstruir suas dependências e só então apresentá-las como capítulos. Não se converterá a numeração de etapas em numeração de teoremas: são identificadores de auditoria, não uma hierarquia de importância matemática.

## 6. Referências de partida

As fontes e as ressalvas bibliográficas estão reunidas em [Bibliografia](../bibliografia/README.md). Entre as referências já registradas estão Rolfsen, Lickorish, Kawauchi, Prasolov–Sossinsky e o trabalho de Queffelec sobre o teorema de Reidemeister. A presença na lista não significa que todas as afirmações do projeto tenham sido verificadas contra cada fonte.
