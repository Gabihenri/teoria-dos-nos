# AH.7.634 — testes de invariância local por reindexação

**Data:** 17/12/2026  
**Base:** AH.7.630–633.

## 1. Auditoria do código

A auditoria identificou e corrigiu a dependência rígida dos nomes A/B/C no validador completo. `_inspect` agora deriva as três strands a partir de `strand_by_port`, constrói os três pares de crossing por combinações dessas labels e valida os caminhos para cada label detectada. `validate_planar_r3` verifica `height_order` contra o conjunto de labels efetivamente declarado e percorre todas elas. Os nomes dos crossings continuam identificadores livres, desde que sejam usados consistentemente.

## 2. Testes adicionados

Foram acrescentados quatro testes em `tests/test_verify_r3_planar_embedding.py`:
1. rotação cíclica da lista de quatro darts de um crossing, sem inverter a orientação do plano, preserva o sinal local;
2. permutar a ordem de armazenamento de crossings, portos, mapas, rotações e pares de arestas não altera o sinal local;
3. renomear strands A/B/C para X/Y/Z e crossings vAB/vAC/vBC para qXY/qXZ/qYZ preserva o sinal local calculado;
4. o certificado completo renomeado, incluindo before/after, altura, over-strands e identificadores de crossings, é aceito pelo validador generalizado.

## 3. Estado de execução

Commits: testes locais AH.7.634 `7679d10eaf8a3ec38b7de062f02f20deb2cff267`; generalização do validador `ec713f40108fc8475100ea990184a24c43a1efef`; teste de certificado completo `09b28716b6757e1ecfc4c0eb62e71506a765c081`.

A consulta de execuções GitHub Actions para o commit final `09b28716b6757e1ecfc4c0eb62e71506a765c081` não retornou uma execução associada. O workflow dedicado declara gatilhos `push` e `pull_request` para os caminhos alterados, mas a execução ainda não foi observada. Assim, os quatro testes novos e a generalização estão **publicados, porém sem execução/CI confirmada**. A aprovação AH.7.633 (run `50201335678`) antecede estas mudanças e não as cobre.

## 4. Conclusões

O validador completo deixou de exigir literalmente A/B/C. A aceitação de um certificado integralmente renomeado está agora especificada por teste, mas aguarda execução automatizada. A alteração generaliza o formato dos identificadores; não altera as hipóteses geométricas do lema de sinal.

Próxima etapa:
- obter execução real dos quatro testes recém-adicionados e confirmar CI;
- ampliar a transformação de renomeação para permutar também os IDs dos portos e darts, sem alterar incidências;
- auditar a invariância de `height_order` e os efeitos de permutações de orientação em certificados completos.

G2 permanece **não homologada nem refutada**.

## 5. AH.7.635 — renomeação integral de portos e darts

Foi acrescentado um quinto teste que transforma simultaneamente:
- labels das strands: A/B/C → omega/beta/alpha;
- IDs dos crossings: vAB/vAC/vBC → cross_9/cross_2/cross_7;
- IDs dos seis portos;
- IDs dos 18 darts;
- ordem de armazenamento dos crossings, portos, mapas, rotações e pares de arestas.

A transformação preserva as rotações locais, a orientação dos portos, as incidências e a ordem de alturas. O teste exige que validate_planar_r3 aceite o certificado transformado completo.

Commit do teste: 3f2f32a65abb587f75a252fca869543c781dc9d1.

A consulta GitHub Actions por esse SHA não retornou execução associada. Portanto, este quinto teste está publicado, mas não executado/CI confirmada. A transformação foi especificada no teste; ainda não há resultado de execução que permita declarar a invariância empiricamente aprovada.

**Limite:** renomear identificadores não é o mesmo que inverter a orientação de uma strand ou espelhar o plano. Essas operações alteram dados geométricos/orientados e exigem testes separados. G2 permanece não homologada nem refutada.

## 6. AH.7.636 — simetrias de orientação no certificado completo

Foram acrescentados dois testes de nível de certificado:

1. **Reversão de orientação de strands.** O teste percorre os oito subconjuntos de {A,B,C}, incluindo nenhuma reversão e a reversão simultânea das três. Em cada strand selecionada, troca os sinais +1/-1 dos seus dois portos, tanto em `before` como em `after`. Para cada crossing, a previsão é multiplicar o sinal por -1 se exatamente uma das duas strands incidentes foi invertida; caso contrário, o sinal permanece. A tabela de sinais transformada é submetida ao validador completo.
2. **Reflexão do plano.** O teste inverte a ordem cíclica dos quatro darts em cada crossing, em `before` e `after`, e troca o sinal declarado de todos os crossings. O certificado refletido é submetido ao validador completo.

Commit dos testes: `caca874f8c75cdcac510811a33a3c5360d87420d`.

A consulta de GitHub Actions para esse commit não retornou execução associada. Os testes estão publicados, mas não executados/CI confirmada. Nenhuma conclusão empírica de aprovação é declarada nesta etapa.

### Regra matemática testada

Para um crossing entre strands i e j, com orientações independentes, a reversão de uma única tangente troca o sinal do determinante; reverter ambas mantém o sinal. Assim, para um conjunto R de strands invertidas:

`sign_R(i,j) = sign(i,j) × (-1)^(|{i,j} ∩ R|)`.

A reflexão do plano troca a orientação ambiente e, mantendo as orientações das strands, multiplica todos os sinais por -1. Esses são resultados algébricos da antissimetria do determinante e da mudança de orientação do plano; os testes verificam se a implementação completa respeita essas leis.

**Limites:** os testes são sobre a fixture combinatória já definida; não validam a transcrição de uma figura externa. G2 continua não homologada nem refutada.

## 7. AH.7.637 — composição das simetrias

Foi acrescentado um teste de certificado completo para a composição entre reversões de orientação das strands e reflexão do plano.

O teste percorre os oito subconjuntos `R ⊆ {A,B,C}` e verifica:

- **Comutatividade:** reverter as strands de `R` e depois refletir produz exatamente o mesmo certificado que refletir e depois reverter `R`.
- **Validade:** cada certificado composto é aceito por `validate_planar_r3`.
- **Involução composta:** aplicar novamente a mesma reversão de `R` e a mesma reflexão recupera exatamente o certificado inicial.

A lei resultante para cada crossing entre `i` e `j`, com `m∈{0,1}` indicando reflexão, é:

`sign_(R,m)(i,j) = sign(i,j) × (-1)^(|{i,j}∩R| + m)`.

Na fixture testada, as operações formam uma ação comutativa de `(Z/2Z)^4`: três geradores de reversão independentes e um gerador de reflexão. A afirmação é sobre a representação de sinais/orientações implementada no certificado; não classifica todas as simetrias geométricas de qualquer tangle.

Commit do teste: `2349c037a07206236eaf88cfd4c3a6f3d7a1eb8f`.

A consulta GitHub Actions para esse commit não retornou execução associada. Teste publicado, sem execução/CI confirmada. G2 continua não homologada nem refutada.

## 8. AH.7.638 — órbita e estabilizador das simetrias

Foram acrescentados dois testes combinatórios para a ação gerada pelas três reversões independentes de strands e pela reflexão do plano:

1. **Órbita do certificado completo:** enumera os 16 elementos do grupo de transformações e verifica que a fixture tem órbita de cardinalidade 16 e estabilizador trivial. Cada elemento da órbita também deve ser aceito pelo validador.
2. **Órbita do vetor de sinais:** projeta a ação nos três sinais dos crossings `AB`, `AC`, `BC` e verifica que aparecem os oito vetores possíveis de `{-1,+1}^3`.

A diferença entre as duas órbitas é estrutural: o certificado completo retém as direções dos portos e a rotação local, distinguindo as 16 transformações; o vetor de sinais esquece essa informação e tem apenas oito imagens. Em particular, a reversão simultânea das três strands preserva os três sinais, embora altere as orientações registradas no certificado. Isso explica a perda de informação na projeção para sinais.

Commit dos testes: `c2c36c7a79eca37417296954767227a50e8c9f64`.

**Escopo:** classificação exata da ação finita sobre a fixture atual, não classificação de todos os certificados R3 possíveis nem de classes de isotopia de tangles. Os resultados são testes publicados; a execução CI deve ser consultada separadamente. G2 permanece não homologada nem refutada.

## 9. AH.7.639 — perda de informação na projeção para descritores reduzidos

Dois testes foram acrescentados para tornar explícita a insuficiência do vetor de sinais e de um descritor que omite as orientações dos portos:

- **Mesmo vetor de sinais, certificados distintos:** a reversão simultânea das três strands em `before` e `after` produz certificado diferente do original, mantém `sign_by_crossing` idêntico e continua sendo aceito pelo validador.
- **Descritor sem orientações:** ao projetar o estado para `(crossing_vertices, rotation, edge_pairs, strand_by_dart)`, os estados original e globalmente revertido coincidem. Logo, essa projeção também não distingue os dois certificados.

Conclusão finita: para distinguir a transformação global de reversão nesta fixture, o descritor precisa reter informação de orientação equivalente a `direction_by_port` (ou um dado derivado que a recupere). O vetor de sinais, isoladamente, não basta. Não se afirma minimalidade absoluta desse campo entre todas as codificações possíveis.

Commits dos testes: `25db235d` e correção `a88a3afe`.

**Status:** testes publicados. A execução de CI deve ser consultada; não se presume aprovação. Escopo restrito à fixture sintética. G2 continua não homologada nem refutada.


## 10. AH.7.640 — identificabilidade pela assinatura conjunta de orientação e rotação

Foi acrescentado um teste que enumera os 16 elementos da ação de simetria da fixture (três reversões independentes de strands e reflexão do plano) e compara três projeções:

- direction_signature: orientações dos seis portos, antes e depois;
- rotation_signature: ordens cíclicas locais dos crossings, antes e depois;
- joint_signature: par ordenado dessas duas assinaturas.

Resultados exatos na órbita finita testada:

| Assinatura | Número de valores distintos |
|---|---:|
| Orientações dos portos | 8 |
| Rotações locais | 2 |
| Par conjunto | 16 |
| Certificados completos | 16 |

Assim, na órbita da fixture, a assinatura conjunta é injetiva: distingue os 16 elementos e identifica qual transformação do grupo foi aplicada. Cada certificado transformado continua aceito por validate_planar_r3.

Interpretação: as orientações dos portos distinguem as oito escolhas de reversão das strands; a rotação local distingue a reflexão. Juntas, separam todas as 16 transformações. O vetor de sinais não foi necessário para identificar a transformação quando essas duas informações são mantidas, pois os sinais são recalculáveis pelo determinante a partir da orientação, rotação e escolha over/under.

Qualificação: isto não demonstra minimalidade universal, nem que os campos são independentes em qualquer classe de certificados. É uma prova de identificabilidade finita para a ação especificada sobre a fixture atual. Incidências, caminhos, altura e over/under permanecem dados estruturais necessários para validar o certificado R3; o teste de órbita não os elimina.

Commit do teste: 2b47762155652b0fd95e24230ff343c041fde3c2.

Status: teste publicado; consultar execução CI separadamente. G2 continua não homologada nem refutada.


## 11. AH.7.641 — reconstrução dos caminhos orientados a partir dos portos

Foi acrescentado teste sobre a fixture para verificar a reconstrução de cada strand a partir dos dados de fronteira e da rotação combinatória, tanto em `before` quanto em `after`:

- cada uma das três strands tem exatamente dois crossings na ordem orientada;
- o mapa `_forward_dart_at_crossings` encontra exatamente um dart forward em cada um desses crossings;
- os dois darts forward são distintos;
- os pares de crossings obtidos são os esperados para cada strand;
- a ordem dos dois crossings em cada strand é invertida entre `before` e `after`, conforme a condição R3 já codificada no validador.

Este teste verifica a reconstrução dos caminhos **dentro da estrutura combinatória fornecida**. Não reconstrói coordenadas euclidianas, não determina a geometria dos arcos da figura original e não prova isotopia relativa à fronteira. Também não prova unicidade global de embeddings fora da fixture: a conclusão é local ao modelo finito e aos dados fornecidos.

Commits dos testes: `ec499ee51f81c39a9708f8a3e042b7405a5569d7` (primeira versão) e `beaa7fad7c56613dab130eda544727b87b32113b` (assertivas refinadas).

Status: teste publicado; CI a consultar. G2 continua não homologada nem refutada.


## 12. AH.7.642 — invariância da ordem cíclica da fronteira sob reindexação

Foi acrescentado teste que extrai a face comum dos seis portos por `_inspect` e `_boundary_order`, e então altera apenas a representação/ordem de armazenamento:

- reverte a ordem das listas de crossings, portos, mapas e pares de arestas;
- faz uma rotação cíclica dos quatro darts em cada crossing, sem reflexão;
- preserva as incidências e a orientação combinatória subjacentes.

O teste exige que a face externa continue identificável, que a sequência de portos permaneça a mesma até rotação cíclica (não reflexão) e que contenha exatamente os seis portos. A comparação é feita por equivalência cíclica orientada, não por igualdade literal de tuplas.

**Escopo:** invariância da extração da fronteira sob mudanças de armazenamento na fixture. Não é uma reconstrução independente da face a partir de dados geométricos, nem prova que a fronteira desenhada no artigo coincide com a fixture. Também não prova isotopia relativa à fronteira.

Commit do teste: `8bcf02b66e36d04df9c382c958c0695a9fc48320`.
Status: teste publicado; CI a consultar. G2 continua não homologada nem refutada.


## 13. AH.7.643 — reflexão e orientação cíclica da fronteira

Foi acrescentado teste que reflete a ordem cíclica local em cada vértice de crossing, mantendo fixos os IDs dos darts, as incidências, os portos, as arestas e os rótulos de strands. Na fixture, a extração da face comum dos seis portos produz a sequência inversa da original, até rotação cíclica. O teste também confirma que a sequência refletida não é equivalente à original por mera rotação cíclica.

**Conclusão delimitada:** a orientação cíclica da fronteira muda sob reflexão do plano, enquanto a ordem cíclica não orientada (identificada também sob reversão) é preservada. Resultado verificado apenas para a fixture e para a operação combinatória de reflexão implementada. O teste não demonstra equivalência topológica relativa à fronteira entre diagramas, nem identifica a reflexão da figura publicada.

Commit do teste: `336a05e20d288436f9453359f60584ed4f073f4f`.
Status inicial: teste publicado; CI a consultar. G2 continua não homologada nem refutada.


## 14. AH.7.644 — unicidade da face de fronteira

A inspeção das faces da embedding planar da fixture encontrou exatamente uma face contendo os seis darts dos portos. A estrutura do cálculo de faces é uma decomposição em ciclos da permutação de faces; ainda assim, o verificador não deve depender da escolha arbitrária da primeira candidata.

Foi endurecida a validação: `_inspect` agora exige exatamente uma face comum aos seis portos e reporta a quantidade encontrada; `_boundary_order` retorna uma ordem somente quando há uma única face candidata, retornando `None` em caso de zero ou múltiplas candidatas. O teste verifica a unicidade em `before` e `after` e injeta uma duplicata artificial para garantir que a função não selecione silenciosamente a primeira ocorrência.

**Resultado:** unicidade confirmada na fixture e comportamento defensivo implementado para entradas ambíguas. A duplicação artificial testa a função de extração, não representa uma segunda face válida numa embedding planar regular. A unicidade decorre estruturalmente dos ciclos disjuntos da permutação de faces, desde que a lista de faces tenha sido gerada corretamente.

Commits: verificador `fd6718a269335aad9b6ed3ea088f131c10624f41`; teste `44c943d40152c0c78f15f9c82a118bf0536f125c`.
Status: alterações publicadas; CI a consultar. G2 continua não homologada nem refutada.


### Nota de homologação AH.7.644

A primeira execução após a alteração do verificador falhou porque um teste preexistente de não-planaridade ainda procurava a mensagem antiga (`common face`), enquanto o validador passou a emitir a mensagem mais específica `exactly one face`. A regra matemática não falhou: o teste foi atualizado para aceitar a mensagem explícita de unicidade. Commit corretivo de teste: `475d016d9e7e680610c4f870ec057fd54a7e4e24`. A execução GitHub Actions `50202820409` concluiu compilação e todos os testes orientados R3 com sucesso. Portanto, AH.7.644 está CI aprovada após correção do contrato textual do teste.


## 15. AH.7.645 — mutações de incidência de portos e arestas

Foram adicionados dois testes de mutação sobre a fixture:

1. **Atribuição de porto a outra strand:** altera o rótulo de `pA0` de A para B, sem mudar dart, arestas ou rotação. `_inspect` deve rejeitar a inconsistência entre o rótulo do porto e o dart incidente (e/ou a estrutura de dois portos por strand).
2. **Rewire entre strands:** substitui a aresta `(aABp, pA0d)` por `(aABp, pB0d)`, mantendo nove pares e a cobertura de darts, mas conectando rótulos de strands diferentes. `_inspect` deve rejeitar explicitamente aresta entre strands distintas.

**Interpretação:** os testes isolam duas camadas de integridade: associação porto–strand e compatibilidade de rótulos nas arestas. Não afirmam que qualquer mutação de incidência que preserve o número de arestas altera a planaridade; aqui as mutações são inválidas antes da análise de faces por violarem a estrutura das strands. Ainda não foi estabelecida uma classificação exaustiva das mutações que preservam planaridade e mudam a ordem cíclica da fronteira.

Commit dos testes: `f19c542d8cf2daaf7e2433fa581dff2d592f1a63`. CI a consultar.


### Nota de correção e homologação AH.7.645

A primeira execução revelou dois problemas nos próprios testes de mutação: (i) a reatribuição de porto podia levar o verificador a um `KeyError` durante a construção da adjacência, em vez de retornar erros de validação; (ii) o rewire inicial não preservava o emparelhamento perfeito dos darts, logo não isolava a incompatibilidade entre strands. Corrigimos ambos: `_inspect` agora interrompe a análise antes da travessia de caminhos quando rótulos locais já são inconsistentes, e o teste de rewire troca simultaneamente os parceiros de duas arestas, mantendo os 18 darts emparelhados exatamente uma vez. A execução `50203029318` concluiu compilação e os 33 testes com sucesso. Commits corretivos: verificador `204ec44e4c6e18c83eae8c85d5051f700935ea3f`; teste `4a560231989c5ff804aff1aa4eca01c30adbbdff`. AH.7.645 CI aprovada.


## 16. AH.7.646 — enumeração de anexações porto–strand que preservam rótulos

Foi acrescentado um teste de enumeração finita das anexações dos seis portos às seis extremidades terminais dos darts. A enumeração mantém cada porto ligado apenas a uma extremidade com o mesmo rótulo de strand e considera, independentemente para A, B e C, a permutação ou não dos dois portos de cada strand: `2^3 = 8` configurações.

Para cada configuração, o teste reconstrói os pares de arestas, executa `_inspect` e, quando aceita, exige que `_boundary_order` retorne uma sequência contendo exatamente os seis portos. A configuração original (sem permutações) deve permanecer aceita. Assim, o teste não presume que toda troca de anexação seja inválida; mede quais candidatas passam pelas condições implementadas.

**Limite:** esta é uma enumeração de oito anexações que preservam rótulos, não uma enumeração de todas as possíveis embeddings planares nem de todas as mutações de incidência. O teste ainda não conclui se uma configuração aceita altera a ordem cíclica da fronteira; essa classificação depende do resultado efetivo da execução e de uma comparação de ciclos entre candidatas.

Commit do teste: `9faf10b09af712d7d01300a13929a65b91712eff`. GitHub Actions `50203175087` localizada e ainda em fila no momento do registro. CI pendente.


### Homologação AH.7.646

A execução GitHub Actions `50203175087` concluiu compilação e os 34 testes com sucesso. A enumeração finita passou: as oito configurações foram processadas, a configuração original permaneceu aceita e toda configuração aceita produziu uma ordem de fronteira única com os seis portos. O teste atual não registra no relatório quantas das sete configurações permutadas foram aceitas; portanto, não afirmamos ainda se há ciclos de fronteira distintos entre as configurações aceitas. AH.7.646 CI aprovada, com classificação combinatória da enumeração ainda parcial.


## 17. AH.7.647 — classificação dos ciclos de fronteira na enumeração

A enumeração foi refinada para comparar as sequências de portos até rotação cíclica, primeiro preservando a orientação e depois identificando também uma sequência com sua reversa.

Resultado observado na execução de CI:
- configurações enumeradas: 8;
- aceitas por `_inspect`: 8;
- rejeitadas: 0;
- classes de ciclos orientados, módulo rotação: 4;
- classes não orientadas, módulo rotação e reversão: 4.

Cada uma das quatro classes aparece duas vezes entre as oito escolhas de permutação. Como o número de classes não orientadas também é quatro, nenhuma identificação adicional entre classes distintas foi produzida pela reversão. Portanto, neste conjunto finito, existem quatro ordens cíclicas de fronteira genuinamente distintas mesmo quando se ignora a orientação da sequência.

**Interpretação delimitada:** a planaridade, a conectividade, os rótulos de strand e a existência de uma face comum aos seis portos, conforme implementados em `_inspect`, não determinam uma ordem única de fronteira para esta fixture. O resultado mostra dependência da escolha de anexação porto–dardo terminal.

**Limitações importantes:** (i) o universo examinado contém somente as oito permutações internas de portos por strand; (ii) `direction_by_port` foi mantido fixo, mas o verificador atual não certifica uma compatibilidade geométrica adicional entre essa orientação declarada e a anexação terminal; (iii) não se provou equivalência ou não equivalência por isotopia relativa à fronteira; (iv) nada disso demonstra que alguma configuração alternativa corresponda à figura de Carmi–Cohen ou valida G2. Trata-se de resultado combinatório sobre a fixture e o validador implementado.

Commits de classificação: `d6a8a43a238909481594605d9e847880bec0ac56`; asserts de regressão `174c544c7bffdd0bad64f1c933a1948eb6208823`. CI aprovada: execução `50203483834`, compilação concluída e 34 testes aprovados.


## 18. AH.7.648 — compatibilidade de orientação das strands na enumeração

A enumeração AH.7.647 foi ampliada para as configurações `before` e `after`. Para cada uma das oito escolhas de troca interna dos portos por strand, o teste reconstrói as anexações relativamente à configuração de base e conserva `direction_by_port`.

Em cada estado, o teste exige:
- aceitação integral por `_inspect`;
- existência de uma única face de fronteira contendo os seis portos;
- existência de exatamente dois darts de avanço por strand, obtidos por `_forward_dart_at_crossings`, que parte do porto de direção +1;
- inversão da ordem dos dois crossings ao percorrer cada strand entre `before` e `after`.

Resultado: as oito escolhas passam nos dois estados. Portanto, a condição de orientação operacional atualmente implementada — percurso iniciado no porto +1, terminado no outro porto e com os dois crossings visitados — não reduz as oito anexações. A propriedade de reversão da ordem dos crossings também persiste nas oito escolhas pareadas.

**Interpretação:** a multiplicidade das quatro classes de fronteira observada na etapa anterior não desaparece quando acrescentamos essa compatibilidade de orientação dos caminhos na fixture. A orientação local é efetivamente usada para determinar os darts de avanço, e não apenas armazenada como metadado.

**Limite:** o teste certifica orientação combinatória dos caminhos, não coordenadas tangentes geométricas, compatibilidade de isotopia relativa à fronteira, nem correspondência com a figura publicada. A escolha pareada da mesma permutação relativa à base em `before` e `after` é uma convenção explícita do experimento, não uma classificação universal de todas as possíveis correspondências entre estados.

CI aprovada: execução `50203699611`, compilação e testes concluídos com sucesso.


## 19. AH.7.649 — compatibilidade dos sinais orientados de crossing

A enumeração AH.7.648 foi estendida para comparar, em cada uma das oito anexações pareadas, os sinais orientados calculados por `_oriented_crossing_sign` nos estados `before` e `after`, usando os caminhos orientados e a strand declarada como over em cada crossing.

Resultado:
- nas 8/8 anexações, o vetor de sinais calculado em `before` coincide com o vetor calculado em `after`; portanto, a preservação dos sinais entre os dois estados, isoladamente, não reduz o conjunto;
- a fixture original declara o vetor `(+1,+1,+1)`; somente as escolhas `(0,0,0)` e `(1,1,1)` reproduzem esse vetor nos três crossings;
- para essas duas escolhas, `validate_planar_r3` retorna lista vazia: ambas satisfazem o certificado completo implementado, inclusive a ordem de fronteira comum before/after;
- as duas escolhas produzem a mesma classe de fronteira (de fato, a mesma sequência da fixture até rotação). Assim, sob a exigência adicional do vetor declarado `(+,+,+)`, restam duas escolhas de anexação, mas apenas uma classe de ordem de fronteira.

As outras seis escolhas preservam os sinais entre `before` e `after`, mas alteram o vetor de sinais em crossings individuais e são rejeitadas quando comparadas com o vetor declarado pela fixture. Não se deve confundir preservação entre estados com compatibilidade com os sinais absolutos declarados.

**Conclusão delimitada:** na enumeração de oito anexações pareadas, exigir simultaneamente os sinais orientados declarados reduz oito configurações a duas, que pertencem à mesma classe de fronteira. Isso não prova unicidade fora dessa família finita, nem valida a transcrição da figura publicada.

CI aprovada: execução `50203912613`, compilação e 36 testes concluídos com sucesso.


## 20. AH.7.650 — classificação dos vetores de sinais realizáveis

A enumeração foi generalizada: em cada uma das oito escolhas de anexação, calculou-se o vetor de sinais orientados `(vAB,vAC,vBC)), atribuiu-se esse vetor ao certificado e executou-se `validate_planar_r3`.

Resultado exato na família finita testada:

| Vetor `(AB, AC, BC)` | Anexações | Certificados válidos | Ordem de fronteira |
|---|---:|---:|---|
| `(+,+,+)` | 2 | 2 | `A0,B0,C0,A1,B1,C1` |
| `(+,-,-)` | 2 | 2 | `A0,B0,C1,A1,B1,C0` |
| `(-,+,-)` | 2 | 2 | `A0,B1,C0,A1,B0,C1` |
| `(-,-,+)` | 2 | 2 | `A0,B1,C1,A1,B0,C0` |

As sequências estão escritas até rotação cíclica. Os oito candidatos passaram pelo certificado completo quando cada candidato recebeu seu próprio vetor calculado; em cada linha, as duas escolhas de anexação têm a mesma ordem de fronteira.

**Restrição de paridade observada e explicada nesta família:** somente vetores com produto dos três sinais igual a (+1) aparecem:
[
arepsilon_{AB}arepsilon_{AC}arepsilon_{BC}=+1.
]
A partir da configuração-base ((+,+,+)), inverter a anexação de uma strand troca os sinais exatamente nos dois crossings incidentes a ela. Cada inversão, portanto, preserva o produto dos três sinais. As três escolhas binárias geram precisamente os quatro vetores da tabela, cada um duas vezes. Esta é uma derivação para a fixture e para a regra de reanexação implementada, não um teorema sobre quaisquer diagramas de Reidemeister III.

A classificação associa, nesta enumeração, cada um dos quatro vetores realizáveis a uma única classe de fronteira orientada (e também não orientada). Assim, sinais e fronteira não são parâmetros independentes nesta família.

Limites: enumeração das oito reanexações pareadas, rotação local e dados de altura fixos. Não cobre outras rotações, ordens de altura, topologias de disco ou transcrições possíveis da figura de G2. Não demonstra isotopia relativa à fronteira nem a validade geométrica da figura original.

CI aprovada: execução `50204093045`, compilação e 37 testes concluídos com sucesso.


## 21. AH.7.651 — dependência dos sinais em relação à ordem de altura

Foram examinadas as seis permutações de altura das strands (A,B,C). Para cada ordem, o over-strand de cada crossing foi recalculado como a strand mais alta entre as duas incidentes; em seguida, foram testadas as oito reanexações pareadas before/after. Cada candidato recebeu seu vetor de sinais calculado, e o certificado completo foi validado.

A enumeração encontrou, para cada uma das seis ordens:
- oito candidatos válidos;
- quatro vetores de sinais, cada um realizado por duas anexações;
- preservação do vetor de sinais entre before e after;
- os dois candidatos que compartilham o vetor também compartilham a ordem cíclica de fronteira.

A relação do produto dos sinais depende da paridade da permutação de altura. Para a ordem-base (A>B>C), o produto é (+1). Para uma permutação ímpar da ordem-base, é (-1); para uma permutação par, é (+1). Em notação:
[
arepsilon_{AB}arepsilon_{AC}arepsilon_{BC}
=operatorname{sgn}(pi),
]
onde (pi) é a permutação que leva a ordem-base (A,B,C) à ordem de altura considerada, segundo a convenção de sinal usada no verificador.

A primeira execução do teste falhou porque a asserção exigia produto (+1) para todas as ordens, extrapolando indevidamente o caso-base. A saída da enumeração mostrou a dependência pela paridade; a asserção foi corrigida para comparar com o sinal da permutação. A execução corrigida foi homologada na CI `50204546581` (job `verify-r3`), com compilação e 39 testes aprovados.

**Limite:** resultado restrito à fixture, às seis ordens totais de altura e às oito reanexações definidas no teste. Não é uma classificação de todos os diagramas R3, nem estabelece correspondência com a figura de G2.
