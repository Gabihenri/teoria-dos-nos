# Diário — descoberta bibliográfica e nova prioridade na conjectura de Jones

**Data:** 17/12/2026  
**Projeto:** Teoria dos Nós

Durante a busca por nós com Jones trivial, foi localizado o preprint de Avishy Carmi e Eliahu Cohen, “On trivial Jones--Vassiliev polynomials”, arXiv:2606.22410, submetido em 21/06/2026.

O resumo anuncia uma prova de que todo nó não trivial possui algum coeficiente Jones–Vassiliev não nulo em ordem limitada por três vezes o número de cruzamentos, o que implicaria que o polinômio de Jones detecta o nó trivial.

Este anúncio é potencialmente decisivo para o nosso roteiro. Porém, **não homologamos a prova**: o documento está tratado como preprint, e a leitura integral de 54 páginas de texto principal e 7 páginas de lemas auxiliares ainda precisa ser realizada. O resumo e páginas de indexação não bastam para certificar um teorema.

## Consequência para a agenda

Suspender a busca especulativa por nós não triviais com Jones igual a 1. A próxima etapa é auditoria matemática linha a linha da expansão Jones–Vassiliev, da *clasping twist machine*, dos lemas de propagação e do argumento topológico de suavizações.

## Distinções preservadas

- Nós clássicos em (S^3): questão de detecção do unknot.
- Links com múltiplas componentes: há exemplos de falha de detecção do unlink.
- Nós virtuais: há exemplos com Jones trivial; não são contraexemplos no problema clássico.
- Família de Landvoy: Alexander trivial, Jones não trivial; não é contraexemplo.

## Fontes consultadas

- Carmi–Cohen, arXiv:2606.22410 (2026).
- Dasbach–Hougardy (1997), limite inferior de 18 cruzamentos para eventual contraexemplo.
- Bigelow (2002), abordagem via tranças de quatro fios.
- Korzun–Lanina–Sleptsov (2025/2026), estudo de tranças fechadas de quatro fios.

Estado: descoberta bibliográfica registrada; prova ainda não auditada.


## 17/12/2026 — Segunda verificação independente: certificado de bracket de G2

Implementado um verificador exato dos três códigos PD de sete cruzamentos fornecidos pela auditoria externa. O código percorre os 128 estados de suavização, sem bibliotecas externas.

Resultados:
- PD inicial: span 20;
- endpoint alegado com clasps fixos: span 4;
- endpoint efetivamente desenhado na figura, segundo a transcrição auditada: span 20 e bracket igual a (A^6) vezes o inicial.

CI `50135355763`: sucesso, enumeração dos 128 estados e quatro testes unitários aprovados.

**Interpretação:** se os três códigos PD foram transcritos fielmente das figuras do preprint, o endpoint alegado em G2 não pode ser obtido por isotopia relativa à fronteira, pois o span do bracket difere. A figura final transcrita parece corresponder a outra transformação, que altera os quatro clasp crossings; seu bracket é compatível com fator monomial.

**Limite:** nossa reprodução independente começa nos códigos PD já transcritos. Ainda não fizemos leitura independente dos portos nas figuras do PDF. A conclusão geométrica fica condicional a essa entrada. Não é contraexemplo à conjectura de Jones nem prova de que o teorema principal seja falso.

Próximo passo: obter as figuras originais em resolução suficiente e conferir cada porto, ordem cíclica, cruzamento e orientação diretamente. Até isso ser feito, registrar G2 como falha condicional fortemente sustentada, não como refutação final.


## 17/12/2026 — Leitura direta da figura G2 e correção do teto residual

Obtido e consultado o PDF integral de Carmi–Cohen (62 páginas). A p. 45 impressa confirma: em cada extremidade, um R3 desliza o cruzamento residual sobre o fio do seed e um R1 o remove; depois de reduzir L para L−2, insere-se um par R2 de sinais (s,−s), restaurando L com um único sinal oposto. A p. 46 mostra L=3. Não foi identificada contradição interna nesta sequência textual. A objeção anterior baseada em PDs não derivados independentemente não refuta G2.

Corrigida também a comparação de graus: o host para (B_{host}=3n+\ell-1) é o diagrama após suavizar o seed. A máquina tem \hat B = Bhost+11 e Lemma 5.8 inicializa residual apenas para (r>Bhost+13). Theorem 5.10 ainda exige vanishing do host até esse nível e (L>Bhost+13). Assim, 22 não é um teto universal; a comparação anterior com grau 51 não está estabelecida sem reconstruir o host e verificar as hipóteses. A objeção residual continua em aberto.

Documento técnico: `fundamentals/leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md`.


## Errata — Bhost conta o seed crossing (17/12/2026)

Corrigida a interpretação registrada anteriormente. A seção 5.1.1 do PDF define (B_{host}) para o pre-planting host shadow **com o seed crossing ainda contado**. Portanto, para o trevo mínimo (n=3, ℓ=1), (B_{host}=9), (widehat B=20), e o Lema 5.8 implica vanishing residual para (r>22). A objeção externa de grau 51 em L=23 não pode ser descartada por reduzir n em um: isso foi erro nosso.

A hipótese de vanishing do host no Theorem 5.10 é posterior e não é necessária para a objeção ao Lema 5.8. O que ainda exige confirmação independente é a identificação geométrica da recorrência residual com o vértice all-positive do cubo residual da máquina no host do trevo.

A revisão externa também apresenta uma objeção específica a G2: a figura final aparentemente altera os quatro sinais de clasp e reverte a orientação do componente fechado. Nosso cálculo PD confirma apenas os polinômios dos códigos transcritos pela auditoria, não a transcrição em si. G2 segue sob conferência independente.


## Evidência externa específica sobre G2 — discrepância entre texto e figura

A auditoria externa de Barnett (31/10/2026) afirma que a figura L=3 termina com os quatro clasp crossings invertidos e a orientação do componente fechado revertida, contrariando a leitura de endpoint com clasps fixos no texto. Ela fornece PDs de três configurações e brackets com spans 20, 4 e 20; o último é (A^6) vezes o inicial. Nosso script reproduz as somas de estados para esses PDs, mas não repetimos independentemente a leitura dos portos nas figuras. Logo, a evidência é forte e específica, porém ainda depende da transcrição externa.

Não validar G2 apenas com base na plausibilidade da sequência textual R3/R1/R2. A pergunta é se a figura representa o mesmo tangle orientado e os mesmos quatro sinais de clasp. A conclusão permanece condicional até reconstrução visual própria.


## 17/12/2026 — Demonstração algébrica geral do grau residual

Foi formalizada uma prova por indução da expansão (x^n=A_n(p)+xB_n(p)) na base (mathbb Z[p]{1,x}), usando (x^2=px+1). A recorrência (A_{n+1}=B_n), (B_{n+1}=A_n+pB_n) implica que (B_n) é mónico de grau (n-1) e (A_n) tem grau (n-2) para n≥2.

Na expressão fechada da família residual com L=2m+1, o único termo de maior expoente é (-x^{4m+8}=-x^{2L+6}); todos os demais têm expoente ≤2L+4 no primeiro bloco e ≤2L+2 no bloco de correção. Portanto
[
\deg_p V_L=2L+5,\qquad b_{2L+5}=-1.
]
Para L=23, grau 51. Isso prova a lei geral **condicionada à recorrência**; não prova a identificação geométrica com o cubo residual do artigo.

A suíte foi ampliada para todos os L ímpares de 1 a 101, verificando grau e coeficiente líder. Arquivo da demonstração: `fundamentals/demonstracao-grau-geral-familia-residual-carmi-cohen-2026-12-17.md`. Commits: prova `b9412efd2fefbaa5726fa9f31db5a5887c715e0f`; teste `a59576097e6e1314338a8d82d6066736ad29c200`. No momento da consulta, ainda não havia workflow run nem status check reportado para o commit de teste; não declarar CI aprovada.


## 17/12/2026 — Decomposição da recorrência residual via skein

Foi explicitado o passo local da recorrência fornecido pela revisão externa: (V_1=x^2+x^6-x^8), smoothing fixo (H=-x-x^5), e relação (x^{-2}V_+-x^2V_-=pV_0). Portanto (V_+=x^4V_-+x^2pV_0). Se a troca do crossing marcado cancela por RII até (K_{L-2}), então (V_L=x^4V_{L-2}+C(x)), com
[
x^2pH=x^2(x-x^{-1})(-x-x^5)=x^2-x^4+x^6-x^8.
]
A identidade foi incluída no script e teste unitário. A redução RII do diagrama trocado ainda não foi reconstruída independentemente; a auditoria externa alerta que a família depende de seed anti-paralelo marcado e não pode ser substituída por crossing arbitrário do braid usual.


## CI da verificação skein + grau residual

Após corrigir o literal de quebra de linha que causou uma falha sintática na primeira execução, a execução seguinte terminou com sucesso: workflow `50136822362`, job `154598493169`. Passaram tanto a execução do verificador como os testes unitários, incluindo a identidade exata (x^2pH=C(x)) e a lei do grau para todos os L ímpares de 1 a 101. A CI certifica a aritmética implementada, não a identificação geométrica do diagrama residual.


## 17/12/2026 — Segunda família residual: twists sobre um anchor unknot

Foi adicionada ao verificador a família distinta (R_m), descrita na auditoria externa: o crossing de unknotting do diagrama de trevo é trocado, produzindo um diagrama do unknot; no crossing marcado inserem-se m twists completos positivos. Com smoothing orientado (H=-x-x^5), a relação skein dá
[
R_0=1,qquad R_{m+1}=x^4R_m+C,quad C=x^2-x^4+x^6-x^8.
]
A solução é (R_m=1+Dsum_{j=0}^{m-1}x^{4j}), com (D=x^2+x^6-x^8-1). Para m≥1, o termo líder único é (-x^{4m+4}), portanto (deg_pR_m=4m+3) e (b_{4m+3}=-1). Isso mostra que o anchor (R_0=1), sozinho, não dá teto uniforme para essa família de smoothings.

O verificador e testes foram ampliados para m=1,…,50. A primeira execução da CI falhou por erro de sintaxe na importação de teste; a importação foi corrigida em `a65be397e7d4c15ee3bce4c41dc49d13f27bafc4`. Em seguida, o script principal foi atualizado para verificar m=1,…,50 (`e93d2f8d15a16fce88857c37970c8ca83869193f`). **Ainda não há execução de CI reportada para esses commits**, portanto não marcar como homologado.

A família (R_m) é distinta da família (K_L) de trevo residual já estudada. Ambas são descritas pela mesma correção skein C, mas partem de âncoras e diagramas marcados diferentes. A geometria do crossing de unknotting e do seed anti-paralelo permanece baseada na descrição externa e requer reconstrução visual própria.


## CI final da família anchor-unknot

Após corrigir a importação de teste, o workflow `50137275919`, job `154600080331`, concluiu com sucesso. O script principal e a suíte unitária passaram, incluindo o grau (4m+3) e coeficiente líder −1 para (m=1,ldots,50), além da família residual anterior. A CI valida as identidades algébricas codificadas; não verifica a leitura do diagrama anti-paralelo nem a isotopia local do crossing marcado.


## 17/12/2026 — Critério necessário e suficiente para o canal de smoothing

Generalizada a recorrência de twists sobre um anchor com (V_0=1). Para smoothing orientado (H(x)), defina (C_H=x^2pH), (D_H=x^4-1+C_H). Então
[
R_m=x^{4m}+C_Hsum_{j=0}^{m-1}x^{4j}
=1+D_Hsum_{j=0}^{m-1}x^{4j}.
]
Provou-se que a família tem grau p uniformemente limitado se, e somente se, (D_H=0), equivalente a (H=-(x+x^{-1})), o Jones polynomial do unlink de duas componentes. Se (D_H\ne0), o termo líder de (D_Hx^{4(m-1)}) é único e seu expoente cresce quatro unidades por twist completo; portanto o grau p não é limitado.

Para o smoothing específico (H=-x-x^5), (D_H=x^2+x^6-x^8-1\ne0), recuperando o crescimento (4m+3). O verificador agora aceita canal de smoothing genérico e inclui teste para o caso do unlink, no qual (R_m=1) para m=0,…,50. Isso fecha a classificação algébrica do mecanismo, não a identificação geométrica do diagrama marcado.

A fonte externa de auditoria explicita o mesmo critério e também a identidade de dois clasps (V_{-+}+V_{+-}=x^{-4}V_{++}+x^4V_{--}-p^2V_{00}). Esta última mostra que quatro estados clasped com graus uniformemente limitados não podem recuperar uma família residual de grau não limitado com coeficientes fixos. Mantemos essa observação como resultado da auditoria externa até reproduzir independentemente os diagramas e as hipóteses geométricas. Fonte: Caleb Barnett, revisão de dependências de 03/11/2026.


## 17/12/2026 — CI do critério de smoothing e releitura independente de G2/G4

A execução 50137730192, job 154601683997, terminou com conclusão **success**. O log confirma a execução do verificador algébrico e sete testes unitários aprovados, incluindo o caso H=-(x+x^-1), para o qual a recorrência do anchor unknot permanece R_m=1. A CI certifica o cálculo algébrico, não a realização geométrica.

Foi reaberto o PDF original arXiv:2606.22410v1 e inspecionadas as páginas impressas 45–47. G2, p.45, realmente descreve R3/R1 em cada extremidade e inserção de R2; p.46 mostra a sequência ilustrativa para L=3; p.47 apresenta G3/G4 e G5–G6. A leitura própria confirma o conteúdo textual e a existência das figuras, mas não reconstrói ainda os portos cíclicos e a orientação em cada frame. Assim, a alegação externa de mudança dos quatro clasp signs ainda não foi reproduzida independentemente. G4/C4 também permanece sem transcrição própria de portos. O registro detalhado está em fundamentals/leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md, seção 8.

Referências primárias: PDF arXiv:2606.22410v1, pp. 45–47. Referência de auditoria externa: Caleb Barnett, revisão de G2 de 31/10/2026. Nenhum resultado desta etapa é contraexemplo à conjectura de detecção do unknot.


## 17/12/2026 — Auditoria estrutural de G7/G8 e do Lema 6.7

A leitura da p. 48 impressa e das fórmulas das pp. 48–49 permite explicitar as dependências do smoothing proxy. Em um twist de comprimento ímpar L, a suavização de um crossing residual, combinada com a identidade local anti-paralela (Lemma 6.6), torna o crossing adjacente nugatório; remoções R1 sucessivas eliminam os L−1 crossings restantes. A paridade L−1 par preserva a conectividade local do seed smoothing. G5–G6 fornecem o crossing efetivo por cancelamentos RII fixos; G8 garante que operações em discos disjuntos com suporte interior comutam.

A dedução formal do Lema 6.7 é coerente se esses cancelamentos RII e isotopias relativas à fronteira forem válidos nos diagramas desenhados. Não identificamos contradição algébrica em G7/G8, mas não homologamos sua geometria: falta transcrição independente dos portos orientados e da correspondência de pares RII em G5–G7. Documento técnico: seção 9 de fundamentals/leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md.


## 17/12/2026 — Auditoria de dependências de Proposition 5.12

Reorganizada a auditoria das condições (C1)–(C4) e realizações geométricas (G0)–(G8). A releitura das pp. 38–48 separa: G0/G3 (anti-paralelismo), G1 (contas do teto), G2 (colapso excepcional), G4 (recuperação do twist), G5–G6 (face de crossing efetivo), G7 (smoothing proxy) e G8 (localidade de duas máquinas).

Conferida a definição de B_host na p. 24: o teto usa a sombra pré-plantio com o seed crossing contado, embora a máquina seja plantada depois de suavizá-lo. As estimativas n_I≤n−1+2, ℓ_I≤ℓ+2 e n_aux≤n−1+4, ℓ_aux≤ℓ+3 explicam, respectivamente, os overheads +5 e +12; logo r>B_host+11 é suficiente para r+1>B_aux. Não há contradição aritmética nessa convenção.

Formalizada a dependência de G7 no Lema 6.6: a identidade de smoothing-slide em pares anti-paralelos transporta o smoothing ao longo do twist; a paridade ímpar preserva a conectividade das quatro pontas. A dedução é coerente sob a hipótese geométrica de anti-paralelismo, mas a transcrição de portos e orientações das figuras ainda não foi feita de modo independente.

Foi criado protocolo de transcrição portuária para G2/G4/G5–G7, com rótulos de portos, pareamento de arcos, setas, over/under, sinais, pares RII, strands de R3 e kinks R1. Bracket desigual em fechamento comum pode refutar isotopia relativa à fronteira; igualdade não a prova. Não reutilizar PD externo como se fosse reconstrução própria.

Documento técnico: fundamentals/leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md, seção 10. Resultado: nenhuma falha algébrica nova identificada; pendência principal é a transcrição independente de G2/G4.


## 17/12/2026 — Inspeção direta das figuras G2 e G4–G6; correção de B_host

Inspecionadas visualmente as páginas impressas 45–47 do PDF original arXiv:2606.22410v1. G2 p.45 mostra R3 seguido de R1 em cada extremidade e posterior inserção de R2; p.46 ilustra o caso L=3. G4 p.47 mostra a suavização dos dois crossings não primados e a recuperação de um twist anti-paralelo ordinário. G5–G6 descrevem o pareamento RII fixo, com um crossing efetivo sobrevivente em cada estado Z+ e Z−. Os desenhos são compatíveis com a narrativa, mas ainda não foi produzida transcrição independente de portos, orientação e over/under; nenhum PD novo nem novo bracket foi calculado.

**Correção contábil importante:** a definição da p.24 (Remark 5.7) usa a sombra host pré-plantio, com seed crossing contado: (B_{host}=3n+\ell-1). O seed é suavizado somente depois, para plantar a máquina, com (n_0=n-1), (\ell_0\leq\ell+1). Portanto, para o diagrama minimal do trevo (n=3, ℓ=1), (B_{host}=9) na definição. A frase anterior na seção 3 do documento técnico que atribuía (B_{host}) ao host já suavizado está retirada. A seção 11 do documento técnico contém a correção completa e a contabilidade do teto ambiental. Esta correção não decide sozinha a objeção externa de grau residual, que ainda requer identificação da mesma máquina e checagem das hipóteses do lema.

Fontes primárias consultadas: PDF original, p.24 (definição do host cap), pp.45–47 (G2/G4–G6). Estado: evidência visual parcial confirmada; validação geométrica completa permanece aberta.


## 17/12/2026 — Reconstrução lógica refinada de G2 e G4–G6

A inspeção ampliada das pp.45–47, confrontada com o texto da Proposition 5.12 (pp.38–39) e sua prova (pp.44–47), permitiu decompor os blocos geométricos em subpassos verificáveis.

**G2:** para o estado extremo com todos os sinais iguais a s, os crossings extremos zL,zR são distintos porque L≥3. O desenho indica R3 seguido de R1 em cada ponta, deixando L−2 crossings de sinal s; a inserção de um par R2 (s,−s) restaura L crossings, agora com L−1 sinais s e um sinal −s, portanto um estado não extremo. A contabilidade combinatória está clara. Falta provar por portos que os R3 são isotopias relativas à fronteira, que cada arco removido é um kink e que o par R2 é geometricamente cancelável com as orientações indicadas.

**G4:** a suavização y0=0,yL+1=0 é desenhada como recuperação de um twist anti-paralelo ordinário entre os fios externos. A figura confirma a conectividade pretendida, mas não apresenta uma enumeração dos quatro portos que prove a equivalência relativa à fronteira. Estado: visualmente compatível, não homologado.

**G5–G6:** formalizadas as condições necessárias para o pareamento fixo RII: sinais opostos em cada par, geometria local de dois arcos apropriada, mesmo pareamento nos estados Z+ e Z−, exatamente um crossing sobrevivente, e diagramas reduzidos diferindo apenas pelo sinal desse crossing. Só então se obtém uma face genuína de um crossing. A figura sugere o mecanismo, mas ainda não há tabela cruzamento-a-cruzamento dos pares.

A ordem de dependência correta para a conclusão é G4 → G5/G6 → G7 → Lema 6.7; o smoothing-slide não substitui a validação dos portos nem dos cancelamentos RII. Nenhum novo bracket foi calculado, pois ainda não existe transcrição independente confiável. Nenhuma refutação do teorema de detecção do unknot foi obtida.

Documento técnico: seção 12 de fundamentals/leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md. Fonte primária: arXiv:2606.22410v1, Proposition 5.12 e pp.44–47.


## 17/12/2026 — Certificado combinatório mínimo para G4–G6

Foi definido um formato explícito para certificar os cancelamentos RII da máquina residual, sem preencher por inferência os dados que ainda não foram transcritos das figuras.

O certificado exige tangle orientado com quatro portos fixos, ordem cíclica dos semiarcos em cada crossing, ramo over/under, sinal orientado, segmentos de arco e bigons vazios. Um par só é RII quando envolve os mesmos dois ramos, delimita bigon vazio, mantém o mesmo ramo over nos dois crossings, tem sinais opostos e pode ser removido sem alterar a fronteira orientada.

Para comparar Z+ e Z−, os pares devem ter identificadores estáveis e uma bijeção que preserve os ramos. Após os cancelamentos, deve restar exatamente um crossing em cada estado; G6 exige que o restante do tangle seja idêntico relativamente à fronteira e que o crossing sobrevivente seja o seed crossing, com sinal invertido entre os estados.

Foi incluída tabela de transcrição com campos ainda desconhecidos marcados explicitamente como “?”. Nenhum crossing foi inventado e nenhum PD externo foi reutilizado. A regra de decisão suspende a homologação se a figura não determinar portos, orientação, over/under ou bigon vazio.

Documento técnico: seção 13 de fundamentals/leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md. Resultado: protocolo verificável definido; G4–G6 continuam não homologados até preenchimento independente da tabela.


## 17/12/2026 — Verificador de consistência RII orientado

Foi implementado um verificador de consistência interna para certificados de cancelamento RII em diagramas orientados, com quatro testes unitários e workflow dedicado.

O programa confere sinais opostos, dois ramos distintos, overstrand declarado, bigon vazio declarado, preservação da fronteira, pareamento idêntico entre Z+ e Z−, crossing residual comum e inversão do seu sinal. Os testes cobrem o caso consistente e três falhas: bigon não certificado, pareamento divergente e assinatura de fronteira incompatível.

Limite explícito: o verificador não reconstrói geometria planar nem valida por conta própria as declarações de bigon, over/under e orientação. Ele só testa a consistência dos dados de entrada, que ainda precisam ser transcritos da figura original e justificados independentemente. O workflow foi criado e está ativo, mas a execução CI ainda não foi confirmada.

Commits: verificador b16a300d68592ef69e9852ff21f75591b8659fd2; testes c1931e8433e83f84c410614244e33f70969cba2b; workflow d20ff4434a9bfdf55c2a5e587e9765253e8dd0c4.


## 17/12/2026 — Fortalecimento do verificador RII

A revisão identificou duas lacunas na primeira versão do verificador: crossings poderiam ser reutilizados em pares RII distintos, e o crossing residual poderia também aparecer entre os crossings removidos. Foi adicionada validação por estado para impedir ambas as situações, além de exigir quatro portos de fronteira distintos, dois ramos residuais distintos e sinal residual ±1.

Foram adicionados três testes negativos para reutilização de crossing, remoção indevida do residual e quantidade incorreta de portos. Isso amplia a verificação de consistência dos dados fornecidos, mas não verifica a geometria que originou os dados.

A consulta ao GitHub não retornou execução CI nem status associado aos commits. A execução dos testes continua pendente; não registrar como homologado.


## 17/12/2026 — Lema condicional: smoothing comuta com cancelamentos RII disjuntos

Foi formalizado um lema elementar de tangles orientados: uma sequência de remoções RII suportadas em discos disjuntos do crossing residual comuta com o smoothing orientado nesse crossing, relativamente à fronteira.

A prova usa apenas a localidade das isotopias RII: como cada movimento é identidade na vizinhança do disco de smoothing, aplicar o smoothing antes ou depois produz tangles equivalentes. Isso isola a primeira passagem usada em G7.

A aplicação ao artigo de Carmi–Cohen é condicional: exige que G5–G6 forneçam cancelamentos RII reais, fixos, disjuntos do crossing residual e relativos à mesma fronteira orientada. O transporte posterior do smoothing através do bloco anti-paralelo ainda depende do Lema 6.6 e da geometria G4–G6. Portanto, não há homologação de G5–G7.


## 17/12/2026 — Critério de peelabilidade R1 após smoothing

Foi isolada a afirmação geométrica usada no smoothing-slide do bloco anti-paralelo. Definiu-se um certificado finito de peelabilidade: após suavizar o crossing marcado, deve existir uma sequência ordenada de monogons, cada qual delimitado por um disco cujo interior não contém outros trechos do diagrama corrente; cada remoção é um movimento R1 suportado nesse disco; o diagrama final deve ser identificado com o host suavizado relativamente aos quatro portos.

Provou-se a implicação: a existência desse certificado garante isotopia entre o diagrama suavizado e o diagrama final, por composição finita de movimentos R1 locais. A prova é elementar e não depende de paridade do comprimento do twist.

Limite essencial: não foi provado que o certificado existe para os diagramas de Carmi–Cohen. A afirmação de que os crossings restantes são nugatory não pode ser aceita apenas pela paridade ímpar; requer reconstrução planar, ordem de remoção e identificação do diagrama final. Portanto, o Lema 6.6 e sua aplicação no Lema 6.7 continuam pendentes de evidência geométrica.


## 17/12/2026 — Verificador de peelabilidade R1

Foi implementado um verificador de consistência para certificados ordenados de remoção de monogons R1 após smoothing. O certificado registra o crossing suavizado, a lista ordenada de crossings removidos, o arco de cada monogon, a fronteira do disco local, o conteúdo interior, a localidade do movimento, a preservação da orientação e a identificação do diagrama final com o host suavizado.

A suíte contém 11 testes, um caso sintético positivo e dez negativos. Ela verifica condições estruturais como duas interseções na fronteira do disco, ausência de crossings/arcos interiores, não remoção do crossing suavizado, ausência de duplicações e igualdade do conjunto final de crossings com o alvo.

Limite: o verificador não reconstrói o embedding planar nem detecta monogons nas figuras; os dados de entrada precisam ser justificados por transcrição geométrica independente. O CI foi configurado, mas sua execução ainda não foi consultada. O Lema 6.6 permanece não homologado.


### CI do verificador R1

O workflow `50140936152`, job `154612874217`, concluiu com sucesso. O log registra 11 testes aprovados. A homologação é de software e de consistência de certificados sintéticos, não da geometria dos diagramas nem do Lema 6.6.


## 17/12/2026 — Reinspeção visual independente das figuras G2

A cópia integral v1 do manuscrito de Carmi–Cohen foi reaberta em uma fonte pública alternativa. A página impressa 45 foi inspecionada como imagem: aparecem os dois crossings terminais distintos, um R3 seguido de R1 em cada extremidade, e a inserção de um par R2 com sinais opostos. A página impressa 46 ilustra o caso L=3 e é compatível, em nível esquemático, com dois R3, dois R1 e um R2.

**Conclusão limitada:** a sequência de tipos de movimento descrita em G2 está visualmente representada; portanto, não há base para alegar que esses movimentos estão ausentes ou que G2 foi refutado. Ainda não há transcrição combinatória completa da ordem cíclica dos semiarcos, dos quatro portos e dos segmentos orientados antes/depois. Assim, a equivalência de tangles relativa à fronteira e a manutenção exata dos clasp coordinates não estão homologadas. Nenhum PD foi inferido nesta etapa e nenhum código PD externo foi tratado como reconstrução própria.

Documento técnico atualizado: fundamentals/leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md, seção 19. Commit: 94d1069c2b89159df44f4f6f36eeca091d8dcf0f. Sem novo workflow de CI: a alteração é registro documental, não alteração de código.


## 17/12/2026 — Verificador de transcrição orientada

Foi implementado um esquema explícito para transcrever tangles com quatro portos, cruzamentos, ordem cíclica, strand superior, sinal e arcos orientados. A primeira CI falhou no teste positivo por incompatibilidade entre a forma dos endpoints e a normalização interna. A causa foi identificada no log e corrigida em `c955ffe`. A execução posterior `50143254701`, job `154620954927`, passou com seis testes.

A aprovação confirma apenas a consistência do esquema em dados sintéticos. Não há ainda transcrição independente das figuras originais; não se atribuem valores aos portos ou aos cruzamentos de G2/G4–G6 por inferência visual incompleta.
