# Caderno narrativo de investigação — Teoria dos Nós
## Reconstrução independente de G1/G2 e construção de verificadores topológicos

**Data de registro:** 17/12/2026  
**Projeto:** Teoria dos Nós — estudo matemático e reconstrução independente  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Natureza deste documento:** crônica científica de pesquisa, memória metodológica e base para futura obra de divulgação técnico-científica.

---

## 1. Por que registrar também a busca, e não apenas os resultados

Uma pesquisa matemática não é feita somente de teoremas prontos. Ela também é feita de perguntas que resistem, definições que precisam ser refinadas, tentativas que revelam limites, verificadores que encontram erros e distinções que impedem uma conclusão prematura.

Este caderno registra esse percurso. Seu propósito é preservar a lógica da investigação de modo que outra pessoa possa acompanhar não apenas o que foi obtido, mas por que cada etapa foi necessária, o que ela realmente demonstra e o que permanece em aberto. O texto poderá servir futuramente como matéria-prima de um livro sobre a busca matemática, em diálogo com os artigos técnicos e com a documentação do projeto.

A narrativa não substitui as demonstrações, os códigos, os certificados nem os artigos originais. Sempre que houver diferença entre uma síntese narrativa e o registro técnico, prevalecem a fonte primária, a derivação formal e os testes reproduzíveis.

## 2. O problema que orienta esta frente

A investigação acompanha argumentos de teoria dos nós e tangles em que movimentos locais de Reidemeister e comparações relativas à fronteira desempenham papel central. O desafio não é apenas reconhecer visualmente que um diagrama parece transformar-se em outro. É construir uma descrição suficientemente precisa para que a transformação possa ser examinada de maneira independente.

Uma figura pode sugerir a presença de movimentos R1, R2 ou R3. Porém, uma verificação mecânica exige mais informação: identificação dos crossings, semiarcos, incidências, ordem cíclica em cada vértice, orientação dos fios, relações over/under e regiões/discos que suportam os movimentos. Sem esses dados, a figura continua sendo evidência visual relevante, mas não se converte automaticamente em certificado combinatório ou geométrico.

A pergunta metodológica que atravessa o trabalho é: **como passar de uma leitura visual plausível para uma reconstrução independente, explícita e auditável, sem inventar dados que a fonte não fornece?**

## 3. A estratégia: separar camadas de evidência

O trabalho passou a distinguir cuidadosamente camadas que poderiam ser confundidas:

1. **Leitura da fonte:** o que está efetivamente desenhado ou afirmado no texto original.
2. **Reconstrução combinatória:** quais estados, sinais, portos, crossings e relações podem ser formalizados a partir dessa leitura.
3. **Validação estrutural:** se os dados fornecidos são completos, tipados, consistentes e internamente coerentes.
4. **Verificação geométrica/topológica:** se os movimentos locais e a equivalência relativa à fronteira estão realmente certificados.
5. **Conclusão matemática:** o que decorre das hipóteses e dos certificados, sem extrapolar o alcance deles.

Essa separação tornou-se uma regra de pesquisa. Um teste aprovado pode validar o código ou a consistência de uma estrutura sintética; não prova, por si só, que a transcrição de uma figura publicada está correta nem que dois diagramas são isotópicos.

## 4. G1: transformar uma classificação de estados em um contrato verificável

Na reconstrução de G1, a investigação explicitou uma família de 16 estados de sinais, organizados segundo a ordem dos dados de fronteira. A análise combinatória separou 12 estados controlados em três classes e quatro estados bloqueados. Essa partição foi codificada e submetida a testes.

O avanço é conceitual e metodológico: o conjunto de possibilidades deixa de ser uma descrição informal e passa a ter uma enumeração que pode ser revisada, reproduzida e confrontada com as hipóteses do argumento.

Mas a partição é combinatória. Ela não certifica automaticamente os movimentos RII/R1, nem a isotopia. A máquina de redução e os limites de crossings precisam continuar ligados às condições geométricas efetivamente sustentadas pela fonte. Por isso, o projeto manteve explícita a distinção entre a classificação dos estados e a realização planar de cada redução.

A inspeção das figuras G1 e a leitura do texto oficial ajudaram a identificar padrões de redução e limites distintos para as famílias. Ainda assim, os esquemas não fornecem todos os dados necessários para uma transcrição planar completa: IDs de crossings, rotações cíclicas completas, semiarcos e filmes intermediários não podem ser preenchidos por conjectura.

## 5. G2, caso L=3: o cuidado de não confundir plausibilidade com certificação

A reconstrução de G2 tornou-se um estudo de caso sobre disciplina epistemológica. A fonte visual sustenta uma sequência descrita como duas aplicações de R3, duas de R1 e uma de R2, com mudanças na contagem de crossings e na palavra residual. A leitura direta é importante, mas não resolve todos os detalhes de uma transcrição independente.

O repositório passou a registrar exatamente o que a figura permite afirmar e o que ainda não permite codificar. O molde de transcrição permanece incompleto enquanto faltarem os dados geométricos essenciais. A ausência desses dados não refuta G2; apenas impede declarar a reconstrução homologada.

Também foram construídos exemplos sintéticos de bigons e verificadores auxiliares para estudar ordem cíclica, strands, sinais e identificação do fio superior. Esses exemplos servem para testar o comportamento do verificador, inclusive diante de entradas adversariais. Eles não devem ser apresentados como se fossem a transcrição da figura G2.

## 6. Um avanço recente: conectividade orientada dos portos

A etapa AH.7.451 acrescentou uma assinatura de conectividade porto→porto, separada da simples orientação dos portos. Essa distinção é essencial: dois tangles podem ter os mesmos sentidos de orientação na fronteira e, ainda assim, conectar os portos de maneiras diferentes.

Os testes discriminantes foram construídos para mostrar precisamente essa diferença e para acompanhar o percurso através de crossings. A etapa foi registrada como homologada em verificações automatizadas sobre tangles sintéticos. Seu alcance é o verificador e os dados de teste, não a transcrição geométrica de G2 ou dos demais diagramas da fonte.

## 7. Outro avanço: componentes fechadas que a fronteira não enxerga

A etapa AH.7.452 identificou uma limitação adicional da assinatura porto→porto. Uma componente fechada situada inteiramente no interior do disco não encontra a fronteira e, portanto, não aparece no pareamento dos portos.

Foi implementada uma rotina para contar ciclos fechados formados por arcos que atravessam crossings. Um teste discriminante compara tangles sintéticos com a mesma assinatura de fronteira, mas com números diferentes de componentes fechadas. A CI registrada para a etapa executou 16 testes com sucesso.

Esse avanço acrescenta uma condição necessária à comparação relativa à fronteira: além da conectividade dos portos, deve-se comparar a quantidade de componentes fechadas representadas no modelo.

O próprio registro delimita o resultado:
- círculos fechados sem crossings ainda não são representáveis no esquema atual;
- contar componentes não classifica o tipo de nó ou enlace de cada componente;
- igualdade da conectividade e da contagem não prova isotopia;
- a etapa não transcreve os crossings da figura G2 nem certifica os movimentos R3, R1 e R2.

A conclusão adequada é, portanto, precisa e modesta: o verificador agora detecta uma diferença que antes poderia passar despercebida, mas ainda não é um classificador completo de tangles.

## 8. O que os testes estão ensinando sobre a própria matemática

Os testes adversariais têm uma função que vai além de encontrar bugs. Eles obrigam a explicitar quais informações são invariantes, quais são convenções de representação e quais são condições necessárias para uma equivalência.

A correção da ordem cíclica de um bigon, por exemplo, mostra que a mesma lista de elementos não basta se a rotação local estiver errada. A separação entre orientação e conectividade mostra que sentidos locais não determinam o pareamento global. A contagem de componentes fechadas mostra que a fronteira não descreve tudo o que existe no interior.

Esses resultados metodológicos ajudam a evitar uma falha recorrente em reconstruções matemáticas: tratar uma representação parcial como se ela contivesse toda a informação topológica.

## 9. Estado científico ao fim deste registro

**Resultados demonstrados ou verificados no escopo declarado**
- Partição combinatória dos 16 estados de G1, conforme as definições implementadas.
- Verificações estruturais e adversariais de dados de tangles sintéticos.
- Assinatura de conectividade orientada porto→porto.
- Detecção de diferenças na contagem de componentes fechadas que contenham crossings.
- Suítes de testes e execuções de CI indicadas nos registros de cada etapa.

**Resultados ainda não estabelecidos**
- Transcrição planar independente e completa de G2, caso L=3.
- Certificação geométrica de todos os movimentos locais apresentados na fonte.
- Representação explícita de círculos fechados sem crossings.
- Classificação topológica das componentes fechadas.
- Prova de isotopia relativa à fronteira a partir das assinaturas atualmente implementadas.

G2 permanece plausível no quadro estudado, mas não homologado geometricamente. A investigação não deve converter ausência de certificado em refutação, nem testes estruturais em prova topológica.

## 10. Próximas perguntas de pesquisa

1. Como estender o modelo de dados para representar componentes fechadas sem crossings?
2. Como enriquecer a assinatura de componentes para distinguir tipos de nós e enlaces, e não apenas sua quantidade?
3. Como obter uma transcrição independente, completa e verificável dos diagramas G2?
4. Como certificar os discos de suporte e a sequência de movimentos Reidemeister em cada transição?
5. Quais invariantes adicionais são necessários para tornar as comparações mais fortes, sem confundir condições necessárias com suficientes?

## 11. Como esta investigação poderá se tornar um livro

Uma futura obra pode contar essa história em camadas: primeiro, apresentar nós, tangles e movimentos de Reidemeister; depois, mostrar como se lê uma figura matemática; em seguida, narrar a transformação de observações em dados combinatórios; por fim, acompanhar os testes, os contraexemplos, os limites e as perguntas ainda abertas.

O leitor deve encontrar não uma história artificial de sucesso linear, mas uma investigação real: hipóteses que precisam ser delimitadas, resultados que ganham força quando são reproduzíveis e obstáculos que se tornam mais claros quando são formalizados. O rigor está justamente em contar também o que ainda não sabemos.

## 12. Registros técnicos relacionados

- Etapa AH.7.451 — conectividade orientada na fronteira de tangles: [registro no repositório](../diario_de_pesquisa/etapa-583cz3ah7-451-conectividade-orientada-fronteira-tangles-2026-12-17.md).
- Etapa AH.7.452 — componentes fechadas em tangles orientados: [registro no repositório](../diario_de_pesquisa/etapa-583cz3ah7-452-componentes-fechadas-tangles-orientados-2026-12-17.md).
- Reconstrução visual e limites de G2: [documento de leitura direta](leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md).
- Índice mestre: [indice-mestre.md](../indice-mestre.md).

**Nota editorial:** este caderno é uma síntese narrativa baseada nos registros técnicos existentes em 17/12/2026. Atualizações futuras devem acrescentar novos capítulos ou revisões datadas, preservando o histórico e distinguindo sempre resultado demonstrado, verificação computacional, conjectura e questão em aberto.


## 12. A passagem ao caso composto C15: da colagem ao módulo de fronteira (31/12/2026)

A linha de investigação dos espaços lens levou o estudo além dos exemplos de ordem prima. Em C15, a decomposição racional do anel de grupo não bastava: os fatores ciclotômicos continuam ligados por congruências integrais. A reconstrução dos quadrados de Milnor tornou visível que a informação dos blocos precisa ser compatibilizada nos corpos finitos de resíduo.

O trabalho AH.7.405–428 acompanhou mapas celulares candidatos, unidades residuais e suas reduções. Uma etapa decisiva foi distinguir o cálculo de normas da determinação de uma classe de Whitehead: norma igual a 1 não decide trivialidade. Outra foi impor as condições de colagem antes de usar unidades circulares como geradores de imagens residuais. A conclusão registrada para a colagem externa é que a imagem de Δ tem índice 2 em K₁(C₀), deixando uma fronteira de ordem 2.

Na etapa AH.7.429, essa fronteira deixou de ser apenas uma ordem abstrata. O coset não trivial foi representado por u=(1,1−x), e a construção de Milnor forneceu o módulo Pᵤ. A diferença [Pᵤ]−[R] é o elemento não nulo do núcleo da aplicação para os dois blocos, com ordem 2.

Este é um marco parcial, não o encerramento do cálculo. O módulo de fronteira pertence a K₀(R); ele não é a torção residual F₃^(4) em Wh(C₁₅). As colagens internas e o acompanhamento da unidade residual continuam pendentes. A narrativa preserva essa diferença para que a futura exposição não transforme uma obstrução identificada em uma conclusão que ainda não foi provada.

**Fontes de controle:** diários técnicos AH.7.405–429, sequência de Mayer–Vietoris para quadrados de Milnor, teorema de índice de Sinnott e referências bibliográficas associadas. Os documentos técnicos, e não esta narrativa, contêm as hipóteses e os detalhes algébricos completos.


## 13. A contribuição das raízes da unidade na colagem C15 (31/12/2026)

A sequência AH.7.430–431 tornou explícita uma distinção que importa para a leitura do caso composto. As unidades circulares reais compatíveis, consideradas sozinhas, fornecem uma imagem de ordem 16. Isso não é ainda a imagem de todas as unidades do bloco: o fator de raízes da unidade μ₃₀ também precisa ser pareado com μ₆ na colagem interna.

A etapa AH.7.431 mostra que o pareamento é direto: a raiz ζ₁₅ reduz a s em F₂₅ e a x=y³² em F₈₁, podendo ser acompanhada pela raiz s da componente μ₆. Combinada com as unidades reais, essa contribuição gera a imagem F₃××⟨y⟩, de ordem 80, já identificada na AH.7.428. O passo não muda a conclusão da fronteira externa; esclarece como a parte de raízes se encaixa no grupo de geradores.

A investigação ainda não chegou à classe de Whitehead da unidade residual F₃^(4). O elemento de ordem 2 identificado na fronteira é uma classe em K₀(R), representada por um módulo de colagem; não se deve confundi-lo com a torção procurada em Wh(C₁₅). A continuação precisa acompanhar a unidade residual pelas colagens internas e só então passar ao quociente por unidades triviais.


## 14. A torção residual deixa de ser uma possibilidade de trivialidade (31/12/2026)

A etapa AH.7.432 trouxe uma mudança de estatuto para o caso C15. Até aqui, a unidade residual F₃^(4) tinha sido construída e reconhecida como unidade integral, mas sua classe em Wh(C₁₅) ainda não tinha sido decidida. A observação decisiva foi que o anel Z[C₁₅] é comutativo: o determinante em K₁ detecta a própria unidade representada por uma matriz 1×1.

A expressão de F₃^(4) tem vários coeficientes não nulos, logo não é uma unidade trivial ±tʲ. Se sua classe no grupo de Whitehead tivesse ordem finita, alguma potência seria uma unidade trivial; o determinante transformaria isso numa potência de F₃^(4) igual a ±tʲ, tornando F₃^(4) uma unidade de ordem finita. O teorema clássico de Higman exclui essa possibilidade para unidades de ordem finita em anéis de grupo integrais de grupos abelianos finitos, salvo as unidades triviais.

Concluímos, portanto, que a classe residual e sua inversa têm ordem infinita em Wh(C₁₅). É um avanço substantivo, mas não é ainda uma coordenatização: não conhecemos nesta etapa o vetor da torção numa base integral explícita. A diferença entre provar infinitude e calcular coordenadas deve permanecer clara na futura exposição.


## 15. O posto global e o componente que carrega a torção (31/12/2026)

Depois da prova de infinitude da AH.7.432, a etapa AH.7.433 forneceu o mapa estrutural que faltava para organizar a busca de coordenadas. O grupo de Whitehead de C15 tem posto quatro. As avaliações da unidade residual nas componentes de ordens 3 e 5 são, respectivamente, 1 e uma raiz da unidade; portanto, depois de eliminar as unidades triviais, a classe não recebe contribuição dessas duas componentes.

A contribuição está concentrada no componente de condutor 15. O vetor logarítmico nas quatro embeddings conjugadas foi calculado numericamente e é não nulo, com soma zero, como esperado para a norma absoluta de uma unidade. A leitura editorial deve separar esse vetor real de coordenadas inteiras: ele localiza a direção aritmética, mas não determina a posição da unidade no reticulado integral.

A etapa seguinte pode, assim, concentrar a construção de uma base integral nas unidades do campo real de condutor 15, mantendo a direção do condutor 5 explicitamente nula para a torção considerada. O objetivo não é apenas obter um conjunto de unidades independentes, mas certificar índice 1 para que se possa falar em base integral.


## 16. A redução dos geradores circulares em condutor 15 (31/12/2026)

A etapa AH.7.434 encontrou uma relação multiplicativa exata entre os quatro geradores circulares usados na descrição do campo real de condutor 15. Ao escrever tudo no gerador θ=ζ₁₅+ζ₁₅⁻¹, a unidade η₂ torna-se θ+2, η₄ torna-se θ³+2θ², η₇ torna-se 6θ³+5θ²−15θ−3, e a unidade de condutor 5 torna-se θ³−3θ+1. A identidade η₄u₅⁴=η₂η₇ elimina a redundância e deixa três geradores candidatos.

A matriz de logaritmos absolutos das três unidades tem determinante numericamente não nulo, aproximadamente −4,6618207773. Isso aponta para independência, mas ainda não é certificado por aritmética intervalar. A futura exposição não deve chamar a família de base integral até que essa certificação e a identificação do grupo circular completo sejam concluídas. A relação algébrica, por outro lado, é exata.


## 17. Da evidência numérica à independência certificada (31/12/2026)

A etapa AH.7.435 fecha uma lacuna metodológica da etapa anterior. A família (η₂,η₄,u₅) não é apenas numericamente independente: os quatro embeddings reais foram isolados por intervalos racionais e o determinante da matriz logarítmica, avaliado com aritmética intervalar, ficou estritamente negativo. Isso demonstra independência multiplicativa e que o subgrupo gerado tem posto três.

O resultado ainda não autoriza chamar a família de base integral. Um subgrupo de posto completo pode ter índice finito maior que um no grupo de unidades. A etapa seguinte deve determinar esse índice, reconciliando a lista explícita de unidades com a definição exata do grupo circular usada na fórmula de Sinnott. A distinção entre independência, posto completo e geração integral permanece central para a confiabilidade das coordenadas futuras.


## 16. Auditoria de continuidade da colagem C15: corrigir é parte do método (31/12/2026)

A auditoria AH.7.431 mostrou por que uma cadeia de resultados não pode ser tratada como uma sequência de confirmações automáticas. A correção AH.7.428 havia substituído os valores das unidades reais ciclotômicas, mas a recomputação direta em F₈₁ mostrou que os valores originais da AH.7.427 estavam certos: η₂=η₇=y¹⁰ e η₄=1. A correção posterior estava errada. Esse erro propagou-se à imagem atribuída às unidades reais na AH.7.430 e à soma com μ₃₀ na AH.7.431.

O pareamento de μ₃₀ com μ₆ na colagem interna permanece correto. O que cai é a ordem atribuída ao subgrupo gerado pelas unidades reais compatíveis e pelas raízes: com os expoentes corretos, sua ordem é 40, não 80. A unidade 1+t, que pertence ao bloco B e é um gerador separado, ainda fornece junto com −1 uma inclusão inferior de ordem 80 para a imagem total Δ. Mas uma inclusão inferior não substitui a prova de que nenhuma outra unidade compatível amplia a imagem. A ordem da fronteira externa fica, por ora, entre 1 e 2.

A auditoria não altera a prova AH.7.432 de que a classe do representante F₃^(4) é não trivial e de ordem infinita: essa prova usa o determinante e o teorema de Higman, independentemente da fronteira externa. Também preserva o cálculo do posto 4 em AH.7.433, mas restringe sua linguagem: avaliações triviais em componentes racionais não autorizam atribuir coordenadas nulas numa base integral que ainda não foi construída.

O episódio foi registrado sem apagar os textos históricos. A narrativa editorial passa a apresentar a correção de erros como parte explícita do percurso matemático, mantendo separados o que foi demonstrado, o que foi recalculado e o que ainda depende de completar a classificação dos geradores de Sinnott.


## 18. A base integral do campo real de condutor 15 (31/12/2026)

A AH.7.436 fecha uma etapa que vinha desde a lista de unidades circulares. A definição de Sinnott inclui as contribuições de todos os divisores do condutor: o divisor 5 fornece u₅, o divisor 15 fornece η₂, η₄ e η₇, e o divisor 3 não acrescenta posto livre. A identidade η₄u₅⁴=η₂η₇ permite eliminar η₇ sem perder nenhum gerador.

Com o índice de Sinnott igual a 1, o grupo circular coincide com o grupo completo de unidades do campo real. A independência das três unidades restantes já tinha sido certificada por intervalos na AH.7.435. Assim, η₂, η₄ e u₅ formam uma base integral módulo as unidades de torção ±1.

Esse fechamento resolve a base de unidades do campo real, não a base integral do grupo de Whitehead do anel de grupo. A passagem entre essas estruturas ainda precisa respeitar as colagens integrais; por isso, as coordenadas da torção residual em Wh(C₁₅) permanecem abertas. A narrativa mantém essa distinção para não transformar uma base de unidades em uma afirmação mais ampla que ainda não foi demonstrada.


## 17. Da base candidata à base integral das unidades reais (31/12/2026)

A etapa AH.7.435 concluiu a certificação que faltava na etapa anterior. A relação algébrica AH.7.434 já permitia eliminar η₇; agora, a matriz de logaritmos das três unidades restantes foi avaliada com intervalos rigorosos, usando isoladores racionais das quatro raízes reais do polinômio mínimo. O determinante ficou inteiramente negativo, afastado de zero.

Com o índice de Sinnott igual a 1 e a lista completa de geradores circulares dos divisores 5 e 15, a independência e o posto de Dirichlet permitem afirmar que η₂, η₄ e u₅ formam uma base integral de E(K⁺)/{±1}. Isso fecha a base do grupo de unidades reais, mas não a base integral do grupo de Whitehead: as colagens dos componentes do anel de grupo continuam a impor congruências adicionais. A narrativa deve preservar essa diferença.


## 19. A unidade residual encontra a base real (31/12/2026)

Na AH.7.437, a unidade residual do multiplicador 4 foi avaliada diretamente na componente de condutor 15. A soma geométrica que define F₃^(4) é o quadrado de (1−ζ⁴)/(1−ζ), enquanto η₄ é o produto dessa expressão pela sua conjugada. A diferença entre as duas expressões é precisamente o fator ζ³: F₃^(4)(ζ₁₅)=ζ₁₅³η₄.

Isso conecta o cálculo celular à base integral das unidades reais homologada na AH.7.436. Depois de retirar a raiz da unidade, a parte real corresponde à segunda unidade da base, com coordenadas (0,1,0). As avaliações em condutores 3 e 5 são raízes da unidade e não introduzem outra direção livre.

A narrativa deve, contudo, manter a fronteira entre a componente ciclotômica e o anel de grupo inteiro. A coordenada (0,1,0) é uma coordenada local no grupo de unidades reais do componente de condutor 15, não uma coordenada já provada em Wh(C₁₅). A colagem integral entre componentes continua sendo a próxima barreira matemática.


## 18. A torção recebe um representante normalizado no próprio anel de grupo (31/12/2026)

A etapa AH.7.436 deu um passo concreto entre as unidades do campo real e o anel integral de grupo. A unidade circular η₄ pode ser escrita como produto de dois polinômios de Laurent, com augmentation 16. Subtraindo a norma de grupo N=1+t+⋯+t¹⁴, obtém-se U₄=η₄−N, de augmentation 1. A identidade F₃^(4)=t³U₄ vale em Z[C₁₅], não apenas nos componentes ciclotômicos. Como t³ é uma unidade trivial no grupo de Whitehead, a classe residual é [U₄] e a torção é [U₄]⁻¹.

Essa identificação é uma ponte integral exata, mas ainda não é uma coordenada numa base de Wh(C₁₅). As outras direções da base real precisam de levantamentos compatíveis e a colagem integral precisa ser analisada antes de anunciar uma base de Whitehead.


## 20. A colagem integral impede a separação pura das outras direções (31/12/2026)

A AH.7.438-C15 transforma a ressalva sobre a decomposição racional em um cálculo explícito. O mapa que leva um polinômio de grau menor que 15 aos seus restos nos fatores ciclotômicos tem determinante 3⁵·5³. Portanto, embora a decomposição em componentes seja um isomorfismo sobre os racionais, ela não preserva a rede integral de coeficientes como produto direto.

O teste de interpolação fornece uma diferença concreta entre as três direções da base real. A direção η₄ já tinha o levantamento unitário U₄=η₄−N no próprio anel de grupo. Para tentar isolar η₂ no fator de condutor 15, deixando os demais fatores em 1, o único polinômio racional tem denominador 3. Para isolar u₅ no fator de condutor 5, deixando os demais fatores em 1, o denominador necessário é 15. Logo esses dois alvos puros não vêm de elementos integrais de Z[C₁₅].

A conclusão é deliberadamente limitada: os levantamentos puros não existem com aqueles valores exatos, mas ainda podem existir após ajustes por raízes da unidade compatíveis. O próximo trabalho é enumerar esses ajustes e determinar a rede integral efetivamente permitida pela colagem. Não se conclui que η₂ ou u₅ estejam ausentes do grupo de Whitehead, nem que a base integral completa de Wh(C₁₅) esteja determinada.


## 21. As raízes da unidade não removem a obstrução (31/12/2026)

A AH.7.439-C15 respondeu à pergunta deixada pela etapa anterior: talvez a falha dos levantamentos puros de η₂ e u₅ viesse apenas de uma escolha particular de sinais ou de raízes da unidade nos outros componentes. O teste percorreu todas as possibilidades. Nos fatores de condutores 1, 3, 5 e 15, os grupos de raízes da unidade têm ordens 2, 6, 10 e 30; são, portanto, 3600 tuplas independentes.

Para cada tupla, o mapa de avaliação racional fornece um único polinômio de grau menor que 15. A matriz desse mapa tem determinante 3⁵·5³, e os coeficientes foram calculados com frações exatas. Nenhuma das 3600 escolhas produziu coeficientes inteiros para o alvo de η₂ isolado; o mesmo ocorreu com o alvo de u₅ isolado. A conclusão não depende, assim, de um ajuste de torção omitido: os dois vetores puros continuam fora da rede integral.

A obstrução tem um alcance delimitado. Ela não impede que produtos mistos das três unidades reais tenham levantamentos integrais, e tampouco decide quais desses levantamentos são unidades do anel de grupo. A próxima pergunta passa a ser aritmética de reticulados: encontrar as combinações de expoentes que satisfazem simultaneamente a integralidade e, depois, testar a inversibilidade. A direção η₄ permanece como o levantamento unitário já construído. A classe de Whitehead não está ainda coordenatizada por uma base integral global.


## 22. As direções obstruídas encontram uma combinação integral (31/12/2026)

A AH.7.440-C15 mostrou que a falha dos levantamentos puros não impede todos os produtos mistos. O primeiro levantamento unitário não trivial encontrado para as direções η₂ e u₅ corresponde a η₂²u₅⁴. Seu representante tem coeficientes inteiros e seu inverso também; a multiplicação cíclica no anel Z[C₁₅] dá exatamente 1.

A redução a um número finito de casos não veio de uma janela arbitrária de busca. Os levantamentos de η₂⁴ e u₅⁸, junto com seus inversos, são unidades integrais. Assim, basta examinar os resíduos de a módulo 4 e c módulo 8. Nos 32 casos, só passam (0,0) e (2,4). O reticulado normalizado das duas direções é, portanto, gerado por (4,0) e (2,4), com índice 16. A direção η₄ é independente nessa normalização porque já possui seu levantamento unitário U₄.

O resultado oferece uma descrição integral concreta, mas não fecha a questão de Whitehead: ainda é necessário admitir e classificar os ajustes de raízes da unidade em alvos mistos, relacionar o reticulado à imagem completa de K₁ e transportar a unidade residual para coordenadas numa base integral de Wh(C₁₅). O passo seguinte será conectar essa rede às colagens internas de Milnor, sem confundir o reticulado normalizado com a imagem global total.


## 23. A obstrução muda de índice quando se permitem torções (31/12/2026)

A AH.7.441-C15 estendeu a análise das combinações mistas aos ajustes independentes por raízes da unidade em cada componente ciclotômico. A redução finita continuou rigorosa: os levantamentos unitários de η₂⁴ e u₅⁸ permitem trabalhar com 32 resíduos de expoentes; para cada um, foram examinadas as 3600 escolhas possíveis de raízes nos quatro componentes. No total, 115200 alvos foram resolvidos por aritmética racional exata.

A enumeração encontrou quatro resíduos: (0,0), (1,6), (2,4) e (3,2). O padrão dos ajustes também foi identificado: para a coordenada a par, o sinal é comum aos quatro componentes; para a coordenada a ímpar, o componente de condutor 15 recebe o sinal oposto aos três primeiros. Em todos os casos, as potências das raízes são compatíveis com uma mesma potência de t. Assim, a condição passa a ser c+2a congruente a zero módulo 8, e o índice cai de 16 para 8.

A novidade metodológica é que os resíduos (1,6) e (3,2), ausentes no levantamento normalizado sem torção, passam a admitir levantamentos após uma mudança de sinal apenas no componente de condutor 15. Os quatro representantes canônicos e seus inversos foram multiplicados exatamente no anel Z[C₁₅], confirmando que são unidades.

O resultado ainda não identifica a rede com a imagem completa de K₁ nem fornece coordenadas integrais da classe residual em Wh(C₁₅). A etapa seguinte deverá levar essa classificação às colagens internas de Milnor e à comparação com os mapas de K-grupos.


## 24. O reticulado misto atravessa a colagem interna, mas não amplia a imagem externa (31/12/2026)

A AH.7.442-C15 conectou o reticulado ajustado da etapa anterior ao pullback de Milnor que define o bloco B. Para cada expoente admissível, a unidade (V=(-1)^a\eta_2^a\eta_4^b u_5^c) reduz a 1 em (D=\mathbb F_{25}). Isso permite pareá-la com a unidade 1 na componente de condutor 3, produzindo uma unidade real do pullback interno.

Na redução externa, o mesmo elemento também se torna 1 em (\mathbb F_{81}). Os ajustes por raízes da unidade deixam apenas o subgrupo (H_\mu=\langle(-1,-1),(1,x)\rangle), de ordem 10. A etapa 422 já havia mostrado que esse mesmo subgrupo é levantado pelas unidades −1 e t do bloco A. Assim, o reticulado ajustado é compatível com a colagem interna, mas sua contribuição conhecida não aumenta a imagem externa de \(\Delta\).

A conclusão evita um salto indevido: ainda não conhecemos a imagem completa de (K_1(B)). É necessário controlar as demais unidades de \(\mathbb Z[\zeta_{15}]\) e suas reduções simultâneas em \(\mathbb F_{25}\) e \(\mathbb F_{81}\). O resultado atual é uma descrição exata de um subgrupo, não o fechamento da fronteira.


## 25. Auditoria de uma raiz que faltava na base real (31/12/2026)

A AH.7.443-C15 encontrou uma falha de geração na conclusão anterior sobre as unidades reais. As unidades η₂ e η₄ não eram geradores primitivos: são quadrados de unidades reais ciclotômicas normalizadas. Definindo ξₐ=ζ₃₀^(1−a)(1−ζ₁₅ᵃ)/(1−ζ₁₅), temos ξ₂²=η₂, ξ₄²=η₄ e ξ₇²=η₇. Em coordenadas no gerador θ=ζ₁₅+ζ₁₅⁻¹, essas unidades têm expressões polinomiais inteiras explícitas.

A relação corrigida ξ₄u₅²=ξ₂ξ₇ reduz a lista completa de geradores reais a ξ₂, ξ₄ e u₅. O determinante intervalar de independência já certificado para η₂,η₄,u₅ continua útil: ao substituir as duas primeiras colunas por suas metades, o determinante é dividido por quatro, mas permanece estritamente negativo. Com o índice de Sinnott 1, a base integral correta é (ξ₂,ξ₄,u₅).

Isso altera uma afirmação anterior: o subgrupo gerado por (η₂,η₄,u₅) tem índice 4, e não 1. A fatoração integral da unidade residual permanece válida, mas η₄ tem coordenada 2 na direção ξ₄. A lição metodológica é importante: independência de posto completo não basta para provar que um conjunto é uma base integral; é indispensável controlar o índice e os geradores normalizados completos.


## 26. A fronteira externa é finalmente determinada (31/12/2026)

A AH.7.444-C15 completou a classificação da imagem externa de K₁. A correção da base real na etapa anterior foi essencial: a unidade ciclotômica λ=1−ζ₁₅ precisa ser incluída junto com as raízes da unidade e a base real normalizada. A compatibilidade no corpo residual F₂₅ força o expoente de λ a ser par; no fator F₈₁, isso coloca todas as reduções compatíveis dentro de ⟨y⟩.

A inclusão inversa já tinha representantes concretos: 1+t e −1 produzem (2,y) e (2,−1), que geram F₃××⟨y⟩, de ordem 80. A nova inclusão superior prova que não há elementos adicionais. Portanto a imagem de Δ tem ordem 80 e a fronteira externa tem imagem C₂.

O módulo de colagem P_(1,1−x) é, assim, o representante efetivo do elemento não nulo em K₀(R). Mas este resultado não deve ser confundido com a torção residual em Wh(C₁₅): são classes em grupos K diferentes, e as coordenadas integrais da torção de Whitehead continuam por construir.


## 20. Corrigir a régua antes de medir o reticulado (31/12/2026)

A auditoria AH.7.443-C15 mostrou que as unidades η₂ e η₄ usadas nos primeiros cálculos eram quadrados de geradores reais primitivos: η₂=ξ₂² e η₄=ξ₄². Por isso, a etapa AH.7.445-C15 reescreveu o resultado da classificação com raízes da unidade na base correta (ξ₂,ξ₄,u₅). A condição antiga c+2a≡0 (mod 8), quando A=2a e B=2b, torna-se C+A≡0 (mod 8), com A e B pares. O subreticulado assim certificado tem índice 32 na rede integral corrigida. O ponto editorial essencial é não chamar esse índice de índice total: os casos com expoentes ímpares de ξ₂ ou ξ₄ ainda não foram classificados.


## 27. A rede de levantamentos na base real corrigida (31/12/2026)

A AH.7.445-C15 levou a classificação das combinações mistas da família antiga para a base integral correta das unidades reais. Com \((\xi_2,\xi_4,u_5)\), os períodos conhecidos reduzem o problema a 128 resíduos; todos os 3600 ajustes de raízes em cada resíduo foram testados, totalizando 460800 alvos.

A condição exata é \(a\) par e \(c+a-4b\) divisível por 8. O reticulado tem base \((2,0,-2),(0,1,4),(0,0,8)\) e índice 16. O segundo gerador é especialmente informativo: uma potência ímpar de \(\xi_4\), que não levanta isoladamente, passa a levantar quando acompanhada de \(u_5^4\) e do sinal correto no fator de condutor 15. Os três geradores e seus inversos foram verificados como unidades de \(\mathbb Z[C_{15}]\).

A rede antiga da AH.7.441 é uma sub-rede de índice 2. A distinção entre índices relativos à família antiga e à base integral real completa agora está explícita. A direção não real \(\lambda\), as colagens globais e as coordenadas da torção em \(\operatorname{Wh}(C_{15})\) continuam abertas.


## 28. A unidade residual ganha coordenadas integrais (31/12/2026)

A AH.7.446-C15 concluiu uma etapa importante da investigação: a base integral de Whitehead para \(C_{15}\) foi construída diretamente a partir do pullback \(R=A\times_{C_0}B\). A condição de colagem reduz-se a uma congruência de expoentes módulo 8, e quatro unidades explícitas \(V_1,V_2,V_3,V_4\), com inversos também explícitos, realizam uma base do reticulado completo.

Com \(SK_1(\mathbb Z[C_{15}])=0\) e a torção das unidades igual a \(\{\pm C_{15}\}\), essa base de unidades passa a ser uma base integral de \(\operatorname{Wh}(C_{15})\). A identidade \(U_4=V_2^2V_4^{-3}\) transforma a unidade residual em um vetor concreto:
\[
[F_3^{(4)}]=(0,2,0,-3).
\]
O inverso tem coordenadas \((0,-2,0,3)\). O resultado confirma a infinitude da classe e dá uma representação aritmética precisa para as próximas comparações entre multiplicadores.

A investigação não está inteiramente encerrada: falta comparar todos os multiplicadores admissíveis e interpretar geometricamente as coordenadas. Mas a base integral e as coordenadas da classe residual, antes abertas, estão agora determinadas.


## 21. Duas órbitas, duas torções (31/12/2026)

A comparação AH.7.447-C15 fecha o teste que motivou a entrada no primeiro módulo composto. Em (L(15,1)), os quatro multiplicadores de grau (+1) são (1,4,11,14). A simetria de inversão agrupa (1) com (14), e (4) com (11). Mas as duas órbitas não são equivalentes do ponto de vista da torção: a primeira tem torção nula, representada pela identidade; a segunda tem coordenadas ((0,-2,0,3)) na base integral de Whitehead construída na AH.7.446. A diferença é uma classe de ordem infinita. Assim, a torção distingue precisamente as duas órbitas admissíveis neste caso composto.


## 22. Homotopia, simplicidade e homeomorfismo em C15 (31/12/2026)

A AH.7.448-C15 interpreta a diferença algébrica das torções. As quatro autoequivalências de grau +1 de L(15;1,1) são quatro classes homotópicas distintas, pelos dados (multiplicador, grau). A inversão agrupa-as em {1,14} e {4,11}. A classificação de homeomorfismos por representações permite apenas a=±1 para uma auto-homeomorfia deste lens space. Assim, {1,14} contém homeomorfismos e tem torção zero; {4,11} não contém homeomorfismos e tem torção não nula (0,−2,0,3). A torção é aqui a obstrução que impede a classe de homotopia de ser simples. Não se extrapola este critério para outros espaços lens.


## 23. Da experiência C15 à contagem geral de órbitas (31/12/2026)

A AH.7.449 separa o que é aritmético do que é topológico. Para qualquer ordem ímpar n, cada fator primo-potência oferece duas raízes locais de a²=1; o teorema chinês dos restos combina as escolhas. A inversão global identifica cada configuração de sinais com a oposta, produzindo 2^(ω(n)−1) órbitas. Em C15, ω(15)=2 e surgem exatamente duas órbitas, como já calculado. Mas a contagem não diz se suas torções serão diferentes em outro n. Essa distinção deve ser calculada e demonstrada caso a caso, começando pelo candidato C21.


## 29. A ação de \(C_{15}\) explica o cancelamento da torção (31/12/2026)

A AH.7.449-C15 calculou a ação do automorfismo \(t\mapsto t^4\) sobre a base integral de Whitehead. A matriz
\[
M_4=
\begin{pmatrix}
-1&0&0&0\\
0&-1&0&0\\
2&0&1&0\\
0&3&0&1
\end{pmatrix}
\]
é involutiva e envia \(\tau_4=(0,-2,0,3)\) em \(-\tau_4\). Isso explica como a classe de homotopia do multiplicador 4 pode ter ordem dois e, ainda assim, possuir torção de ordem infinita: na composição, a segunda parcela é transportada pela ação e cancela a primeira.

A identidade de cociclo \(\tau_{gh}=\tau_g+M_g\tau_h\) foi verificada exatamente para todos os 16 pares do grupo \(\{1,4,11,14\}\). O resultado conecta a classificação das autoequivalências, a base integral e a estrutura algébrica da ação no grupo de Whitehead.


## 24. A segunda experiência composta: C21 (31/12/2026)

Depois de C15, o caso C21 testa se a distinção por torção era apenas um acidente do primeiro exemplo. As raízes de a²=1 módulo 21 são 1, 8, 13 e 20. Para a=8, o fator residual F₃=(1+t+…+t⁷)²−3N tem determinante circulante 1 e inverso integral explícito. A torção é [F₃]⁻¹; Higman mostra que sua classe tem ordem infinita, pois a unidade normalizada não é ±tʲ. A inversão dá a mesma torção para 13. A identidade e seu par 20 têm torção zero. Assim, C21 reproduz a distinção entre as duas órbitas de sinal. Ainda não temos uma base integral de Wh(C21), nem uma generalização universal.


## 30. A torção geométrica é um cobordo, mas a cohomologia conserva uma classe de ordem dois (31/12/2026)

A AH.7.450-C15 estudou a ação do grupo \(G=\{1,4,11,14\}\) sobre a rede integral de Whitehead obtida na AH.7.446-C15. O grupo é \(C_2\times C_2\), e a ação fatoriza pelo quociente que envia 4 e 11 à involução \(M_4\), deixando 1 e 14 com a identidade.

Um cociclo é determinado por seu valor \(x\) no multiplicador 4. A condição de cociclo exige \((I+M_4)x=0\). O reticulado inteiro anti-invariante tem base \(p_0=(1,0,-1,0)\) e \(q_0=(0,2,0,-3)\). Os cobordos formam o sub-reticulado gerado por \(2p_0\) e \(q_0\). Daí surge \(H^1(G,\operatorname{Wh}(C_{15}))\cong\mathbb Z/2\).

A torção geométrica \(v=(0,-2,0,3)\) é \(-q_0\), e satisfaz \(v=(I-M_4)w\), com \(w=(0,-1,0,0)\). Logo seu cociclo é cohomologicamente trivial, embora \(v\) continue sendo uma torção individual não nula e de ordem infinita na rede. A classe cohomológica não trivial é a paridade da direção \(p_0\). Ainda não se demonstrou que essa classe abstrata seja realizada por uma família geométrica de autoequivalências.

O cálculo foi reproduzido por aritmética inteira exata, inclusive as 16 identidades de cociclo. A distinção entre um elemento de Whitehead não nulo e a classe de um cociclo em \(H^1\) evita uma conclusão equivocada: o cancelamento cohomológico não apaga a torção geométrica individual.


## 31. O retrato cohomológico de grau baixo da ação em Whitehead (31/12/2026)

A AH.7.451-C15 completa parte do retrato algébrico iniciado com a matriz \(M_4\). Além da classe de ordem dois em \(H^1\), o cálculo da resolução periódica tensorial de \(C_2\times C_2\) fornece \(H^2\cong(\mathbb Z/2)^4\). Os invariantes da rede são duas direções livres, geradas por \(e_3,e_4\), e os coinvariantes são \(\mathbb Z^2\oplus\mathbb Z/2\).

O cálculo de \(H^2\) é inteiramente integral. Os cociclos de grau dois são descritos por seis parâmetros inteiros; os cobordos removem dois parâmetros e as paridades de quatro outros sobrevivem independentemente. Isso identifica quatro classes abstratas de ordem dois. O verificador constrói os diferenciais do complexo total e confirma \(d^2=0\), além das parametrizações e das imagens.

A interpretação deve permanecer contida: essas classes pertencem à cohomologia do grupo de multiplicadores com coeficientes no reticulado de Whitehead. Não são, sem construção adicional, torções de autoequivalências nem obstruções geométricas realizadas. A próxima investigação deverá estudar se existe algum mecanismo topológico que realize essas classes, ou se há restrições geométricas que as excluam.


## 32. As quatro classes de \(H^2\) ganham representantes de extensão (31/12/2026)

A AH.7.452-C15 transforma as classes abstratas de \(H^2(G,\operatorname{Wh}(C_{15}))\) em dados explícitos de extensões de grupos. Para cada classe escolhem-se levantamentos \(R,S\) dos dois geradores do grupo de multiplicadores, e registram-se seus quadrados e a relação de conjugação entre eles.

As condições de compatibilidade reduzem-se a três equações integrais envolvendo \(M\) e os vetores \(A,B,C\). A família de soluções tem seis parâmetros; mudanças dos levantamentos removem as partes não essenciais, deixando quatro paridades independentes. Cada uma das quatro classes geradoras tem, assim, uma apresentação de extensão compatível.

A realização demonstrada é algébrica, no sentido da classificação de extensões por \(H^2\). Não se deve confundi-la com uma realização topológica: ainda não há uma variedade, um espaço lens ou uma família de autoequivalências construída a partir dessas extensões. A fronteira entre classificação algébrica e realização geométrica permanece explícita.


## 33. Três classes de extensão levam a grupos de Bieberbach (31/12/2026)

A AH.7.453-C15 testou as dezesseis classes de \(H^2(G,\operatorname{Wh}(C_{15}))\) quanto à presença de elementos de ordem finita. Como o quociente \(G=C_2\times C_2\) tem três subgrupos cíclicos de ordem dois, bastou examinar os quadrados dos levantamentos de \(r,s,rs\) módulo as imagens de norma correspondentes.

O resultado exato é que somente três classes são livres de torção: os parâmetros de paridade \((m,a_3,a_4,c_3)\) são \((0,0,1,1)\), \((1,1,0,1)\) e \((1,1,1,1)\). As outras treze possuem um elemento de ordem dois. Em cada classe livre de torção, o subgrupo \(T=\langle L,S\rangle\) é abeliano, normal, maximal e isomorfo a \(\mathbb Z^4\), com índice dois. A ação do quociente \(C_2\) é fiel. Portanto, são grupos de Bieberbach de dimensão quatro e grupos fundamentais de variedades compactas planas.

A descoberta fornece uma realização geométrica das extensões como grupos fundamentais de variedades planas, mas não identifica essas variedades com \(L(15,1)\), nem constrói autoequivalências lens. Além disso, as três classes em \(H^2(G,L)\) ainda precisam ser comparadas sob isomorfismos abstratos e equivalências afins; não se conclui que correspondam a três variedades não difeomorfas.


## 34. Três grupos de Bieberbach, três tipos integrais de holonomia (31/12/2026)

A AH.7.454-C15 responde à pergunta que ficou aberta na etapa anterior: as três classes livres de torção não são apenas classes cohomológicas diferentes; elas dão grupos abstratos dois a dois não isomorfos.

O argumento usa o reticulado característico de translações \(T\cong\mathbb Z^4\). Para a involução de holonomia \(H\), comparamos os reticulados de vetores fixos e anti-fixos. O índice \([T:T^++T^-]\) vale 1, 2 e 6 nos três casos. Como um isomorfismo dos grupos de Bieberbach preservaria o subgrupo de translações e conjugaria integralmente as ações de holonomia, esses índices distintos impedem qualquer isomorfismo entre os grupos.

A abelianização também separa a primeira extensão das outras duas, mas não separa o segundo e o terceiro casos; o índice integral de holonomia conclui a distinção. Portanto, as três extensões dão três variedades compactas planas não difeomorfas. A classificação afim completa e qualquer relação com o espaço lens \(L(15,1)\) continuam questões abertas.


## 34. A topologia integral das três variedades planas (31/12/2026)

A AH.7.455-C15 mostrou que as três variedades compactas planas associadas aos grupos de Bieberbach não isomorfos são orientáveis e têm os mesmos números de Betti: \((1,2,2,2,1)\). O cálculo vem da ação da holonomia efetiva sobre as potências exteriores do reticulado de translações. A característica de Euler é zero.

A homologia integral distingue a primeira variedade das outras duas: a primeira tem torção \((\mathbb Z/2)^2\) em \(H_1\) e \(H_2\), enquanto as outras têm \(\mathbb Z/2\). As variedades segunda e terceira não são separadas por esses grupos de homologia; a distinção anterior por índice integral de holonomia continua necessária.

A dualidade de Poincaré e o teorema dos coeficientes universais determinam os grupos de homologia e cohomologia, mas não os produtos cup. O anel de cohomologia integral, as classes características e as estruturas afins permanecem questões em aberto. Não foi estabelecida relação com o espaço lens \(L(15,1)\).


## 35. O anel racional não distingue as três variedades (31/12/2026)

A AH.7.456-C15 avançou dos números de Betti para a estrutura multiplicativa racional. As três variedades planas têm holonomia efetiva de ordem dois, com duas direções fixas e duas anti-fixas. A álgebra exterior de covetores tem como invariantes os geradores \(x,y\) de grau um e \(z=u\wedge v\) de grau dois. O anel é
\[
H^*(M_i;\mathbb Q)\cong\Lambda_{\mathbb Q}(x,y)\otimes\mathbb Q[z]/(z^2).
\]
Portanto, os três exemplos têm o mesmo anel racional. A informação de torção é apagada ao passar para \(\mathbb Q\), e o anel integral completo não foi calculado. Permanecem abertos os produtos cup envolvendo classes de torção, bem como as operações cohomológicas integrais.


## 36. O modelo afim abre o cálculo integral (31/12/2026)

A AH.7.457-C15 encontrou uma descrição explícita das três variedades como quocientes livres de um toro \(T^4\) por involuções afins. A aplicação é \(f_i([x])=[H_ix+a_i/2]\), com \(f_i^2=1\), e a condição \(a_i\notin(I+H_i)T_i\) impede pontos fixos.

Esse modelo permite usar a sequência espectral de Cartan–Leray. A página \(E_2^{p,q}=H^p(C_2,H^q(T^4;\mathbb Z))\) foi calculada exatamente por formas de Smith. O resultado mostra diferenças integrais entre a primeira variedade e as outras duas já na ação sobre a cohomologia do toro. A página \(E_2\), porém, não é a resposta final: diferenciais, extensões e produtos cup permanecem em aberto. A investigação não declara ainda o anel de cohomologia integral.

## 37. A primeira transgressão integral (31/12/2026)

Na AH.7.458-C15, a sequência de Cartan–Leray deixou de ser apenas uma página de grupos calculados por Smith. O quadrado do levantamento afim do gerador da holonomia é uma translação \(a_i\), e essa classe de extensão controla a transgressão de grau um: cada covetor invariável \(\lambda\) envia-se em \(\lambda(a_i)\bmod2\). Em cada uma das três variedades, esse mapa atinge a classe não nula de \(H^2(C_2;\mathbb Z)\). Assim, \(d_2^{0,1}\) é sobrejetivo, o termo \(E_3^{2,0}\) desaparece e resta em \(E_3^{0,1}\) um sub-reticulado de índice dois e posto dois.

O cálculo identifica uma primeira obstrução integral concreta, mas não resolve a sequência espectral inteira. Não foram determinados todos os diferenciais, as extensões aditivas nem os produtos cup de torção. A meta do anel integral permanece aberta.

## 38. Um diferencial que desaparece por estrutura (31/12/2026)

A AH.7.459-C15 examinou o termo \(E_2^{1,1}\) da sequência de Cartan–Leray. O seu diferencial \(d_2^{1,1}\) tem como alvo \(H^3(C_2;\mathbb Z)\), que é zero para o módulo trivial dos inteiros. A resolução periódica do grupo cíclico de ordem dois mostra diretamente essa anulação. Portanto, sem depender de escolhas de bases ou cálculos numéricos, \(d_2^{1,1}=0\) nas três variedades.

É uma conclusão estrutural, mas limitada: não determina o diferencial \(d_2^{0,2}\), nem as extensões ou os produtos cup integrais. O próximo passo precisa tratar a ação em grau dois e a compatibilidade multiplicativa com a transgressão de grau um.

## 39. A transgressão de grau dois distingue a primeira variedade (31/12/2026)

A AH.7.460-C15 levou a classe de extensão afim um grau adiante. Em grau dois, o diferencial \(d_2^{0,2}\) é a contração dos bivetores invariantes com a translação \(a_i=r_i^2\), tomada depois no quociente por normas do módulo dual. A aritmética integral mostra uma diferença nítida: em \(M_1\), uma das duas classes invariantes produz o covetor \((0,3,0,1)\), que não é uma norma e representa a classe não nula de ordem dois. Em \(M_2\) e \(M_3\), os covetores produzidos são normas e desaparecem no alvo.

Assim, a imagem de \(d_2^{0,2}\) é \(\mathbb Z/2\) no primeiro caso e zero nos outros dois. Essa diferença é uma informação adicional da sequência espectral integral, além das diferenças já encontradas nos grupos de homologia. Ainda não foram determinados todos os diferenciais, as extensões finais ou os produtos cup integrais.

## 40. A multiplicatividade fecha um diferencial, mas não o seguinte (31/12/2026)

Na AH.7.461-C15, a estrutura multiplicativa da sequência de Cartan–Leray transforma a transgressão de grau um em informação para \(d_2^{2,1}\): a avaliação do covetor na classe de extensão produz o gerador de \(H^4(C_2;\mathbb Z)\). O mapa é sobrejetivo nas três variedades, embora o tamanho do núcleo dependa do caso.

A auditoria também impediu uma conclusão precipitada. O alvo de \(d_2^{1,2}\) não desaparece: ele é \((\mathbb Z/2)^2\) em \(M_1\) e \(\mathbb Z/2\) em \(M_2,M_3\). Assim, o diferencial seguinte precisa de cálculo próprio. O avanço reforça a distinção entre uma consequência estrutural demonstrada e uma questão que ainda exige representantes explícitos.

## 41. O diferencial de grau misto elimina os alvos de torção (31/12/2026)

A AH.7.462-C15 retomou os grupos \(E_2^{3,1}\), que haviam sido calculados na etapa anterior e não podiam ser descartados por simples anulação. O produto cup com a classe de extensão, combinado à contração entre bivetores duais e translações, fornece representantes explícitos para \(d_2^{1,2}\).

A checagem das redes integrais mostra que a aplicação é bem definida nos quocientes e que as imagens geram todo o alvo nos três modelos. Assim, \(d_2^{1,2}\) é sobrejetivo em cada variedade e \(E_3^{3,1}=0\). A conclusão é precisa, mas local: outros termos da sequência espectral e as extensões aditivas ainda precisam ser acompanhados antes de reconstruir a cohomologia integral final.

## 42. A transgressão de grau três deixa uma classe residual apenas em \(M_1\) (31/12/2026)

A AH.7.463-C15 levou a contração com a classe de extensão ao terceiro grau exterior. O cálculo integral encontrou \(E_2^{0,3}\cong\mathbb Z^2\) nas três variedades, mas os alvos são diferentes: \(M_1\) possui \(E_2^{2,2}\cong(\mathbb Z/2)^2\), enquanto os alvos de \(M_2\) e \(M_3\) são nulos.

Em \(M_1\), uma das duas classes invariantes contrai para uma classe não nula de ordem dois, enquanto a outra tem contração zero. O diferencial tem, portanto, imagem \(\mathbb Z/2\) e núcleo de índice dois. Em \(M_2\) e \(M_3\), ele se anula por ausência de alvo. A página \(E_3\) conserva uma classe de torção em \(E_3^{2,2}\) somente no primeiro modelo. O resultado ainda é parcial: a sequência espectral precisa ser acompanhada até a estabilização e suas extensões aditivas resolvidas.

## 43. A transgressão seguinte é injetiva nos três modelos (31/12/2026)

Na AH.7.464-C15, a investigação passou da transgressão de invariantes de grau três para a cohomologia de grupo em grau um com coeficientes em \(\Lambda^3T^*\). A contração com a classe de extensão produziu uma aplicação bem definida e injetiva em todos os três modelos.

O resultado comum é o desaparecimento de \(E_3^{1,3}\). Os cokernels da aplicação entrante foram inicialmente calculados, mas ainda não incorporavam a aplicação de saída \(d_2^{3,2}\). A auditoria AH.7.467 concluiu que \(E_3^{3,2}=0\) nos três modelos. A comparação reforça a necessidade de acompanhar as classes torsionais por bidegrau, sem confundir a página \(E_3\) com a cohomologia integral final. A estabilização e as extensões aditivas permanecem por resolver.

## 44. A classe de volume transgride em todos os modelos (31/12/2026)

Na AH.7.465-C15, a classe de volume de grau quatro foi submetida à transgressão \(d_2^{0,4}\). A orientação comum dos três modelos, expressa por \(\det H_i=1\), faz com que \(E_2^{0,4}\) seja infinito cíclico. A contração com a classe da extensão afim produz, nos três casos, uma classe não nula de ordem dois.

Os alvos, contudo, têm tamanhos diferentes: \(E_2^{2,3}\) é \((\mathbb Z/2)^2\) em \(M_1\) e \(\mathbb Z/2\) em \(M_2,M_3\). O diferencial tem imagem de ordem dois em todos. Assim, o núcleo é \(2\mathbb Z\), e o cokernel conserva uma cópia de \(\mathbb Z/2\) apenas em \(M_1\). Essa é uma informação da página \(E_3\), não ainda uma descrição da cohomologia integral final: diferenciais posteriores e extensões aditivas continuam em aberto.

## 45. Dois diferenciais de ordem três se anulam por razões estruturais (31/12/2026)

A AH.7.466-C15 evita uma extrapolação indevida da fórmula de contração: para \(d_3\), não basta repetir a expressão usada em \(d_2\). Em vez disso, foram examinados os alvos. A cohomologia de \(C_2\) com coeficientes triviais dá \(H^3(C_2;\mathbb Z)=0\), anulando \(E_3^{3,0}\). O cálculo anterior AH.7.462 mostrou que \(d_2^{1,2}\) é sobrejetivo em cada variedade, eliminando \(E_2^{3,1}\) na página seguinte. Assim, \(d_3^{0,2}\) e \(d_3^{0,3}\) são nulos nos três modelos. A investigação ainda precisa enfrentar \(d_3^{0,4}\), cujo alvo não foi eliminado por esses argumentos.


## 46. Auditoria da saída corrige o termo \(E_3^{3,2}\) (31/12/2026)

A AH.7.467-C15 identificou uma omissão importante na leitura da página espectral: a AH.7.464 havia calculado o cokernel do diferencial que chega a \(E_2^{3,2}\), mas não o núcleo do diferencial que sai desse termo. A periodicidade de dois identifica \(d_2^{3,2}\) com a contração integral já verificada em \(d_2^{1,2}\), que é sobrejetiva. Para concluir que \(E_3^{3,2}=0\), foi necessário ainda comparar o núcleo dessa saída com a imagem entrante de \(d_2^{1,3}\): as ordens coincidem, e a identidade \(d_2^2=0\) dá a inclusão. Assim os subgrupos são iguais, e então \(d_3^{0,4}=0\) por nulidade do alvo. O registro anterior da AH.7.464 foi preservado como cálculo do cokernel entrante, mas sua interpretação como termo completo de \(E_3\) foi corrigida.


## 47. A página \(E_3\) é compilada até grau total quatro (31/12/2026)

A AH.7.468-C15 reúne os diferenciais de segunda ordem que ainda faltavam para fechar a página \(E_3\) na faixa de graus totais até quatro. O trabalho não se limitou a tomar cokernels: para cada bidegrau, foi necessário calcular simultaneamente o núcleo do mapa de saída e o quociente pela imagem do mapa de entrada. As novas contrações \(d_2^{0,2}\), \(d_2^{2,2}\) e \(d_2^{2,3}\) foram verificadas sobre redes integrais por forma normal de Smith, incluindo as relações dos quocientes.

Dois termos que pareciam conservar torção quando se olhava apenas para a imagem entrante desaparecem após considerar também o mapa de saída: \(E_3^{2,2}=E_3^{2,3}=0\) nos três modelos. A tabela completa até grau total quatro deixa apenas os termos livres em \(p=0\), além dos grupos \((\mathbb Z/2)^2\) ou \(\mathbb Z/2\) em \((1,1)\) e \((1,2)\). Isso ainda não é a cohomologia integral final: diferenciais posteriores, extensões aditivas e produtos cup integrais permanecem em aberto.


## 48. A classe de orientação chega à página final e determina \(H^4\) (31/12/2026)

A AH.7.469-C15 fechou o último possível caminho de saída para a classe de volume. A periodicidade de dois identifica \(d_2^{4,1}\) com o diferencial sobrejetivo já estudado em grau anterior. A imagem entrante de \(d_2^{2,2}\) e o núcleo de \(d_2^{4,1}\) têm as mesmas ordens, e a identidade \(d_2^2=0\) fornece a inclusão; assim \(E_3^{4,1}=0\).

Com isso, os alvos de \(d_3^{0,4}\) e \(d_4^{0,4}\) são nulos. O alvo de \(d_5^{0,4}\) também é nulo pela cohomologia de \(C_2\) com coeficientes triviais, e para ordens maiores não há bidegrau de destino. Como não existem diferenciais entrando na coluna \(p=0\), a classe \(2\mathbb Z\) de \(E_3^{0,4}\) sobrevive até \(E_\infty\). Os demais termos de grau total quatro já são nulos. Portanto \(H^4(M_i;\mathbb Z)\cong\mathbb Z\) para os três quocientes afins. A investigação agora pode concentrar-se nas extensões integrais de graus um a três e nos produtos cup.


## 49. A estrutura aditiva integral é determinada (31/12/2026)

A AH.7.470-C15 transforma a estabilização da sequência de Cartan–Leray em grupos de cohomologia integral. Os únicos termos de torção que sobrevivem nas filtrações de graus dois e três são os mesmos módulos \(T_i\): \((\mathbb Z/2)^2\) para o primeiro modelo e \(\mathbb Z/2\) para os outros dois. Como os quocientes livres são \(\mathbb Z^2\), as extensões se cindem como grupos abelianos, embora a cisão não seja canônica.

O resultado determina \(H^0\) a \(H^4\) como grupos: \(H^1\) tem posto dois; \(H^2\) e \(H^3\) têm posto dois e a torção indicada; \(H^4\) é infinito cíclico. A distinção entre estrutura aditiva e multiplicativa permanece essencial: os grupos estão determinados, mas os produtos cup integrais, sobretudo os que envolvem torção, ainda não foram calculados.


## 50. O primeiro produto cup integral é calculado no quociente livre (31/12/2026)

A AH.7.471-C15 calcula o produto dos dois geradores livres de \(H^1\) nas redes integrais invariantes. A transgressão de grau dois tem alvo finito, de modo que seu núcleo não é obtido impondo contração literalmente nula: é necessário exigir que a contração pertença à rede de cobordos. Com essa distinção, as coordenadas do produto na base de \(E_\infty^{0,2}\) são \((1,6)\), \((-1,6)\) e \((1,-6)\) nos três modelos. Em todos, a projeção livre é primitiva.

A etapa não fecha ainda o produto integral em \(H^2\), porque esse grupo contém torção. Também não determina os quadrados dos geradores de grau um, que podem ser classes de ordem dois. A próxima análise precisa isolar precisamente essas parcelas torsionais antes de declarar o anel integral.


## 51. Os quadrados de grau um desaparecem (31/12/2026)

A AH.7.472-C15 elimina uma das ambiguidades multiplicativas: nenhum gerador integral de \(H^1\), nem qualquer combinação linear deles, tem quadrado não nulo. O argumento passa pela redução módulo dois: a classe reduzida levanta a coeficientes módulo quatro, anulando \(Sq^1\); em grau um, essa operação é o próprio quadrado. A estrutura de \(H^2\), com torção apenas de expoente dois e parte livre, então elimina a possibilidade de um quadrado oculto em \(2H^2\).

O produto cruzado entre os dois geradores ainda pode ter uma componente torsional que não é detectada pela projeção livre de AH.7.471. A investigação continua, portanto, sem declarar completo o anel integral.


## 52. O Bockstein delimita a ambiguidade torsional (31/12/2026)

A AH.7.473-C15 transforma a dúvida sobre a parcela torsional de \(x_1\smile x_2\) em uma tarefa concreta. O teorema dos coeficientes universais determina as dimensões dos grupos módulo dois e mostra que os subgrupos \(T_i\) aparecem como imagens dos Bocksteins. A redução de \(H^2\) integral é injetiva após quocientar por \(2H^2\), de modo que a componente torsional pode ser distinguida na cohomologia módulo dois.

Ainda não calculamos o produto de cociclos \(\bar x_1\smile\bar x_2\). As dimensões e a exatidão não substituem essa multiplicação. A etapa seguinte precisa construir um modelo celular ou resolver explicitamente os cociclos do grupo cristalográfico.


## 53. O mapa cup em grau (1,1) (31/12/2026)

Com os quadrados de classes de grau um anulados e a anticomutatividade graduada, o mapa \(H^1\otimes H^1\to H^2\) reduz-se a um único gerador \(z=x_1\smile x_2\). A projeção livre primitiva encontrada anteriormente garante que esse gerador tem ordem infinita. Assim, o mapa inteiro tem imagem \(\mathbb Z\) e núcleo explícito. Resta identificar a componente de \(z\) na torção de \(H^2\), distinção que a estrutura aditiva, sozinha, não fornece.


## 53. Do homomorfismo ao cociclo (31/12/2026)

A AH.7.475-C15 explicita os representantes do produto de dois geradores de \(H^1\). A relação \(g^2=T(a_i)\) fixa o valor de cada homomorfismo no levantamento \(g\), informação que não pode ser descartada ao escrever os cociclos. A fórmula \(c(u,v)=\varphi(u)\psi(v)\) dá um representante concreto. O desafio restante é converter esse representante numa classe do complexo finito que calcula \(H^2\), distinguindo a parcela livre já conhecida da parcela torsional.


## 54. Da tabela de geradores ao cociclo global (31/12/2026)

A AH.7.476-C15 elimina uma limitação importante da etapa anterior: a fórmula do produto cup não fica restrita aos valores numa lista de geradores. Na forma normal \(T(v)g^\epsilon\), os homomorfismos de grau um são escritos explicitamente e o produto \(c(g,h)=\varphi(g)\psi(h)\) define um cociclo em todo o grupo cristalográfico. A identidade é consequência algébrica da aditividade. A auditoria computacional confirma a lei de grupo e o cociclo em uma amostra ampla de formas normais.

Isso ainda não fornece as coordenadas da classe em \(H^2\). Para chegar à parcela torsional, é indispensável comparar o cociclo com cobordos em uma resolução integral ou em um complexo celular que calcule a cohomologia da variedade.


## 55. A restrição ao toro não enxerga a parcela torsional (31/12/2026)

A AH.7.477-C15 esclarece por que a forma alternada \(x\wedge y\), embora determine a parcela livre do produto, não resolve a componente torsional. O recobrimento toroidal tem cohomologia de grau dois livre; toda torção do quociente desaparece quando puxada ao recobrimento. A investigação precisa, portanto, preservar a informação da extensão afim. Essa constatação evita insistir em cálculos no toro que, por princípio, não poderiam distinguir os levantamentos torsionais.


## 56. A filtração mostra exatamente onde está a ambiguidade (31/12/2026)

A AH.7.478-C15 organiza a informação já obtida em uma sequência exata: a torção de \(H^2\) é o núcleo da restrição ao recobrimento toroidal, enquanto o quociente é a parte livre de posto dois. A sequência se cinde como grupo abeliano, mas essa cisão não vem escolhida pela sequência espectral. Assim, a projeção livre de \(x_1\smile x_2\) não seleciona um representante único entre os levantamentos que diferem por torção. O próximo cálculo precisa construir essa escolha por meio de cochains celulares integrais, sem atribuir coordenadas torsionais por conveniência.


## 57. A relação afim isolada não detecta o produto (31/12/2026)

Na AH.7.479, a relação \(g^2=T(a_i)\) foi isolada e examinada. Ela gera apenas um subgrupo cíclico infinito, não duas direções independentes. Além disso, em cada modelo uma das classes de grau um se anula nesse subgrupo. O produto cup, portanto, restringe-se a zero. O resultado delimita o que a relação afim pode oferecer: para encontrar a componente torsional, será indispensável combinar essa relação com as demais direções de translação no cálculo global.


## 58. Uma segunda direção fixa torna o produto visível (31/12/2026)

A AH.7.480 acrescenta ao gerador afim uma direção de translação fixa independente. O subgrupo resultante é \(\mathbb Z^2\), e o produto cup é avaliado por um determinante. Os valores \(1,-2,2\) mostram que o produto não desaparece nessas restrições. O caso M3 também exigiu corrigir o sinal da avaliação da segunda classe no gerador afim: \(q=-1\). A componente torsional global, contudo, ainda não está identificada.


## 59. A rede fixa completa distingue os modelos (31/12/2026)

A AH.7.481 substitui a escolha de uma única segunda direção pelo estudo da rede integral completa de vetores fixos da holonomia. O funcional obtido tem imagem \(\mathbb Z\) em M1 e \(2\mathbb Z\) em M2 e M3. Essa diferença é uma informação aritmética intrínseca às restrições calculadas. Ainda não identifica a componente torsional global, mas restringe a forma que qualquer cálculo integral completo deverá assumir.


## 60. O fator dois aparece no conúcleo da restrição (31/12/2026)

A AH.7.482 calcula núcleo e conúcleo do funcional da AH.481. O núcleo é a direção \(a_i\) em todos os modelos. O conúcleo é trivial em M1 e \(\mathbb Z/2\) em M2 e M3. Esse fator dois é real no mapa de restrição, mas ainda não pode ser chamado de componente torsional do produto cup global. A distinção entre esses objetos é mantida como requisito de rigor.


## 61. Um limite definitivo das restrições a toros (31/12/2026)

A AH.7.483 estabelece que qualquer homomorfismo de um grupo de torção para \(\mathbb Z\) é nulo. Assim, as restrições a subgrupos de posto dois, embora úteis para a parte livre, são estruturalmente incapazes de revelar a componente torsional de \(H^2\). A investigação muda de estratégia: em vez de acumular novas restrições com alvo livre, deverá construir cochains globais no quociente afim ou uma resolução com informação torsional.


## 62. O cociclo global é avaliado em ciclos de relações

**Correção de auditoria:** A auditoria da AH.484 refinou a construção: palavras de relação não geram automaticamente ciclos bar. Apenas os seis comutadores, após corrigir os termos inversos, deram ciclos genuínos usados no cálculo. As avaliações M3 foram corrigidas. A investigação preserva a ressalva: ainda não há base de (H_2) nem coordenadas torsionais globais.


## 63. Coinvariantes de grau dois e cautela espectral (31/12/2026)

A AH.7.485 calcula a ação induzida da involução em \(H_2(T^4;\mathbb Z)\). A forma normal de Smith mostra uma parte livre de posto dois e torção de expoente dois: quatro fatores em M1, dois em M2 e M3. O funcional cup dos ciclos de comutadores anula as relações de coinvariância e, portanto, desce a esse quociente. Mas o resultado é apenas o termo \(E^2_{0,2}\) da sequência espectral homológica. Diferenciais e extensões ainda precisam ser determinados antes de concluir algo sobre \(H_2\) do quociente.


## 64. O termo de origem da diferencial homológica (31/12/2026)

A AH.7.486 calcula \(E^2_{2,1}\), o grupo que pode alimentar a diferencial para os coinvariantes de \(H_2(T^4)\). M1 fornece dois fatores de ordem dois; M2 e M3, um fator cada. O cálculo depende da ação linear, enquanto a extensão afim ainda deverá entrar na determinação da diferencial. Esta separação impede atribuir à parte afim efeitos antes de construir o mapa espectral correspondente.


## 65. A extensão afim tem classe de ordem dois (31/12/2026)

A AH.7.487 calcula o grupo \(H^2(C_2;\mathbb Z^4)\) e identifica nele a classe representada pelo vetor de translação \(a_i\). Nos três modelos, a classe é não nula e tem ordem exatamente dois. O resultado confirma que a parte afim não pode ser descartada na sequência espectral. Ainda não fornece a diferencial homológica: o próximo trabalho deve construir o pareamento que transporta essa classe para \(E^2_{0,2}\).


## 66. A classe afim atua na diferencial homológica (31/12/2026)

A AH.488 identifica a diferencial \(d_2\) como cap com a classe de extensão afim e produto exterior: \(u\mapsto a_i\wedge u\). Os cálculos integrais reduzem a torção dos coinvariantes de grau dois. Uma auditoria espectral adicional é necessária antes de tratar o cokernel como termo de página infinita: a diferencial \(d_3\) com origem em \(E^3_{3,0}\) pode, em princípio, atingir \(E^3_{0,2}\). A investigação mantém essa ressalva explícita.


## 67. Auditoria condicional da linha q=0 (31/12/2026)

A AH.489 calculou quocientes condicionais sob a hipótese de que d₂:E²₃,₀→E²₁,₁ envia o gerador à classe afim. A identificação da diferencial não foi demonstrada em nível de cadeias. A dualidade integral e UCT não a confirmam nem a refutam sem resolver a filtração e a extensão final. Portanto, não se afirma que E³₃,₀=0, nem que d₃ desaparece.

A AH.489 registra apenas a hipótese de que \(d_2:E^2_{3,0}\to E^2_{1,1}\) envia o gerador à classe afim. Como não há derivação em cadeias, a injetividade não está demonstrada. Logo, \(E^3_{3,0}\) e a possível \(d_3\) continuam em aberto.

## 68. Poincaré como restrição, não como cálculo de diferenciais (31/12/2026)

A AH.490 compara a torção de \(H_1\), obtida independentemente por abelianização, com a torção exigida em \(H_2\) por UCT e dualidade. Os tipos coincidem com a torção do termo candidato \(E^3_{0,2}\), mas isso não determina \(E^\infty\): uma diferencial posterior pode reduzir esse termo e a extensão final pode absorver um quociente finito na rede livre. Assim, a dualidade não calcula \(d_3\) nem decide a hipótese condicional AH.489.

## 69. A abelianização confirma a torção de \(H_1\) (31/12/2026)

A AH.491 recalcula \(H_1\) diretamente da apresentação cristalográfica. As relações de conjugação dão o bloco \(H_i-I\), e a relação afim \(g^2=T(a_i)\) fornece a última coluna. A forma normal de Smith confirma \(\mathbb Z^2\oplus(\mathbb Z/2)^2\) em M1 e \(\mathbb Z^2\oplus\mathbb Z/2\) em M2/M3. Essa auditoria independente reforça a base usada pela dualidade de Poincaré, mas não substitui a construção das diferenciais da sequência espectral.


## 70. A extensão final precisa acoplar-se à parte livre (31/12/2026)

A AH.492 classifica por Smith as extensões de \(\mathbb Z/2\) por \(\mathbb Z^2\oplus(\mathbb Z/2)^r\). A torção total permanece igual à torção do subgrupo inicial precisamente quando a classe de extensão tem projeção não nula na parte livre módulo dois. Essa é uma restrição útil imposta pela dualidade e UCT, mas ainda não identifica a classe efetivamente realizada pela variedade.


## 71. Órbitas das extensões finais (31/12/2026)

A AH.493 classifica as classes de \(\operatorname{Ext}^1(\mathbb Z/2,A)\) sob automorfismos de \(A=\mathbb Z^2\oplus(\mathbb Z/2)^r\). Há três tipos: acoplamento à parte livre, acoplamento apenas à torção e extensão cindida. A contagem é \(6,1,1\) para \(r=1\) e \(12,3,1\) para \(r=2\). A classificação descreve os grupos médios abstratos, mas ainda não determina a extensão geométrica realizada por cada quociente afim.


## 72. Ação explícita de automorfismos nas classes de extensão (31/12/2026)

A AH.494 substitui a classificação por rótulos por uma ação matricial concreta em \(\mathbb F_2^2\oplus\mathbb F_2^r\). O bloco inferior esquerdo \(C\) permite ajustar a componente de torção sempre que a projeção livre é não nula. Quando essa projeção é zero, resta a distinção entre vetor de torção nulo e não nulo. A enumeração confirma as órbitas abstratas, mas não revela qual delas é realizada geometricamente.


## 73. A rede inicial tem índice dois na rede livre total (31/12/2026)

A AH.495 coloca a extensão livre-acoplada em forma normal: a relação \(2z=e_1\) faz a rede livre inicial ter índice dois na rede livre total. A torção permanece inalterada. Esse é o formato que a inclusão geométrica terá de reproduzir se o quociente \(E^\infty_{1,1}\cong\mathbb Z/2\) sobreviver e a extensão for do tipo exigido pela dualidade.


## 74. A diferencial \(d_2\) é identificada pelo cociclo de fator (31/12/2026)

A AH.496 resolve a ressalva da AH.489. Para a seção normalizada \(s(1)=1,s(h)=g\), o único valor não nulo do cociclo de fator é \(f(h,h)=a\). O cap-produto na sequência LHS envia o gerador de \(H_3(C_2;\mathbb Z)\) à classe \([a]\in H_1(C_2;L)\), não nula de ordem dois. Logo \(d_2\) é injetiva nos três modelos e \(E^3_{3,0}=0\).

## 75. A homologia integral \(H_2\) é reconstruída (31/12/2026)

A AH.497 combina \(E^\infty_{0,2}=E^3_{0,2}\), \(E^\infty_{1,1}=\mathbb Z/2\) em M1 e zero em M2/M3 com dualidade integral e UCT. Obtém:
\[
H_2(M_1)=\mathbb Z^2\oplus(\mathbb Z/2)^2,\qquad
H_2(M_2)=H_2(M_3)=\mathbb Z^2\oplus\mathbb Z/2.
\]
Em M1, a extensão tem necessariamente acoplamento à parte livre; sua classe geométrica específica ainda não foi identificada.


## 76. A redução módulo dois detecta a torção do produto cup (31/12/2026)

A AH.498 mostra que a redução \(H^2(M_i;\mathbb Z)[2]\to H^2(M_i;\mathbb F_2)\) é injetiva. Portanto, a componente torsional do produto de dois geradores de \(H^1\) não pode desaparecer na redução. As dimensões de UCT são 6 em M1 e 4 em M2/M3. O produto módulo dois ainda precisa ser calculado; a dimensão, sozinha, não determina a componente.


## 77. Paridade das avaliações e Bockstein do produto cup (31/12/2026)

A AH.499 observa que as seis avaliações bar genuínas da AH.484 são pares em cada modelo. A redução dessas avaliações é zero, mas não se conclui que a classe global módulo dois desapareça, porque a geração de \(H_2\) por esses ciclos não foi demonstrada. Em paralelo, os quadrados integrais de \(H^1\) são nulos; pela fórmula de Cartan, \(Sq^1(\bar x\bar y)=0\). O produto não apresenta obstrução de Bockstein, mas sua componente torsional integral permanece sem identificação.


## 78. A contribuição Tor que falta aos ciclos integrais (31/12/2026)

A AH.500 esclarece por que os seis ciclos bar da AH.484 não bastam para decidir o produto módulo dois. A UCT acrescenta \(\operatorname{Tor}(H_1,\mathbb F_2)\): duas dimensões em M1 e uma em M2/M3. Essas classes não são reduções de ciclos integrais. O próximo cálculo precisa construir representantes de cadeias com fronteira duas vezes um ciclo de torção de \(H_1\), e então avaliar o cociclo cup neles.


## 79. As classes Tor são representadas por cadeias bar explícitas (31/12/2026)

A AH.501 constrói cadeias bar \(B_q\) com fronteira \(2z\), representando os geradores da contribuição UCT que faltavam. As avaliações do produto cup são \(0,3\) em M1, \(0\) em M2 e \(-24\) em M3. A paridade é \((0,1)\) em M1 e zero nos outros modelos. Portanto, a componente torsional de \(x_1\smile x_2\) é não nula em M1 e nula em M2/M3. A primeira versão do verificador continha uma asserção errada de paridade uniforme; a CI a detectou, e a conclusão documental foi corrigida.


## 80. O mapa cup de grau (1,1) está determinado (31/12/2026)

A AH.502 reúne os quadrados nulos, a anticomutatividade e a componente torsional detectada na AH.501. Para \(u=ax_1+bx_2\) e \(v=cx_1+dx_2\), o produto é \((ad-bc)x_1x_2\). A imagem é infinita cíclica nos três modelos. A diferença entre M1 e M2/M3 está no componente torsional de \(x_1x_2\): não nulo em M1 e nulo nos outros. Permanecem por calcular os produtos envolvendo graus superiores.


## 81. O produto de graus um e dois: restrições e lacunas (31/12/2026)

A AH.503 estabelece que os produtos de uma classe livre de grau um com uma classe torsional de grau dois são torsionais de grau três e têm expoente divisor de dois. Mas os grupos aditivos não determinam as matrizes da multiplicação. A investigação registra explicitamente essa lacuna: será preciso obter cociclos de grau dois e avaliar produtos em cadeias de grau três, sem deduzir coeficientes apenas por analogia.


## 82. Os produtos com \(z=x_1x_2\) anulam-se por associatividade (31/12/2026)

A AH.504 conclui \(x_1z=x_2z=0\) porque \(x_1^2=x_2^2=0\). Isso inclui a classe \(z\) com componente torsional em M1. A conclusão não deve ser extrapolada ao outro gerador livre de \(H^2\) nem aos geradores torsionais independentes.


## 83. A forma de interseção possui um vetor isotrópico primitivo (31/12/2026)

A AH.505 combina a primitividade da projeção livre de \(z=x_1x_2\) com \(z^2=0\) e dualidade de Poincaré. Em uma base integral adequada, a forma de interseção fica \(\left(\begin{smallmatrix}0&1\\1&m_i\end{smallmatrix}\right)\), de determinante \(-1\) e assinatura \((1,1)\). Ainda não sabemos se \(m_i\) é par ou ímpar; essa distinção não pode ser preenchida por conjectura.


## 84. Os três modelos admitem estrutura spin (31/12/2026)

A AH.506 constrói levantamentos explícitos da holonomia linear para Spin(4). O caráter de translações \(\lambda\), invariante por \(H_i\) e com \(\lambda(a_i)=1\), absorve o sinal \(-1\) do quadrado da elevação da involução. Assim \(w_2=0\) nos três modelos. A fórmula de Wu força as formas de interseção a serem pares; como são unimodulares, indefinidas e de posto dois, são hiperbólicas. A contagem de estruturas spin é 16 em M1 e 8 em M2/M3.


## 85. As estruturas spin formam um torsor (31/12/2026)

A AH.507 distingue dois tipos de caracteres que não devem ser confundidos. Os caracteres que parametrizam diferenças entre estruturas spin satisfazem \(\mu(a)=0\); os caracteres usados para construir um levantamento de referência satisfazem \(\lambda(a)=1\). A diferença entre dois levantamentos cai no primeiro conjunto. A enumeração confirma que \(H^1(M;\mathbb F_2)\) age livre e transitivamente sobre as estruturas spin: 16 estruturas em M1 e 8 em M2/M3. Não há uma estrutura-base canônica, e invariantes quadráticos adicionais continuam por calcular.


## 86. A operação \(Sq^1\) é controlada pela torção (31/12/2026)

A AH.508 identifica \(Sq^1\) com a redução do Bockstein integral. Seus postos em graus um e dois são 2 em M1 e 1 em M2/M3, seguindo exatamente a dimensão da 2-torção. O núcleo em grau um é a imagem das duas classes integrais de \(H^1\). O cálculo não fornece as matrizes completas de Steenrod nem o anel módulo dois.


## 87. A operação \(Sq^2\) anula-se nos três modelos (31/12/2026)

A AH.509 usa a fórmula de Wu: como os três modelos são orientáveis e spin, \(v_2=0\), então \(Sq^2\) tem avaliação nula em toda classe de grau dois. A dualidade módulo dois força a própria classe em \(H^4\) a ser zero. Nos demais graus, a instabilidade ou a dimensão quatro já anulam a operação. Isso não resolve o anel cup completo.


## 88. As relações de Adem deixam apenas \(Sq^1\) potencialmente não nula (31/12/2026)

A AH.510 combina \(Sq^2=0\) com as relações \(Sq^1Sq^1=0\) e \(Sq^1Sq^2=Sq^3\). Assim \(Sq^3=0\); as operações de índice quatro ou maior desaparecem por instabilidade e dimensão. A única operação positiva que pode continuar não nula é \(Sq^1\), já controlada em posto pelo Bockstein. Isso ainda não reconstrói o anel cup módulo dois.


## 89. O produto integral sobrevive à redução módulo dois (31/12/2026)

A AH.511 reduz as coordenadas do produto \(x_1x_2\) já determinado integralmente. A classe \(\bar x_1\bar x_2\) é não nula nos três modelos por sua coordenada livre \((1,0)\); em M1 conserva também a componente reduzida da torção integral. O cálculo não alcança os produtos com as classes de \(H^1(\mathbb F_2)\) que não possuem levantamento integral, de modo que o anel módulo dois continua incompleto.


## 90. Os quadrados detectam as classes adicionais módulo dois (31/12/2026)

A AH.512 usa a identidade \(u^2=Sq^1(u)\) em grau um. Como o núcleo de \(Sq^1\) coincide com a imagem das classes integrais, o quadrado induz uma aplicação injetiva no quociente: duas direções em M1 e uma em M2/M3. Os produtos mistos entre direções distintas ainda não são determinados, pois a polarização do quadrado em característica dois não os detecta.


## 91. O produto misto não é recuperado pelos quadrados (31/12/2026)

A AH.513 mostra que M1 possui um único produto misto independente entre as duas direções adicionais de \(H^1(\mathbb F_2)\). A polarização em característica dois elimina a informação mista dos quadrados; Cartan fornece apenas \(Sq^1(u_1u_2)=u_1^2u_2+u_1u_2^2\). Em M2 e M3 o quociente adicional tem dimensão um, sem par distinto. O valor do produto de M1 continua em aberto.


## 92. Representantes cociclo para todos os produtos de grau um (31/12/2026)

A AH.514 constrói bases explícitas de caracteres \(\Gamma_i\to\mathbb F_2\), incluindo as classes que não levantam integralmente. Cada par fornece o cociclo normalizado \(c(g,h)=\chi(g)\psi(h)\). Isso coloca todos os produtos de grau um em representantes concretos, embora a avaliação em uma base de \(H_2(F_2)\) — necessária para obter a tabela de multiplicação — permaneça pendente.


## 93. Meias-relações identificam os geradores de 2-torção (31/12/2026)

A AH.515 encontra vetores \(c\) e \(z\) com \(B_ic=2z\), dois em M1 e um em M2/M3. Eles certificam as relações de ordem dois na abelianização. A passagem para ciclos de \(H_2(M_i;\mathbb F_2)\) exige ainda realizar essas cadeias no complexo celular/bar do espaço e comparar com a UCT; por isso os produtos cup não foram avaliados nesta etapa.


## 94. As meias-relações são realizadas no complexo bar (31/12/2026)

A AH.516 transforma os certificados \(B_ic=2z\) em cadeias bar explícitas: os reladores de conjugação e do quadrado são preenchidos por 2-cadeias normalizadas, com correções para decompor translações e inversos nos geradores canônicos. A combinação tem fronteira \(2z\), logo reduz a um ciclo módulo dois da contribuição Tor. Os cociclos cup da AH.514 são avaliados nesses ciclos; ainda falta consolidar independência e geração junto aos ciclos integrais para declarar a tabela global.


## 95. As avaliações Tor produzem matrizes cup simétricas (31/12/2026)

A AH.516 registra as matrizes de avaliação de todos os pares da base de \(H^1(F_2)\) nos ciclos Tor. Elas são simétricas, conforme a comutatividade graduada em característica dois, e exibem produtos não nulos na contribuição Tor. A tabela global ainda depende de uma base completa e independente de \(H_2(F_2)\).


## 96. O emparelhamento de grau um não detecta toda a homologia (31/12/2026)

A AH.517 combina os ciclos de comutadores e Tor e calcula o posto das avaliações de todos os produtos de duas classes de grau um. Os postos são 5, 2 e 2, inferiores às dimensões 6, 4 e 4 de \(H_2(F_2)\). A limitação é estrutural: há direções que não são detectadas por produtos \(H^1\smile H^1\). A próxima busca deve produzir cociclos de grau dois ou operações adicionais, sem confundir posto de avaliação com dimensão do espaço de ciclos.


## 97. Matrizes cochain-level de Bockstein nos reladores (31/12/2026)

A AH.518 levanta os caracteres módulo dois da AH.514 para valores inteiros 0 e 1 e calcula as obstruções nos cinco reladores afins. As matrizes resultantes localizam quais relações impedem o levantamento como cociclo integral. Elas são dados do 2-esqueleto da apresentação, ainda não coordenadas globais de \(Sq^1\); a comparação celular completa permanece necessária.


## 98. O complexo bar é um modelo global (31/12/2026)

A AH.519 usa a estrutura de Bieberbach dos quocientes afins para identificar \(M_i\) com \(K(\Gamma_i,1)\). O complexo bar normalizado não é apenas um recurso algébrico local: calcula a cohomologia global e o produto cup. A lacuna remanescente é a geração de \(H_2(F_2)\) por uma família certificada de ciclos, não uma comparação entre modelos.


## 99. Duas construções independentes confirmam as avaliações Tor (31/12/2026)

A AH.520 recompõe os ciclos Tor pela construção AH.501 e recalcula todos os produtos dos caracteres AH.514. As 50 entradas coincidem com as matrizes AH.516. A verificação cruzada fortalece a confiança nos valores, mas não substitui a prova de geração de \(H_2(F_2)\).


## 31/12/2026 — AH.7.521-C15: a operação de Frobenius vista nos ciclos Tor

Depois da auditoria cruzada AH.520, a etapa AH.521 não tenta completar à força a homologia de grau dois. O foco é mais delimitado: verificar onde os quadrados das classes de grau um aparecem nos ciclos Tor que já foram construídos. As avaliações dão posto 2 no primeiro modelo e posto 1 nos outros dois, exatamente os postos globais de (Sq^1). Isso permite identificar a imagem de (Sq^1) por esses ciclos, sem confundir essa detecção com uma base de todo (H_2(M_i;mathbb F_2)). A torção de Whitehead continua uma questão distinta e não resolvida.


## 31/12/2026 — AH.7.522-C15: os produtos de grau um não bastam para separar H2

A auditoria seguinte reuniu seis ciclos de comutadores e os ciclos Tor já construídos. A matriz de avaliações dos produtos de classes de grau um teve posto 5 em M1 e posto 2 em M2 e M3. As dimensões UCT de H2 com coeficientes em F2 são 6, 4 e 4. Portanto, há uma diferença de posto que não pode ser ignorada. O resultado não aponta automaticamente quais classes faltam: mostra que as avaliações por produtos H1 cup H1 ainda não separam toda a dimensão esperada. O trabalho passa a exigir cociclos globais adicionais de grau dois e cálculo explícito do quociente entre cociclos e cobordos. A classe de Whitehead continua fora do alcance desta conclusão.


## 31/12/2026 — AH.7.523-C15: onde o pareamento cup se anula

A redução exata das matrizes de avaliação revelou quais ciclos selecionados não recebem avaliação de nenhum dos produtos testados. Em M1, isso ocorre nas linhas dos ciclos (0,2), (1,2) e (2,3); em M2 e M3, nas linhas (0,1), (0,2), (1,2), (1,3) e (2,3). O núcleo das combinações de produtos também foi calculado. A distinção metodológica é essencial: estes são fatos sobre matrizes finitas de avaliação, não ainda sobre classes globais de homologia ou cohomologia. O próximo trabalho deve construir cociclos globais de grau dois e verificar cobordos no complexo bar, sem converter a deficiência de posto em uma alegação não demonstrada.


## 31/12/2026 — AH.7.524-C15: cociclos globais de Bockstein

A passagem das avaliações finitas para o complexo bar global produziu uma fórmula explícita: levantar cada caráter binário para 0 ou 1 e medir a falha desse levantamento em ser aditivo. Dividindo essa falha por dois, obtém-se um cociclo inteiro. Sua redução módulo dois é exatamente o quadrado cup do caráter. A fórmula é global por uma identidade de cobordo, não por extrapolação de amostras. As avaliações nos ciclos Tor confirmaram a detecção de AH.521. O resultado constrói representantes concretos da imagem de Sq¹, mas deixa claro que ainda faltam classes para explicar toda a dimensão de H²(F₂). O caminho seguinte deve buscar classes não reduzíveis a Bocksteins de caracteres e a produtos de grau um.


## 31/12/2026 — AH.7.525-C15: as classes de Bockstein não são apenas fórmulas

A etapa anterior havia produzido cociclos globais; agora certificamos que as suas reduções módulo dois realmente representam classes não nulas e independentes nas direções detectadas pelos ciclos Tor explícitos. A identidade \(2b_\\chi=\\delta\\tilde\\chi\) explica a origem do caráter de 2-tor da classe integral, enquanto as avaliações não nulas impedem que a redução seja um cobordo. Os postos obtidos são 2, 1 e 1 para M1, M2 e M3. Ainda não sabemos se essas classes completam o grupo de cohomologia: as direções restantes exigem representantes próprios, vindos da filtragem de Cartan–Leray. A investigação mantém, assim, separadas a existência de classes e a prova de que elas formam uma base.


## 31/12/2026 — AH.7.526-C15: a parte que falta em H²

A comparação com a UCT cohomológica tornou a lacuna dimensional transparente. As classes de Bockstein já detectadas ocupam toda a parcela Ext: duas dimensões em M1 e uma em cada M2 e M3. O restante de H² tem dimensões quatro, três e três e corresponde à parcela Hom(H₂ integral, F₂). Assim, a próxima busca não deve insistir em obter mais classes da mesma origem: precisa produzir cociclos que detectem funcionais sobre a homologia integral. A contabilidade está fechada; a construção explícita desses representantes ainda não.


## 31/12/2026 — AH.7.527-C15: medir o alcance dos produtos cup

Em vez de declarar que os produtos de caracteres resolvem a parte restante de H², a etapa mede exatamente o que essa família consegue detectar nos ciclos bar já construídos. O resultado deve ser lido como um limite inferior do espaço de funcionais observado, condicionado ao conjunto de ciclos e caracteres usado. Para avançar, será necessário ampliar a família de cociclos e fechar a questão da suficiência dos ciclos. O objetivo é transformar a dimensão UCT em representantes verificáveis, sem confundir posto de uma matriz parcial com uma prova de geração.


## 31/12/2026 — AH.7.528-C15: delimitar antes de ampliar

A auditoria confirmou a identidade de cociclo dos produtos de caracteres e reproduziu os postos anteriores. O cuidado decisivo foi não interpretar a diferença para as dimensões UCT como prova de classes faltantes: os ciclos e a família de cociclos ainda são restritos. O próximo movimento será trabalhar diretamente com a apresentação do grupo e os levantamentos centrais das relações, exigindo consistência global antes de chamar qualquer solução de classe de cohomologia.


## 31/12/2026 — AH.7.529-C15: levantamentos centrais de classe dois

A investigação passou da busca genérica por novos cociclos a um modelo explícito de levantamento central. As condições de conjugação dupla e invariância dos comutadores produziram sistemas lineares de postos 3, 4 e 4. O espaço bruto de parâmetros tem dimensões 8, 7 e 7, mas ainda não é cohomologia: mudanças na escolha dos levantamentos podem identificar parâmetros distintos, e outras relações precisam ser verificadas. A etapa seguinte será calcular esse quociente antes de interpretar os parâmetros como classes.


## 31/12/2026 — AH.7.530-C15: equivalência de levantamentos

A escolha dos geradores levantados não é única. A ação das mudanças \(t_i\mapsto z^{u_i}t_i\) foi calculada sobre os parâmetros de classe dois e mostrou postos 1, 2 e 2 nos modelos M1, M2 e M3. Ao quocientar os espaços lineares de soluções de AH.529, restam dimensões 7, 5 e 5. São dimensões de um modelo de apresentação ainda incompleto, não de cohomologia. O trabalho seguinte deve testar as relações restantes e produzir cociclos globais antes de qualquer interpretação cohomológica.


## 31/12/2026 — AH.7.531-C15: auditoria integral das relações

A enumeração exaustiva das 2.048 escolhas binárias por modelo introduziu a lei de grupo de classe dois e verificou diretamente as relações de conjugação, os comutadores e a compatibilidade de \(s\) com seu quadrado. Sobreviveram 16 tuplas em M1 e 8 em cada um de M2 e M3. A etapa não converte essas tuplas em classes de cohomologia: ainda será necessário quocientar por equivalência e construir cociclos bar globais.


## 31/12/2026 — AH.7.532-C15: órbitas de equivalência

As apresentações que sobreviveram à auditoria AH.531 foram agrupadas sob todas as mudanças dos levantamentos das translações. Restam oito órbitas em M1 e duas em cada um de M2 e M3. A partição foi verificada exatamente. O resultado é uma classificação dentro da ação de equivalência implementada, não uma classificação cohomológica geral. O próximo passo é construir cociclos bar para representantes das órbitas.


## 31/12/2026 — AH.7.533-C15: correção algébrica

A revisão da lei de grupo revelou que o termo bilinear anterior anulava todos os comutadores por uma condição de índice impossível. Corrigida a convenção, a auditoria direta também mostrou que a equação linear anterior omitia termos cruzados ao aplicar a ação duas vezes. O novo sistema afim foi derivado das relações completas e conferido exaustivamente: 128 soluções em M1 e 64 em M2 e M3. As órbitas recalculadas são 64, 16 e 16. As contagens antigas ficam substituídas. A investigação continua no âmbito do ansatz, sem conclusão sobre a classe de Whitehead.


## 31/12/2026 — AH.7.534-C15: representantes e estabilizadores

A partição corrigida das apresentações foi explicitada por representantes lexicográficos. A identidade órbita-estabilizador foi confirmada em todos os modelos: 64 representantes em M1, 16 em M2 e 16 em M3. A etapa organiza o espaço de parâmetros, mas não identifica ainda classes cohomológicas. O próximo objetivo é construir cociclos bar globais para esses representantes.


## 31/12/2026 — das órbitas de levantamento à cohomologia das extensões centrais

A sequência AH.562–566 ilustra uma mudança importante de nível lógico. Primeiro, uma correção do termo central de ordenação restabeleceu o transporte entre M2 e M3. Em seguida, a base integral saturada de M3 permitiu recomputar estabilizadores e órbitas sem depender do sub-reticulado antigo. A AH.564 confirmou por CI as contagens no ansatz finito, e AH.565 identificou os núcleos da ação de mudança de levantamento: dimensão três em M1 e dimensão dois em M2/M3.

O passo conceitual decisivo veio na AH.566. A partir da apresentação dos grupos de Bieberbach \(\Gamma_i\), mostrou-se que qualquer extensão central por \(C_2\) fornece os onze parâmetros \((c,b,q)\); reciprocamente, as relações auditadas permitem construir o grupo de extensão com forma normal. A equivalência de extensões corresponde exatamente às mudanças de levantamento dos geradores. Assim, as órbitas não são apenas uma classificação interna do ansatz: são as classes de \(H^2(\Gamma_i;\mathbb F_2)\) para extensões centrais por \(C_2\) com ação trivial.

A concordância independente é precisa: \(H^2\) tem dimensões 6, 4 e 4, produzindo 64, 16 e 16 classes, exatamente os números das órbitas. A conclusão amplia o que se sabe sobre as extensões por \(C_2\), mas não resolve a torção de Whitehead em \(C_{15}\), nem classifica extensões com outros núcleos. A distinção entre esses problemas deve permanecer explícita nas exposições futuras.


## 31/12/2026 — coordenadas explícitas para as classes de extensão

A AH.567 levou a classificação cohomológica da AH.566 a uma forma computável por coordenadas. As relações completas reduzem o espaço de onze parâmetros a subespaços lineares de dimensões 7, 6 e 6. As mudanças de levantamento ocupam subespaços de dimensões 1, 2 e 2; os quocientes têm dimensões 6, 4 e 4. Uma base explícita foi escolhida em cada caso, e a CI confirmou tanto as equações exatas quanto a independência dos representantes.

Essa escolha de bases não é canônica. O próximo trabalho deve compará-las com a sequência dos coeficientes universais, os Bocksteins e os geradores de cohomologia obtidos por modelos bar. Essa identificação permitirá traduzir os parâmetros de extensão para os invariantes cohomológicos já estudados, sem confundir essa classificação por \(C_2\) com a torção de Whitehead, que permanece em aberto.


## 01/01/2027 — pareamento global, correção da norma e leitura cohomológica das extensões

A AH.568 aproximou dois cálculos que até então estavam em trilhas separadas: as extensões centrais por \(C_2\), classificadas por \(H^2(\Gamma_i;\mathbb F_2)\), e os cociclos e ciclos bar construídos para estudar os produtos cup. As cadeias de comutadores e de Tor precisavam ser completadas por ciclos mistos associados ao reticulado fixo da holonomia. O pareamento com a base de extensões passou a ter posto total 6, 4 e 4, exatamente as dimensões de \(H^2\) nos três modelos. Isso fornece, dentro do modelo bar global, a geração homológica que faltava.

O confronto também revelou uma correção aritmética anterior. No alvo \(H^2(C_2;M)\), a rede de normas é \((1+H^T)M\), com \(M\) o módulo inteiro completo; restringir a norma ao subreticulado invariante produz um denominador pequeno demais. Corrigida essa rede, as projeções livres do produto \(x_1\smile x_2\) passam a ser \((1,6)\), \((-2,6)\), \((2,-6)\). O produto reduzido módulo dois é não nulo apenas em M1, onde corresponde a \([b_3]+[b_1]\); em M2 e M3 a redução é zero.

As classes \(Sq^1\) das classes adicionais de \(H^1(\mathbb F_2)\) aparecem como \([b_0],[b_1]\) em M1 e \([b_3]\) em M2/M3. Elas representam as reduções dos Bocksteins integrais de grau um e identificam explicitamente as contribuições torsionais de \(H^2(\mathbb Z)\). A distinção entre esse Bockstein e o mapa de grau dois para \(H^3(\mathbb Z)\) permanece essencial. A torção de Whitehead em \(C_{15}\) não é resolvida por estes cálculos.


## 01/01/2027 — fechamento da multiplicação de grau um módulo dois

A AH.569 resolveu o último produto que a etapa AH.568 havia deixado em aberto: o produto das duas classes adicionais \(u_1,u_2\) em M1. O cálculo dá \(u_1u_2=[c_{01}]\), uma classe não nula da base explícita de \(H^2(M_1;\mathbb F_2)\). Ao mesmo tempo, o pareamento completo permite escrever todas as entradas das tabelas de multiplicação de grau (1,1), incluindo os produtos entre classes integrais reduzidas e classes adicionais.

O posto da imagem cup é 6 em M1, portanto todo \(H^2(M_1;\mathbb F_2)\) é gerado por produtos de classes de grau um. Em M2 e M3, a imagem tem dimensão 2 e é gerada por \([b_3]\) e \([c_{03}]\). Assim, a multiplicação em grau (1,1) está fechada para as bases escolhidas. A ressalva de AH.513 continua conceitualmente correta: não se obtém automaticamente um produto canônico no quociente por classes integrais; o resultado é uma tabela completa para representantes complementares fixados.


## 01/01/2027 — a tabela cup completa e a última direção de M1

Depois de completar o pareamento bar, a AH.569 calculou o produto das duas classes adicionais \(u_1,u_2\) em M1. O resultado \(u_1u_2=[c_{01}]\) é não nulo e fornece a sexta direção independente da imagem cup. A tabela completa de \(H^1(\mathbb F_2)\otimes H^1(\mathbb F_2)\to H^2(\mathbb F_2)\) foi então registrada para as bases escolhidas nos três modelos.

A imagem do produto cup tem dimensão 6 em M1, cobrindo todo \(H^2(M_1;\mathbb F_2)\), e dimensão 2 em M2/M3. O resultado fecha a multiplicação em grau (1,1), mas não torna canônico o produto no quociente das classes adicionais: a tabela depende dos representantes complementares fixados. Permanecem em aberto os produtos de graus superiores e a torção de Whitehead.


## 01/01/2027 — forma de interseção hiperbólica

A AH.570 retomou a normalização de AH.505 e a estrutura spin de AH.506. O mapa de Wu força a auto-interseção de toda classe de grau dois a ser par. Como a base \((\bar z,w)\) já tinha \(\bar z^2=0\) e \(\bar z\cdot w=1\), a diagonal restante \(m=w^2\) é par. Uma mudança integral \(w'=w-(m/2)\bar z\) zera essa diagonal sem alterar o pareamento cruzado. Assim, a forma livre de interseção dos três modelos é a forma hiperbólica \(U\), par, unimodular e de assinatura \((1,1)\). Os pareamentos de ligação torsionais continuam fora deste resultado.


## 01/01/2027 — tipo abstrato do pareamento de ligação torsional

Depois de normalizar a forma livre de interseção como hiperbólica, a AH.571 isolou a parte torsional. A dualidade de Poincaré fornece um pareamento perfeito entre \(\operatorname{Tor}H^2\) e \(\operatorname{Tor}H^3\). Como ambos os grupos são elementares de expoente dois, o pareamento toma apenas os valores zero e meio e, após escolher bases duais, tem matriz identidade. Os postos são dois em M1 e um em M2/M3.

As reduções dos geradores torsionais de \(H^2\) já estão identificadas por Bockstein em AH.568. O que ainda falta é construir explicitamente os representantes da base dual em \(H^3\), de modo a obter a matriz em bases geométricas fixadas. Esse pareamento de ligação é um objeto de topologia da variedade e não deve ser confundido com a torção de Whitehead de \(C_{15}\).


## 01/01/2027 — Bockstein explícito em grau três

A AH.572 transforma a identificação abstrata da torção de \(H^3\) em fórmulas concretas de cocadeias. Cada extensão central módulo dois já construída em AH.567 fornece um cociclo \(f\); levantando seus valores de zero e um aos inteiros, o cobordo deixa de ser zero por uma quantidade sempre par. Dividir esse cobordo por dois produz um cociclo integral de grau três, exatamente o representante do Bockstein.

Isso gera uma coleção de seis fórmulas em M1 e quatro em M2/M3. A etapa ainda não afirma que todas representam classes não nulas ou independentes: para selecionar as combinações que geram a torção de \(H^3\), será necessário avaliá-las em ciclos integrais de grau três. A distinção entre ter cociclos explícitos e ter uma base cohomológica está mantida.


## 01/01/2027 — O que a UCT já determina sobre o Bockstein

A AH.573 separa duas perguntas que não devem ser confundidas. A primeira é dimensional: quantas direções da cohomologia módulo dois sobrevivem ao Bockstein? A sequência exata responde sem ambiguidade: o núcleo tem dimensões 4, 3 e 3; a imagem, 2, 1 e 1. A segunda é coordenada: quais combinações concretas dos cociclos da base AH.567 realizam essas direções? Essa segunda pergunta ainda exige cálculo em nível de cadeias. O resultado dimensional orienta a busca, mas não a encerra.


## 01/01/2027 — O Bockstein visto por \(Sq^1\)

A etapa AH.574 oferece uma mudança de linguagem sem mudar o conteúdo: para localizar o núcleo do Bockstein integral, basta localizar o núcleo de \(Sq^1\), porque a redução do Bockstein é exatamente essa operação e a torção integral de grau três tem apenas ordem dois. Ainda não sabemos as coordenadas da matriz de \(Sq^1\) na base escolhida. A pesquisa ganhou uma equivalência precisa, não uma base que ainda não foi calculada.


## 01/01/2027 — O tamanho do núcleo não é sua descrição

AH.575 fecha uma questão dimensional: o núcleo de \(Sq^1\) tem dimensão quatro em M1 e três em M2/M3. Mas conhecer o tamanho de um espaço não é conhecer seus vetores. Ainda não identificamos quais combinações dos geradores AH.567 pertencem ao núcleo. A etapa seguinte precisa de um modelo de cocadeias com comparação rigorosa ao complexo bar, não de uma matriz arbitrária ajustada para reproduzir os postos.
