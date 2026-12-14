# Auditoria da fonte computacional kht++ para o complexo de T_a — 14/12/2026

## Objetivo

Verificar se a base computacional citada por Lewark–Zibrowius [24] permite conferir a tipagem dos nove geradores do complexo associado a (T_a), cuja leitura visual da fórmula do Exemplo 5.1 parece conflitar com a contagem textual do Exemplo 5.3.

## Fontes primárias e distinções

1. O artigo de Lewark e Zibrowius identifica em sua referência [24] uma base de dados de invariantes de tangles de Khovanov calculados com `kht++`, hospedada em:
   https://cbz20.raspberryip.com/code/khtpp/examples/RasmussenSOfSatellites.html
2. O programa `kht++` tem repositório público:
   https://github.com/cbz20/khtpp
   A descrição do projeto informa que calcula invariantes de Khovanov para links e tangles. A documentação diz que foi desenvolvido especialmente para invariantes de tangles, inclusive multicurvas imersas e tangles de quatro extremidades.
3. A base [24] e o repositório do programa são recursos distintos. O repositório público consultado contém diretórios de documentação, fontes e testes de exemplo; os testes visíveis são `3_1.kht` e `PT2m3.kht`. Não foi localizada ali uma cópia identificável da base [24] nem um arquivo de entrada que possa ser associado com segurança a (T_a).
4. Foi localizado também o suplemento:
   https://github.com/LLewark/theta
   https://llewark.github.io/theta/
   Esse suplemento publica dados de invariantes (artheta_c) de nós, com metadados de cálculos feitos por `kht++` e `khoca`. Não é, pelo conteúdo consultado, a base de dados de invariantes de tangles [24] e não fornece por si só a cadeia de nove geradores de (T_a). Não usar seus dados como confirmação da tipagem dos objetos de (T_a).

## Resultado da auditoria

**Resultado negativo, mas informativo:** a fonte computacional indicada pelos autores foi identificada e sua natureza foi confirmada, mas o endpoint da base [24] não pôde ser acessado nesta sessão. O repositório do software não contém, nos exemplos públicos examinados, os dados específicos necessários. Portanto, não há confirmação computacional independente da sequência (ullet/circ) dos nove geradores.

A discrepância permanece aberta:
- a leitura visual provisória dos glifos na fórmula do Exemplo 5.1 parece produzir cinco (ullet) e quatro (circ);
- o Exemplo 5.3 declara três interseções com o arco esquerdo e seis com o arco superior;
- a regra da Figura 12(b) associa arco esquerdo a (ullet) e arco superior a (circ), implicando três (ullet) e seis (circ).

Não concluir que o artigo contém erro. A leitura dos glifos pode estar equivocada ou depender de uma convenção de apresentação ainda não compreendida.

## Estado dos resultados

**Confirmados pela fonte impressa:**
- nove geradores e oito diferenciais no Exemplo 5.1;
- graduações quânticas (q(D)=-2) e (q(S)=-1);
- rótulos espaciais (S,D,S^2,D,S,D,S,D);
- orientação do grafo compatível com as graduações, conforme transcrição registrada em [transcricao-complexo-Ta-auditoria-graduacao-2026-12-14.md](transcricao-complexo-Ta-auditoria-graduacao-2026-12-14.md).

**Não confirmado:**
- tipo individual (ullet/circ) de cada um dos nove geradores;
- associação ponto a ponto entre os oito subarcos da curva azul e os caminhos rotulados no quiver;
- qualquer identificação de (D,S) com meridianos ou palavras do grupo fundamental. Essa identificação não é autorizada pela fonte.

## Próximos passos técnicos

1. Tentar obter a base [24] por acesso alternativo ao host, cache, arquivo histórico ou contato/repositório indicado pelo autor.
2. Consultar o código e a documentação de entrada/saída do `kht++` para entender o formato dos dados; não executar uma reconstrução sem o diagrama de entrada exato de (T_a).
3. Reexaminar a Figura 12(c) e os glifos da fórmula com ampliação suficiente, mantendo separadas a leitura gráfica e a interpretação textual.
4. Se a base continuar indisponível, registrar a limitação e buscar uma derivação independente diretamente da curva e da parametrização.

## Referências

- L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *J. reine angew. Math.* 816 (2024), 241–296, DOI: 10.1515/crelle-2024-0061, em particular Exemplo 5.1, Exemplo 5.3, Figura 12 e referência [24].
- C. Zibrowius, `kht++`, https://github.com/cbz20/khtpp e documentação https://cbz20.raspberryip.com/code/khtpp/docs/.
- L. Lewark e C. Zibrowius, suplemento `theta`, https://github.com/LLewark/theta.


## 6. Inspeção adicional da documentação de entrada/saída

A documentação oficial de instalação contém um exemplo executável de tangle, (PT_{2,-3}), no arquivo `examples/tests/PT2m3.kht`. A saída ilustrativa informa:
- complexo inicial com nove geradores;
- limpeza do complexo em iterações;
- notação explícita com tipos de objetos e setas rotuladas por (D) e (S);
- saídas para componentes não compactas, incluindo (r(1/2)) e (s_4(0)).

Esse exemplo é útil para entender como o programa imprime uma cadeia e como os tipos e os morfismos aparecem na saída. **Não é o tangle (T_a)** e não pode ser usado para inferir a tipagem da cadeia de (T_a). A documentação também confirma que o programa aceita arquivos `.kht` de entrada e produz arquivos de curvas em formato próprio; uma reprodução fiel exige o arquivo de entrada exato ou a descrição diagramática exata do tangle.

Referências técnicas:
- https://github.com/cbz20/khtpp/blob/main/docs/Installation.md
- https://github.com/cbz20/khtpp/blob/main/sources/Help.md
- https://github.com/cbz20/khtpp/tree/main/examples/tests


## 7. Descoberta decisiva: a entrada e a saída específicas de T_a foram localizadas

A página do atlas oficial de `kht++` para `patterns/T_a` está acessível:
https://cbz20.raspberryip.com/code/khtpp/examples/RasmussenSOfSatellites/patterns/T_a.html

Ela identifica expressamente o padrão de winding number zero (T_a) como um tangle pretzel ((2,-3)) e fornece a entrada:
```
l1.r1.y2.x0.y2.x0.y2.u1
,1
```
A página apresenta a saída Bar–Natan (widetilde{BN}(T)), gerada por `kht++ v0.1-50-g37c69fa`, com uma única cadeia:
```
1) h^-2 q^-2 δ^1
⬯~~S~>⬮—>⬮~>⬮—>⬮~>⬯<—⬯<~⬮<—⬮
```
A cadeia contém nove idempotentes, em sequência de tipos de símbolos
[
	ext{⬯},	ext{⬮},	ext{⬮},	ext{⬮},	ext{⬮},	ext{⬯},	ext{⬯},	ext{⬮},	ext{⬮},
]
isto é, cinco ocorrências de `⬮` e quatro de `⬯`. Os oito morfismos são, na leitura da saída, (S,D,S,D,S,D,S,D), com a primeira seta (S) explicitada e as setas iguais a (D) omitidas conforme a convenção da documentação. Isso confirma independentemente a estrutura de nove vértices e o padrão de rótulos da cadeia, mas **não** confirma a sequência 3+6 enunciada no Exemplo 5.3.

A documentação oficial de saída explica que `⬮` e `⬯` são os dois idempotentes da álgebra de quiver; potências de (D) preservam o tipo, potências pares de (S) preservam o tipo e potências ímpares de (S) trocam o tipo. A notação é, portanto, a codificação algébrica dos dois tipos de objetos. A saída de (T_a) não fornece, na página consultada, a correspondência nominal explícita entre cada glifo e os símbolos (ullet,circ) da figura do artigo. Mesmo sem fixar essa correspondência, as multiplicidades 5+4 não podem ser transformadas em 3+6 por mera troca dos nomes dos dois tipos.

## 8. Consequência lógica e correção do estado anterior

A afirmação anterior de que a base computacional específica não havia sido localizada está superada. A base foi encontrada e a página pública contém tanto a entrada quanto a saída computacional específica de (T_a).

Há agora uma discrepância documental real entre:
- saída computacional do atlas: multiplicidades de idempotentes 5 e 4;
- texto do Exemplo 5.3: multiplicidades geométricas 3 e 6, associadas aos dois arcos da parametrização.

Ainda não é legítimo concluir que o artigo está errado: precisamos verificar se a curva representada na página do atlas e a curva azul do Exemplo 5.3 são exatamente o mesmo objeto normalizado, e se a cadeia exibida é a mesma versão do complexo usada na Figura 12(c). O atlas diz que (T_a) é o padrão de winding number zero e a saída é (widetilde{BN}(T)), o que torna a comparação muito forte, mas a identificação final exige cotejo de convenções e normalizações.

## 9. Próximas verificações, reformuladas

1. Comparar a imagem do tangle na página do atlas com o diagrama (T_a) do artigo, verificando orientação, winding number e convenção de fechamento.
2. Confrontar a cadeia exata do atlas com a fórmula do Exemplo 5.1 e com a Figura 12(c), sem atribuir ainda (ullet/circ) a `⬮/`⬯.
3. Verificar se o texto do Exemplo 5.3 conta interseções da curva azul após alguma isotopia ou simplificação que altere a parametrização; isotopia não pode alterar o número mínimo geométrico de interseções sem que se esclareça qual curva/representante está sendo contado.
4. Só depois determinar se a divergência é erro de leitura, diferença de representantes, normalização, ou inconsistência tipográfica publicada.


## 10. Recontagem final dos tipos: corrigir a discrepância 5+4

A inspeção ampliada da página 270 (PDF, página 29) mostra que a sequência de objetos na fórmula do Exemplo 5.1 tem **seis símbolos de um tipo e três do outro**, não cinco e quatro. A contagem que havia sido registrada anteriormente como 5+4 estava errada.

A saída do atlas de (kht++), linha 19 da página específica de (T_a), também contém nove idempotentes: seis ocorrências de `⬮` e três de `⬯`. Portanto, a multiplicidade não ordenada coincide: 6+3 em ambas as fontes. A alegada discrepância numérica 5+4 versus 3+6 está encerrada como erro de transcrição/leitura nossa.

Resta uma questão mais estreita: qual glifo do atlas corresponde ao vértice (ullet) e qual corresponde ao vértice (circ) da figura do artigo? A documentação de saída explica que `⬮` e `⬯` são os dois idempotentes e como (D) e (S) atuam entre eles, mas não estabelece explicitamente, nessa página, a identificação nominal com os símbolos tipográficos do artigo. O texto do Exemplo 5.3 associa três encontros ao arco esquerdo ((ullet)) e seis ao arco superior ((circ)); a cadeia impressa parece ter seis (ullet) e três (circ). Não atribuir equivalência entre glifos sem cotejo das convenções de desenho.

**Estado corrigido:** não há divergência no número total de geradores nem nas multiplicidades não ordenadas 6+3. A pendência é a correspondência tipológica entre as duas notações e a leitura precisa da cadeia/figura, não uma discrepância 5+4 versus 3+6.


## 11. Correção definitiva da contagem e identificação dos idempotentes (PDF p. 270–271)

**Esta seção substitui integralmente a seção 10 acima.** A reabertura do PDF oficial e a inspeção da imagem da página 270 corrigem a conclusão equivocada da seção 10.

A fórmula do Exemplo 5.1, lida diretamente na página 270, tem a sequência:
\[
\circ,\ \circ,\ \bullet,\ \bullet,\ \bullet,\
\circ,\ \circ,\ \bullet,\ \bullet.
\]
Logo, são **cinco geradores do tipo \(\bullet\)** e **quatro do tipo \(\circ\)**. A página 270 também confirma os graus e rótulos já registrados: (S,D,S^2,D,S,D,S,D), com dois ramos orientados convergindo ao gerador central de grau ((6,3)).

A cadeia do atlas específico de (T_a), na linha 19 da página kht++, é:
\[
\text{⬯},\text{⬮},\text{⬮},\text{⬮},\text{⬮},
\text{⬯},\text{⬯},\text{⬮},\text{⬮}.
\]
A sequência tem quatro ocorrências de ⬯ e cinco de ⬮. Comparando posição por posição com a cadeia impressa, obtemos:
\[
\boxed{\text{⬯}\leftrightarrow\circ,\qquad
\text{⬮}\leftrightarrow\bullet.}
\]
Assim, não há divergência de contagem ou de ordem dos tipos entre o atlas e o complexo do Exemplo 5.1: as nove posições coincidem exatamente.

A página 271 (Figura 12 e Exemplo 5.3) confirma a regra geométrica: interseções com o arco superior produzem objetos (circ), e com o arco esquerdo produzem objetos (ullet). O texto informa três interseções com o arco esquerdo e seis com o superior; portanto, três objetos (ullet) e seis (circ) para a curva azul nessa parametrização mínima. Isso não coincide com a cadeia do complexo da página 270, que tem cinco (ullet) e quatro (circ). A discrepância agora está precisamente localizada entre a descrição geométrica do Exemplo 5.3 e o complexo do Exemplo 5.1, não entre o atlas e o complexo.

Próxima verificação: reconstruir a curva azul da Figura 12(a) e seu posicionamento mínimo com relação à parametrização da Figura 12(b), para decidir se a diferença vem da leitura dos arcos/representante ou de uma inconsistência editorial no artigo. Não declarar erro dos autores antes dessa reconstrução.

Fontes primárias: PDF oficial, pp. 270–271; página específica do atlas kht++ de (T_a); documentação de saída do programa.


## 12. Diagnóstico da inconsistência interna: Exemplo 5.3 versus Exemplo 5.1/Figura 12(c)

A comparação direta das páginas 270 e 271 do PDF oficial permite localizar a divergência dentro do próprio artigo:

- Exemplo 5.1, p. 270: cadeia com nove geradores, sequência (circ,circ,ullet,ullet,ullet,circ,circ,ullet,ullet), portanto (5ullet+4circ).
- Atlas kht++ para o tangle específico (T_a): sequência de idempotentes ⬯,⬮,⬮,⬮,⬮,⬯,⬯,⬮,⬮, que coincide posição a posição sob ⬯↔○ e ⬮↔●.
- Figura 12(c), p. 271: representação intermediária dos complexos, visualmente compatível com a cadeia de nove geradores do Exemplo 5.1.
- Exemplo 5.3, p. 271: a frase declara três interseções no arco esquerdo e seis no arco superior; pela regra imediatamente anterior, isso implicaria (3ullet+6circ), em desacordo com o complexo.

**Diagnóstico:** a evidência disponível aponta para uma inconsistência textual/editorial na contagem de interseções do Exemplo 5.3. A hipótese mais econômica é que a frase “three times”/“six times” contém uma contagem trocada ou incorreta. Não se pode, com os dados atuais, afirmar qual dos números foi digitado incorretamente nem propor errata formal. A cadeia do Exemplo 5.1 e o cálculo computacional do atlas coincidem integralmente.

A reconstrução geométrica detalhada da curva azul ainda é útil para documentar independentemente as interseções mínimas, mas a discrepância não é mais uma questão de identificação dos idempotentes: essa identificação está resolvida. Referências: PDF oficial, pp. 270–271 (especialmente a Figura 12 e Exemplos 5.1–5.3), e página de saída kht++ para (T_a).


## 13. Cotejo visual definitivo das páginas 270–272: duas inconsistências no Exemplo 5.3

A leitura das imagens rasterizadas das páginas 270, 271 e 272 do PDF oficial permite corrigir e refinar o diagnóstico anterior.

**Regra explícita da p. 271.** O texto que acompanha a Figura 12(b) diz que cada interseção com o arco cinzento superior corresponde a um objeto (circ), enquanto cada interseção com o arco esquerdo corresponde a um objeto (ullet).

**Contagem e atribuição na p. 272.** O Exemplo 5.3 afirma que a curva (widetilde{mathrm{BN}}_a(T_a)) intersecta o arco esquerdo três vezes e o outro arco seis vezes. Aplicando a regra da p. 271, isso deveria produzir três objetos (ullet) e seis objetos (circ). Entretanto, a frase seguinte do próprio Exemplo 5.3 afirma que o complexo contém três geradores (circ) e seis geradores (ullet). Essa atribuição de tipos está invertida em relação à regra da p. 271.

**Complexo da p. 270 e atlas.** A expressão impressa para (mathcal D(T_a)) contém nove objetos, na sequência (circ,circ,ullet,ullet,ullet,circ,circ,ullet,ullet): cinco (ullet) e quatro (circ). A saída específica do atlas kht++ contém nove idempotentes, na sequência ⬯,⬮,⬮,⬮,⬮,⬯,⬯,⬮,⬮, que coincide posição a posição com a expressão do artigo sob ⬯↔(circ), ⬮↔(ullet).

**Diagnóstico rigoroso.** Há duas incompatibilidades distintas:
1. A contagem 3+6 declarada no Exemplo 5.3 não coincide com a multiplicidade 5+4 do complexo do Exemplo 5.1 nem com a cadeia computacional específica do atlas.
2. A atribuição dos tipos na segunda frase do Exemplo 5.3 contradiz a regra de tradução da p. 271, mesmo se aceitarmos a contagem 3+6.

O atlas e o complexo algébrico do Exemplo 5.1 concordam entre si. A evidência visual não permite decidir, sem reconstrução geométrica independente da curva e da parametrização, se a contagem 3+6 está errada, se a figura representa outro representante intermediário ou se existe uma convenção não explicitada. Também não é correto reduzir toda a questão a uma simples troca de símbolos: isso resolveria apenas a atribuição dos tipos na frase, não a diferença 5+4 versus 3+6.

**Próximo teste:** reconstruir a curva azul da Figura 12(a), a parametrização cinzenta da Figura 12(b) e a tradução da Figura 12(c), contando interseções em posição mínima e comparando os nove vértices com os nove geradores da p. 270. Até lá, classificar como inconsistência interna documentada, com causa ainda não determinada; não propor errata definitiva.
Fontes: PDF oficial, páginas impressas 270–272; página específica do atlas kht++ para (T_a).


## 14. Resolução por inspeção em alta resolução do PDF (p. 270–272)

**Esta seção substitui os diagnósticos anteriores de discrepância 5+4 versus 3+6.** A inspeção do screenshot em alta resolução da página impressa 270 mostra que a segunda posição da cadeia do Exemplo 5.1 foi transcrita incorretamente nos nossos registros: o segundo objeto é (ullet), não (circ).

A sequência correta do complexo impresso é:
[
circ,ullet,ullet,ullet,ullet,circ,circ,ullet,ullet.
]
Portanto, há exatamente três objetos (circ) e seis objetos (ullet). A saída kht++ específica de (T_a) é:
[
	ext{⬯},	ext{⬮},	ext{⬮},	ext{⬮},	ext{⬮},
	ext{⬯},	ext{⬯},	ext{⬮},	ext{⬮},
]
e coincide posição por posição sob (	ext{⬯}leftrightarrowcirc), (	ext{⬮}leftrightarrowullet). A cadeia tem nove objetos e oito diferenciais, com rótulos (S,D,S^2,D,S,D,S,D), em concordância com a página 270 e com a saída do atlas.

A contagem do Exemplo 5.3 (três interseções com o arco esquerdo e seis com o arco superior) também totaliza nove e é compatível com as multiplicidades 3 (ullet) e 6 (circ) se aplicarmos literalmente a regra da p. 271 (arco esquerdo (mapstoullet), arco superior (mapstocirc)). Há, contudo, uma possível inversão tipográfica na frase seguinte do Exemplo 5.3, que atribui três geradores (circ) e seis (ullet). Essa atribuição textual deve ser cotejada com o glifo exato na imagem de alta resolução da p. 272; não há discrepância na cadeia algébrica nem no total de geradores, e a hipótese mais provável é erro local na atribuição dos dois símbolos nessa frase.

**Conclusão corrigida:** o complexo do Exemplo 5.1 e a saída computacional kht++ concordam exatamente, inclusive na sequência dos tipos. A suposta divergência 5+4 versus 3+6 foi causada por erro de transcrição nosso na segunda posição. A única questão editorial residual é verificar a atribuição dos símbolos na frase do Exemplo 5.3, sem confundir isso com uma divergência do complexo.
Fontes: PDF oficial, pp. 270–272; página específica kht++ de (T_a) e documentação de saída.


## 15. Precisão final: o que concorda e onde permanece a contradição geométrica

A cadeia da p. 270, lida na imagem ampliada, é:
[
circ,ullet,ullet,ullet,ullet,circ,circ,ullet,ullet,
]
isto é, **3 círculos vazios e 6 pontos preenchidos**. A cadeia do atlas tem a mesma sequência de tipos, com (	ext{⬯}leftrightarrowcirc) e (	ext{⬮}leftrightarrowullet). A saída kht++ documenta que os dois glifos são os idempotentes e que setas onduladas representam potências de (S), enquanto setas retas representam potências de (D); para (T_a), a sequência de rótulos alterna (S,D,S,D,S,D,S,D), coincidindo com a cadeia do artigo.

Resta uma contradição **geométrica de atribuição**, não uma discrepância do complexo:
- Regra da p. 271: arco superior (mapstocirc); arco esquerdo (mapstoullet).
- Contagem textual da p. 272: arco esquerdo três vezes; arco superior (o outro arco) seis vezes. Aplicada à regra, isso daria (3ullet+6circ).
- A própria frase seguinte da p. 272 atribui ao complexo (3circ+6ullet), que é exatamente a sequência do Exemplo 5.1 e do atlas.

Logo, pelo menos uma das duas afirmações geométricas da p. 272 (qual arco tem três/seis encontros) ou a regra de identificação de arcos e vértices da p. 271 está invertida em relação às outras. A evidência textual e algébrica não permite escolher qual sem contar diretamente as interseções na Figura 12(a,b) ou consultar os dados suplementares [24]. Não afirmar que o erro está necessariamente na frase de atribuição dos geradores.

**Conclusão:** complexo do Exemplo 5.1 = saída kht++ = 3 (circ)+6 (ullet); a pendência é somente a correspondência entre os arcos da parametrização e esses dois tipos na explicação geométrica.


## 16. Cotejo final das páginas impressas 270–272 (screenshots do PDF oficial)

Nova inspeção direta dos screenshots das páginas impressas 270, 271 e 272, sem depender do OCR, fixa o estado:

**P. 270 — cadeia algébrica.** A sequência de tipos na cadeia é (circ,ullet,ullet,ullet,ullet,circ,circ,ullet,ullet), isto é, três objetos (circ) e seis (ullet). Os nove idempotentes da página específica kht++ para (T_a) coincidem posição por posição sob ⬯↔(circ) e ⬮↔(ullet). O complexo e o cálculo computacional concordam.

**P. 271 — regra geométrica.** O parágrafo que explica a parametrização diz que uma interseção no arco cinzento superior produz um objeto (circ), enquanto uma interseção no arco esquerdo produz um objeto (ullet). A Figura 12(b) mostra a mesma tipagem no quiver embutido: vértice superior aberto e vértice esquerdo preenchido.

**P. 272 — descrição de interseções.** O Exemplo 5.3 afirma que a curva azul intersecta o arco esquerdo três vezes e o outro arco seis vezes; logo depois, afirma que o complexo correspondente tem três geradores (circ) e seis geradores (ullet), e que coincide com o complexo do Exemplo 5.1.

**Contradição localizada.** Se a regra da p. 271 for aplicada literalmente à contagem da p. 272, três interseções no arco esquerdo dariam três (ullet), e seis no arco superior dariam seis (circ). Mas o complexo da p. 270, a saída kht++ e a frase final do Exemplo 5.3 dão três (circ) e seis (ullet). Assim, a inconsistência está na correspondência arco↔tipo ou na identificação de qual arco foi contado três/seis vezes. Não é uma discrepância do complexo nem da saída computacional.

A afirmação dos autores de que o complexo geométrico coincide com (mathcal D(T_a)) reforça que a tradução global foi pretendida como consistente; ainda assim, os enunciados locais citados não podem ser simultaneamente verdadeiros sob a mesma convenção. A reconstrução independente da curva/parametrização ou os dados originais [24] devem decidir qual descrição local foi invertida. Não propor errata específica ainda.

Fontes primárias: screenshots do PDF oficial, páginas impressas 270–272; saída kht++ para (T_a) e documentação dos idempotentes.


## 17. Resolução provável da inversão: a contagem verbal da p. 272 está trocada

A leitura conjunta da Figura 12(c), da regra de tradução na p. 271 e da cadeia da p. 270 permite agora localizar a inconsistência com maior precisão.

Na Figura 12(c), a curva azul aparece já traduzida para o complexo. Contando os pontos de interseção marcados sobre os dois arcos cinzentos:
- **arco esquerdo:** seis pontos, correspondentes aos seis vértices preenchidos (ullet);
- **arco superior:** três pontos, correspondentes aos três vértices vazios (circ).

Isso coincide com a regra da p. 271: arco superior (mapstocirc), arco esquerdo (mapstoullet), e com o complexo da p. 270 e a saída kht++.

A frase do Exemplo 5.3 na p. 272 diz, porém, que a curva intersecta o arco esquerdo três vezes e o outro arco seis vezes. Essa contagem está invertida em relação à Figura 12(c) e aos demais dados. A correção editorial mais bem sustentada é, portanto, trocar a contagem verbal para: **arco esquerdo seis vezes; arco superior três vezes**. Com essa troca, a conclusão imediatamente seguinte — três geradores (circ) e seis geradores (ullet) — permanece correta.

**Status epistemológico:** resolução por cotejo visual interno da própria Figura 12(c), não por fonte externa ou errata dos autores. É uma identificação altamente provável do erro local de contagem na frase da p. 272; não se deve dizer que os autores publicaram uma errata. O complexo, a regra geométrica e a computação kht++ são mutuamente consistentes.


## 18. Confirmação visual da contagem na Figura 12(c)

O screenshot em alta resolução da página impressa 271 do PDF oficial permite contar diretamente os pontos azuis da tradução parcial: **seis sobre o arco esquerdo e três sobre o arco superior**. A regra no texto imediatamente abaixo da figura associa arco esquerdo a \(\bullet\) e arco superior a \(\circ\). Portanto, a contagem geométrica é seis \(\bullet\) e três \(\circ\), em concordância com o complexo da p. 270 e com a saída kht++.

A frase do Exemplo 5.3 na p. 272 — três interseções no arco esquerdo e seis no outro — inverte a contagem dos arcos. A conclusão seguinte, três geradores \(\circ\) e seis \(\bullet\), permanece correta. Esta conclusão decorre da leitura visual da Figura 12(c) cotejada com a regra explícita da p. 271; não é uma errata formal dos autores.

Fonte visual: PDF oficial, página impressa 271, Figura 12(c), screenshot da página PDF index 30.
