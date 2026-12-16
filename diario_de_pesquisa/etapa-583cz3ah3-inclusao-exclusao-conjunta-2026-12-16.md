# Etapa 583-CZ.3-AH.3 — inclusão-exclusão conjunta de pares de caminhos

**Data:** 16/12/2026  
**Estado:** núcleo genérico e oráculo direto implementados; CI em validação. Ainda não integrado ao enumerador de produção da AG; nenhum censo conjunto global homologado.

## 1. Diagnóstico da implementação AG

A leitura do enumerador `borromean_stage583cz3ag_c8_provenance_words.cpp` mostrou que os registros compactados preservam assinatura e padrão no mesmo inteiro. Entretanto, as rotinas que corrigem os caminhos e os pares de caminhos calculam separadamente histogramas de assinatura e de padrão. Essa separação não preserva a dependência entre as duas coordenadas e, por isso, não pode produzir uma tabela conjunta palavra–holonomia válida.

## 2. Núcleo AH.3

Criado `scripts/borromean_stage583cz3ah3_pair_census.hpp`. A unidade elementar é o estado de caminho
\[
(s,p)\in\mathbb F_5^*\times\{0,\ldots,7\},
\]
codificado em 32 estados. Para dois conjuntos de caminhos, o núcleo:
1. remove registros que contêm os extremos proibidos;
2. forma o produto dos histogramas conjuntos;
3. subtrai os pares que compartilham a linha interna;
4. subtrai os pares que compartilham a coluna interna;
5. adiciona de volta os pares que compartilham simultaneamente o mesmo par linha–coluna;
6. classifica cada célula de estado conjunto em palavra D8 × classe quadrática de holonomia.

A implementação verifica overflow e underflow em cada célula. Também inclui um oráculo direto que enumera os pares admissíveis sem usar a convolução nem a inclusão-exclusão.

## 3. Testes sintéticos

Criado `scripts/test_stage583cz3ah3_pair_census.cpp`, comparando a tabela agregada com o oráculo direto em cenários:
- sem interseções;
- linha compartilhada;
- coluna compartilhada;
- mesmo par linha–coluna;
- sobreposição mista e extremos proibidos;
- estados com proveniências iguais e assinaturas distintas.

Workflow: `.github/workflows/verify-stage583cz3ah3.yml`, compilação C++17 com avisos estritos.

## 4. Limites e próximo passo

Este núcleo implementa a álgebra exata genérica, mas ainda não foi conectado às estruturas compactadas por componente da AG. A integração requer construir listas de registros `(linha interna, coluna interna, assinatura, padrão)` para cada par de extremos e substituir as correções marginais por chamadas conjuntas. O custo de memória/tempo deve ser medido antes de executar os 35.294 componentes.

A homologação global continua bloqueada até:
- CI aprovada;
- oráculo independente comparado em pelo menos 1.000 joins reais;
- tabela 30×2 produzida com divisibilidade por quatro em cada célula;
- soma bruta 629.743.355.272 e normalizada 157.435.838.818;
- marginais de palavra e holonomia reconciliadas célula a célula com AG;
- artefato completo e hash auditados.

Nenhuma associação palavra–holonomia, correlação, independência ou causalidade é afirmada nesta etapa.


## 5. Auditoria da primeira CI e correção

A primeira execução `49781289304` compilou, mas falhou durante os testes por underflow na rotina de inclusão-exclusão. O problema não era um dado inválido: a implementação subtraía primeiro a sobreposição por linha e depois a sobreposição por coluna, antes de adicionar a interseção. Esse caminho pode criar um intermediário negativo mesmo quando a exclusão da união é válida.

A rotina foi reescrita para acumular separadamente, em cada célula dos 32×32 estados:
- pares que compartilham linha;
- pares que compartilham coluna;
- pares que compartilham simultaneamente linha e coluna.

Em seguida calcula a cardinalidade da união \(R+C-I\) em aritmética de 128 bits e só então a subtrai do total. O código também verifica que a interseção não excede nenhuma das duas marginais e que a união não excede o total. Commit da correção: `eeb19d3f6f7f65b3a495585a76bcefba78f8f16c`.

A CI da versão corrigida foi disparada como execução `49781390203`; aguarda-se a conclusão. A execução anterior permanece registrada como falha e não é apresentada como validação.


## 6. CI da correção aprovada

A execução `49781390203`, no commit `eeb19d3f6f7f65b3a495585a76bcefba78f8f16c`, terminou com **success**. O job compilou com `-Wall -Wextra -Wconversion -Werror` e passou os testes contra o oráculo direto nos seis cenários sintéticos, incluindo a interseção simultânea por linha e coluna.

Link: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49781390203

A aprovação valida o núcleo genérico e os casos sintéticos. Não valida ainda a integração sobre os 35.294 componentes nem o censo conjunto real. A etapa AH.3 permanece parcialmente concluída, com o próximo trabalho concentrado na adaptação do enumerador AG e na auditoria de custo computacional.


## 7. Reforço da auditoria do núcleo de referência

Após a primeira aprovação sintética, acrescentei:
- multiplicação protegida por aritmética de 128 bits, com erro explícito se o produto exceder `uint64_t`;
- oito varreduras determinísticas sobre grades de coordenadas 3×3, cobrindo os 32 estados \((s,p)\);
- registros repetidos na mesma coordenada/estado para verificar multiplicidades;
- comparação célula a célula da tabela palavra D8 × classe de holonomia com o oráculo direto.

A execução `49781625204`, no commit `cc437f8704b03d2c32bbd7b23c3073a4606dfa72`, terminou com **success**. Compilação com avisos estritos e testes do oráculo concluídos.

Link: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49781625204

**Limite preservado:** essa CI aumenta a confiança no núcleo matemático de referência, mas ainda não é uma execução do censo global. O arquivo AG continua a usar marginais separadas para assinatura e proveniência; a substituição por uma acumulação conjunta no laço de produção permanece a tarefa central seguinte.


## 8. Ponte de compatibilidade com o formato compactado AG

A inspeção do laço AG permitiu confirmar a correspondência das convenções usadas na AH.3:
- registro compacto: `(row << 26) | (col << 6) | (signature << 3) | pattern`;
- assinatura de caminho: `a * z * inverse(b) mod 5`;
- holonomia do ciclo: `s1 * s2 * inverse(edge12 * edge21) mod 5`;
- palavra de oito bits: `p1 | (edge12_bit << 3) | (p2 << 4) | (edge21_bit << 7)`.

Foi adicionada ao cabeçalho AH.3 a conversão bidirecional `from_ag_packed` / `to_ag_packed`, com validação dos campos e das larguras do formato. Os testes agora percorrem valores de fronteira para linha, coluna, as quatro assinaturas não nulas e os oito padrões, verificando o round-trip exato.

A alteração do decodificador está no commit `76f84a5c3bb299e8134e20e7658b0e8fb71e87c5`; o teste de round-trip está no commit `8eefb4d610caf91a4446ce9fc2e627c67cc01612`.

A execução CI `49781817813` foi disparada para o commit de teste. A execução `49781817813`, no commit `8eefb4d610caf91a4446ce9fc2e627c67cc01612`, terminou com **success**. A compilação estrita e o conjunto completo de testes, incluindo o round-trip AG, foram aprovados. Link: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49781817813

**Limite:** a correspondência de representação e fórmulas foi auditada no código-fonte, mas o laço AG ainda não foi substituído por acumulação conjunta. A ponte não equivale ao censo global.


## 9. Adaptador de fatias compactadas AG e teste de integração local

Foi acrescentada uma primeira ponte executável entre as fatias `packed` produzidas pela AG e o estado conjunto AH.3:
- `packed_joint_histogram` lê uma fatia `[begin,end)`, decodifica cada registro no formato AG e acumula diretamente os 32 estados \((s,p)\), removendo os dois extremos internos proibidos;
- `packed_pair_state_census` recebe duas fatias e os extremos proibidos de cada lado, converte os registros e executa a inclusão-exclusão conjunta 32×32;
- o teste cria duas fatias no formato binário real AG, confere os histogramas conjuntos e compara a tabela final 30×2 com o oráculo direto.

A execução `49782076698`, no commit `ca613f9069a3e694abae19a772aa6dba5cd9e9dc`, terminou com **success**: compilação estrita e comparação com o oráculo aprovadas. Link: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49782076698

A tentativa intermediária `49782040130` falhou na compilação porque o adaptador foi inicialmente inserido antes da declaração da rotina que invocava. A ordem foi corrigida no commit `3743608578ed140ee68ca92bf30a94bf2529ceed`; a execução posterior do teste de integração aprovou o código corrigido. A falha anterior permanece documentada, não é tratada como validação.

**Limite de desempenho e escopo:** este adaptador ainda materializa vetores `PathRecord` e usa mapas para os agrupamentos. É apropriado como referência de integração e teste, mas não está autorizado a ser chamado para cada um dos aproximadamente 747 milhões de joins candidatos sem uma etapa de otimização. A AG de produção permanece intacta. Nenhum censo global conjunto foi executado; não há ainda tabela empírica palavra–holonomia.


## 10. Núcleo AH.4 sem mapas para fatias ordenadas — CI aprovada

Foi implementada uma segunda via de cálculo, voltada à futura integração de produção: `packed_pair_state_census_sorted`.

### Contrato de entrada

Recebe duas representações compactadas de cada conjunto de caminhos:
- uma ordenada por `(row,col)`;
- outra ordenada por `(col,row)`.

Esse é o arranjo já mantido pelo enumerador AG em cada componente. A função trabalha diretamente sobre intervalos das fatias, decodifica os campos compactados e não cria vetores de `PathRecord`, mapas associativos ou contêineres dinâmicos por chamada.

### Cálculo

A rotina constrói o produto dos histogramas conjuntos de 32 estados e calcula separadamente:
- sobreposição por linha interna;
- sobreposição por coluna interna;
- interseção exata do mesmo par linha–coluna.

A união das exclusões é aplicada célula a célula como (R+C-I), com aritmética de 128 bits para a verificação, antes da subtração. A tabela resultante mantém os 32×32 estados; a classificação posterior continua sendo feita pela rotina AH.2/AH.3.

### Testes e correções registradas

O teste compara o novo núcleo, célula a célula, com:
1. o núcleo genérico de referência baseado em mapas;
2. o oráculo direto por enumeração de pares.

Foram incluídos dados com coordenadas repetidas, extremos proibidos e oito varreduras determinísticas cobrindo os 32 estados.

As primeiras execuções da nova rotina falharam na compilação. Os logs identificaram, respectivamente, assinatura incompleta do agrupador, blocos com indentação ambígua sob `-Werror` e ausência do cabeçalho `<algorithm>` no teste. Esses erros foram corrigidos; nenhuma dessas tentativas é contabilizada como validação.

A execução final **49782405549**, no commit `867c04c5bd208120bb8cc589101e3f0fc9aa1968`, terminou com **success**: compilação estrita e comparação com os dois métodos de referência aprovadas. Link: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49782405549

### Limite atual

A aprovação demonstra equivalência exata em casos sintéticos controlados, não desempenho medido em escala global. Ainda não há benchmark representativo dos 35.294 componentes nem execução de 747.421.394 joins candidatos com a rotina otimizada. O próximo passo é instrumentar um benchmark por componente e integrar primeiro um lote determinístico de joins reais, comparando cada resultado com o método AG e com o oráculo independente. A homologação global continua bloqueada.
