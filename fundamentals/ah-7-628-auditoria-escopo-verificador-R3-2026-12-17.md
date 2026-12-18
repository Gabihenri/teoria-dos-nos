# AH.7.628 — auditoria de escopo e limites do verificador combinatório de R3

**Data:** 17/12/2026  
**Arquivo auditado:** `scripts/verify_r3_planar_embedding.py`  
**Teste auditado:** `tests/test_verify_r3_planar_embedding.py`  
**Objetivo:** determinar exatamente o que a aprovação do verificador permite concluir e quais propriedades ainda não estão formalizadas.

## 1. Escopo efetivamente verificado

A leitura integral do código confirma que `_inspect` verifica, para cada estado:
- três vértices de crossing distintos e seis portos distintos;
- graus 4 nos crossings e 1 nos portos;
- 18 darts distintos e emparelhamento completo em nove arestas;
- rótulo de strand para cada dart e compatibilidade de rótulos nas arestas;
- alternância das duas strands em darts opostos de cada crossing;
- duas strands distintas em cada crossing, com pares AB, AC e BC exatamente uma vez;
- conectividade de cada strand como caminho único entre dois portos;
- conectividade do grafo, característica de Euler da esfera e incidência dos seis portos numa face comum.

A rotina `validate_planar_r3` verifica adicionalmente:
- identidade dos três crossings antes/depois;
- preservação dos IDs dos seis portos, de suas strands e orientações;
- igualdade cíclica da ordem dos portos na face de fronteira;
- preservação dos rótulos de strands nos darts correspondentes;
- que o emparelhamento de arestas não permaneça literalmente idêntico;
- compatibilidade do over-strand declarado com a ordem de alturas `height_order`.

Esse conjunto é útil como filtro estrutural de uma transcrição fornecida. Não equivale, por si só, a um certificado completo de movimento R3.

## 2. Lacunas lógicas identificadas

### 2.1 Mudança de incidência não caracteriza R3

A condição atual rejeita apenas o caso em que `set(before.edge_pairs) == set(after.edge_pairs)`. Qualquer mudança de emparelhamento que ainda satisfaça os testes de planaridade, caminhos e portos pode passar por esse critério, mesmo que não seja a transformação local específica de Reidemeister III.

É necessário comparar os dois estados com um modelo canônico de R3: três strands, cada par cruzando uma vez, a ordem dos três crossings ao longo de cada strand, e a transformação prescrita dessa ordem, mantendo fixos os seis portos. Sem essa comparação, a condição “mudou o emparelhamento” é necessária para rejeitar uma cópia literal, mas não suficiente para reconhecer R3.

### 2.2 Sinais são declarados, não recalculados

O campo `sign_by_crossing` é uma tabela de sinais fornecida pelo certificado. O código exige valores ±1, mas não os deriva da orientação das strands, da orientação do plano e da escolha over/under.

Uma validação mais forte deve codificar explicitamente:
- orientação do disco/plano;
- direção orientada de cada strand no crossing;
- identificação do over-strand;
- convenção algébrica adotada para o sinal;
- cálculo do determinante correspondente.

Até essa extensão, o sinal deve ser tratado como dado declarado pelo transcritor, não como resultado independentemente verificado pelo programa.

### 2.3 A orientação local não é reconstruída integralmente

`direction_by_port` guarda uma direção em cada porto e o código exige uma entrada e uma saída por strand. Isso não constitui, isoladamente, uma verificação de que a orientação local dos ramos em cada crossing é compatível com a orientação global da strand e com a ordem dos darts.

O caminho conectado reduz a ambiguidade de conectividade, mas o verificador ainda não deriva uma orientação dirigida completa ao longo de cada aresta e através de cada vértice.

### 2.4 O over/under é controlado por uma ordem de alturas global declarada

O código compara `over_by_crossing` com `height_order` em ambos os estados. Isso garante consistência com a ordem global escolhida pelo certificado, mas não prova que essa ordem de alturas representa a geometria tridimensional da figura-fonte. É um modelo de realização declarado.

### 2.5 A fronteira é uma face combinatória, não uma curva geométrica certificada

A incidência dos seis portos numa face comum e a ordem cíclica são verificações combinatórias. Não identificam, por si sós, a curva desenhada em verde nos painéis, nem provam que a isotopia original fixa pontualmente a fronteira do disco. A condição geométrica deve permanecer ligada a evidência externa da figura ou a uma especificação dos autores.

## 3. Contraexemplos conceituais ao alcance da conclusão

Sem alterar o código, podemos descrever duas classes de certificados que a especificação atual não exclui em princípio:
1. um par de estados planares que preserva os seis portos e a estrutura de strands, mas cuja alteração de emparelhamento não é a permutação canônica de um R3;
2. uma tabela de sinais ±1 arbitrária, formalmente válida, mas incompatível com a convenção de sinal que resultaria das orientações e do over/under efetivos.

Essas observações são deduções do contrato implementado, não resultados de uma execução adversarial. Nenhum teste novo foi executado nesta etapa.

## 4. O que uma aprovação atual significa

Se `validate_planar_r3(cert) == []`, a conclusão autorizada é:

> A transcrição fornecida satisfaz as condições combinatórias explicitamente implementadas de duas embeddings planares conectadas com três crossings e seis portos, caminhos de strands e dados declarados de altura/over-strand, com portos preservados.

Não está autorizado concluir, somente com esse retorno:
- que a transição é exatamente um movimento R3;
- que os sinais foram recalculados corretamente;
- que a figura do artigo corresponde à transcrição;
- que o disco geométrico e sua fronteira são os mesmos do argumento original;
- que o exterior fica fixo na isotopia da fonte.

## 5. Plano de fortalecimento, sem alteração prematura do código

1. Definir um esquema canônico orientado para R3 com seis portos, três strands e três crossings.
2. Especificar a ordem dos crossings ao longo de cada strand antes/depois e a bijeção de segmentos que caracteriza a passagem de uma strand através do crossing das outras duas.
3. Derivar a orientação dos ramos a partir dos portos e dos caminhos, em vez de aceitar apenas direções isoladas nos portos.
4. Implementar cálculo de sinal com convenção declarada e testes para inversão de orientação, troca over/under e espelhamento.
5. Adicionar testes adversariais que tentem submeter uma mudança planar não-R3 e sinais incompatíveis.
6. Manter separado o campo de evidência figura→transcrição: nenhum verificador combinatório substitui essa correspondência.

Não foi alterado o verificador nem sua suíte nesta etapa, porque a definição canônica do R3 orientado deve ser fixada matematicamente antes da implementação. Nenhum teste ou CI foi executado.

## 6. Consequência para G2

O verificador atual continua sendo um filtro de consistência estrutural para uma transcrição candidata. Como os dados necessários para transcrever o painel G2 ainda não estão disponíveis, não há certificado a submeter. A limitação do verificador não refuta a operação dos autores; apenas impede que uma futura aprovação estrutural seja confundida com uma prova completa.

**Veredito:** infraestrutura útil, mas com escopo parcial. O próximo trabalho deve formalizar a transformação canônica R3 orientada e o cálculo dos sinais antes de ampliar o código. G2 permanece não homologada e não refutada.
