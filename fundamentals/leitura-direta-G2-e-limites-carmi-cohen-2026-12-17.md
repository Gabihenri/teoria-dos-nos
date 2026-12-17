# Leitura direta de G2 e correção dos limites de grau — Carmi–Cohen v1

**Data:** 17/12/2026  
**Fonte primária consultada:** Carmi–Cohen, arXiv:2606.22410v1, PDF integral de 62 páginas, especialmente pp. 38–47 (Proposition 5.12) e pp. 43–45 (prova de G2).

## 1. G2: sequência que aparece na figura original

Na p. 45 impressa (página PDF zero-indexada 44), os autores definem, para (sin{+,-}), o estado excepcional
[
Xi_s=([s,s;s,s];Z=(s,ldots,s)),
]
com todos os quatro clasp crossings e todos os L cruzamentos residuais com sinal s.

A descrição textual e a figura dão a seguinte sequência, relativa à fronteira do disco de plantio:
1. Escolher os cruzamentos residuais extremos (z_L,z_R), adjacentes aos clasps. A hipótese (Lge3) garante que são distintos.
2. Na extremidade esquerda, deslizar (z_L) sobre o fio do seed por R3; em seguida removê-lo por R1.
3. Aplicar a versão com sinais invertidos quando (s=-).
4. Repetir a mesma sequência na extremidade direita, removendo (z_R).
5. O bloco residual passa de comprimento L para L−2, mantendo sinal s nos cruzamentos restantes.
6. Inserir dentro do disco do twist um par cancelável R2 com sinais ((s,-s)). A isotopia não muda, e o bloco retorna ao comprimento L com (L-1) cruzamentos de sinal s e um de sinal −s.
7. O novo estado é não excepcional, pois o bloco já não é todo positivo nem todo negativo.

A figura da p. 46 mostra o caso L=3. O ponto decisivo é que a prova usa dois movimentos locais nas extremidades, não uma alteração dos quatro clasp crossings. A auditoria anterior que atribuiu a G2 uma transformação PD com spans incompatíveis não pode ser considerada evidência sobre a figura original, pois seus PDs não foram derivados independentemente dela.

## 2. O que a inspeção visual permite e o que não permite

A figura original é compatível com a descrição textual R3–R1 em cada extremidade, seguida de R2. A leitura visual não basta para certificar todos os detalhes de orientação e ordem cíclica dos portos em um código PD. Não foi criado nesta etapa um PD independente completo da máquina; portanto não há novo cálculo de bracket da figura original.

A conclusão correta permanece: **G2 não foi refutado nesta pesquisa**. A aritmética dos três PDs anteriores continua correta apenas para aqueles códigos, sem correspondência geométrica estabelecida.

## 3. Correção do argumento sobre o teto uniforme

A leitura direta das páginas 3–4 e 41–45 do PDF esclarece a cadeia quantitativa:
- Para o host diagram após o seed crossing ter sido suavizado, o teto é (B_{host}=3n+ell-1), onde n e (ell) são os cruzamentos e componentes desse host suavizado.
- A máquina tem overhead (kappa_{mach}=11), logo (widehat B=B_{host}+11).
- Theorem 5.6 dá (G_q(Q_M)) para (q>widehat B).
- Lemma 5.8 inicializa o cubo residual em (G_r(Q_ho)) para (r>widehat B+2=B_{host}+13).
- Theorem 5.10 desce até q≥2 apenas com a hipótese adicional de vanishing do host até (widehat B+2) e comprimento residual (L>widehat B+2).

A desigualdade da seção G1 é:
[
B_{aux}le B_{host}+12,qquad
r>widehat B=B_{host}+11
Longrightarrow r+1>B_{host}+12ge B_{aux}.
]
A aritmética dessa implicação é correta para r inteiro.

**Correção importante:** o valor 22 não é um teto universal para todo residual twist. Ele só aparece após substituir um valor específico de (B_{host}), e a aplicação de Theorem 5.10 ainda exige as hipóteses de vanishing do host. A auditoria externa que usou (B_{host}=9) para um host de trevo deve justificar por que n e (ell) são os do diagrama host definido após suavizar o seed crossing; não se pode simplesmente usar o teto do diagrama original de trevo. Se o seed smoothing reduz n em um e aumenta (ell) em um, então (B_{host}) cai em dois, pois (3(n-1)+(ell+1)-1=(3n+ell-1)-2).

Isso não elimina automaticamente toda possível objeção de grau: é necessário identificar o mesmo host suavizado, a mesma máquina, e verificar quais hipóteses estão sendo usadas. Mas invalida a comparação abreviada “grau 51 > teto 22” sem a contabilidade correta do host e sem checar as hipóteses do teorema invocado.

## 4. Auditoria lógica da aplicação de G2

A prova de G2 é uma implicação condicional:
[
G_{r+1}(Q_M),G_{r+2}(Q_M),quad r>widehat B
Longrightarrow f_r(Xi_+)=f_r(Xi_-)=0.
]
A geometria R3/R1/R2 converte cada estado excepcional em um não excepcional. A conclusão de vanishing vem de (C1d), não diretamente do bracket.

A checagem completa deve portanto manter separados:
- correção geométrica da isotopia relativa à fronteira;
- correção da classificação do estado após R2;
- aplicação das hipóteses (G_{r+1},G_{r+2});
- aplicação de (C1d).

Não identificamos contradição interna na sequência textual de G2 nesta leitura. Isso não equivale a uma prova independente de toda a Proposition 5.12.

## 5. Próximas verificações

1. Derivar os quatro portos de cada cruzamento da figura da p. 45 e construir um tangle code com orientação.
2. Verificar diretamente que R3 e R1 deixam fixos os quatro pontos de fronteira.
3. Confirmar que o R2 inserido pode ser escolhido no interior do bloco sem alterar a ordem de conexão das extremidades.
4. Auditar G7 (smoothing proxy) e G8 (localidade de duas máquinas), que são passos distintos e essenciais ao teorema principal.
5. Recalcular (B_{host}) para o diagrama específico da objeção residual, após a suavização do seed, e checar as hipóteses de Theorem 5.10.

## Referências

- Carmi–Cohen, arXiv:2606.22410v1, Proposition 5.12 (G0–G8), especialmente G2, pp. 44–47.
- Carmi–Cohen, seções 5.1–5.6: compressão, Lemma 5.8 e Theorem 5.10.

## 6. Errata sobre a definição de Bhost (17/12/2026)

A seção 3 acima continha uma interpretação incorreta: o artigo define explicitamente (B_{host}) usando o pre-planting host shadow **com o seed crossing ainda contado** (seção 5.1.1, p. 25; linhas 1097–1114 no PDF). A frase de que o host usado em (B_{host}) já seria o diagrama após suavizar o seed está retirada.

Para um diagrama mínimo de trevo com n=3 e ℓ=1:
[
B_{host}=3n+ell-1=9,qquad widehat B=B_{host}+11=20.
]
O Lema 5.8 afirma (G_r(Q_ho)) para (r>widehat B+2), isto é, para (r>22). Portanto, se a família residual de comprimento L=23, com grau JVP 51, for de fato o cubo residual (Q_ho) da máquina no host fixo do trevo, existe uma incompatibilidade direta com a consequência universal de Proposition 5.12 + Theorem 5.6 + Lemma 5.8.

O argumento não depende de Theorem 5.10 nem de sua hipótese posterior de vanishing do host: a objeção atinge o Lema 5.8, que não exige âncora nem vanishing positivo do host, apenas (C1)–(C4) uniformemente.

A objeção permanece **condicional à identificação geométrica** da família residual com o estado all-positive de (Q_ho). O cálculo algébrico da recorrência e a conversão para a base (1,x) foram reproduzidos no nosso verificador; a derivação da recorrência a partir do diagrama específico do trevo ainda precisa ser refeita diretamente por nós. A auditoria externa de Barnett fornece a recorrência, os valores iniciais e a identificação proposta, mas isso ainda é evidência externa, não derivação geométrica própria.

A aritmética do limiar (22) está correta sob a definição do artigo. A correção anterior que reduzia (B_{host}) em dois foi incorreta.

## 7. Evidência externa específica contra G2 — não confundir texto e figura

A revisão externa de Barnett, feita sobre a versão v1 e as figuras-fonte, afirma que a sequência visual de L=3 termina com os quatro clasp crossings invertidos e a orientação do componente fechado revertida, embora o texto de G2 descreva a transformação como se os quatro clasp crossings permanecessem fixos. A revisão fornece três códigos PD (inicial, endpoint alegado com clasps fixos, endpoint efetivamente desenhado) e um certificado de bracket para o fechamento sem orientação:
- inicial: span 20;
- endpoint com clasps fixos: span 4;
- endpoint da figura: span 20 e bracket igual a (A^6) vezes o inicial.

Nosso script `verify_carmi_cohen_g2_bracket.py` reproduz exatamente os três resultados para os PDs fornecidos. Isso é uma verificação independente da soma de estados, mas **não** uma derivação independente dos PDs a partir das figuras. A revisão externa afirma que seu mapeamento de portos foi lido das imagens e passou checagem de planaridade; ainda não repetimos essa transcrição.

A leitura textual de G2 e a leitura da figura devem permanecer separadas. O texto descreve uma sequência R3/R1/R2 que seria válida se o endpoint preservasse os quatro clasp signs e a orientação. A alegação externa é que a figura não representa esse endpoint: ela muda os quatro clasp signs e a orientação do componente fechado. A discrepância, se a transcrição externa estiver correta, invalida G2 como isotopia relativa à fronteira no cubo orientado especificado.

**Status correto:** objeção específica e quantitativamente certificada para os PDs publicados pela auditoria externa; correspondência figura→PD ainda não revalidada por nós. G2 não deve ser declarado validado só porque a sequência textual parece plausível. Também não deve ser declarado refutado como fato estabelecido por nossa reconstrução até repetirmos a leitura dos portos.

Fonte externa: Caleb Barnett, *Jones unknot detection: a concrete failure in the claimed proof* (31/10/2026), seção 1–2, https://raw.githubusercontent.com/barnettcaleb1/jones-unknot-research/main/archive/outputs/jones-preprint-local-move-audit.txt; revisão de dependências, https://raw.githubusercontent.com/barnettcaleb1/jones-unknot-research/main/archive/work/paper/carmi-cohen-obstruction/claim-review.md.


## 8. Segunda leitura visual independente da sequência G2 (17/12/2026)

Foi aberta diretamente a versão v1 do PDF do arXiv, sem usar os códigos PD da auditoria externa:
- p. 45 impressa: enunciado G2, identificação dos dois cruzamentos residuais extremos z_L,z_R, descrição textual de R3 seguido de R1 em cada extremidade, inserção posterior de um par R2 de sinais (s,-s), e conclusão de isotopia relativa à fronteira.
- p. 46 impressa: ilustração para L=3, com três linhas de desenhos e os rótulos de estado inicial e final.
- p. 47 impressa: G3, G4 (recuperação do twist ordinário por dois smoothings) e G5–G6.

**O que a leitura própria confirma:** o texto de G2 realmente afirma que os quatro sinais de clasp permanecem [s,s;s,s], enquanto o bloco residual termina com L-1 cruzamentos de sinal s e um de sinal -s. A página 45 desenha a sequência R3/R1 nas duas extremidades e o R2 no disco residual. Portanto a objeção não pode ser resumida como “o artigo não descreve movimentos”: a descrição está presente e é específica.

**O que a leitura própria ainda não certifica:** não reconstruímos de forma independente a ordem cíclica dos quatro portos em cada cruzamento nem a orientação do componente fechado ao longo das cinco imagens de p. 46. Uma inspeção visual não substitui um tangle code com convenção explícita de portos e orientação. A afirmação de que o endpoint desenhado troca os quatro clasp signs e reverte a orientação continua sendo, por enquanto, uma objeção externa apoiada na transcrição de Barnett; os PDs publicados por ele não foram usados como se fossem nossos.

**Separação do estado lógico:**
1. A sequência textual R3/R1/R2 é uma proposta de isotopia relativa à fronteira.
2. A verificação decisiva é comparar o tangle orientado inicial e final, mantendo os mesmos quatro clasp coordinates.
3. O teste de bracket por fechamento pode refutar a isotopia relativa à fronteira se os diagramas de fechamento forem transcritos corretamente.
4. O nosso trabalho anterior reproduziu os brackets dos PDs externos, mas não a transcrição figura→PD. Essa distinção permanece obrigatória.

A figura G4 na p. 47 também foi inspecionada. Ela representa a alegação de que suavizar um crossing em cada clasp produz o twist anti-paralelo ordinário. Ainda não foi feita uma reconstrução de portos independente para G4; portanto (C4) não está homologada por esta leitura.

**Resultado desta etapa:** a leitura direta do PDF foi repetida e localizada por página, mas não altera o veredito prudente: G2 e G4 seguem sob auditoria geométrica. Não declarar G2 refutado nem validado até concluir a transcrição independente.


## 9. Auditoria estrutural de G7, G8 e do proxy de smoothing (17/12/2026)

A inspeção direta da p. 48 impressa (PDF, página 47) permite separar a prova do proxy em três passos.

**G7 — redução do twist após smoothing.** O bloco Z tem comprimento ímpar L e cruzamentos consecutivos anti-paralelos. A identidade local de Lemma 6.6 afirma que, em um par adjacente, suavizar um cruzamento e manter o outro é isotópico relativamente à fronteira a manter o primeiro com o sinal transportado oposto e suavizar o segundo. Depois de suavizar um cruzamento de Z, essa identidade faz o cruzamento vizinho nugatório; uma isotopia R1 o remove. Repetindo ao longo do bloco, os L−1 cruzamentos restantes são eliminados como kinks. Como L−1 é par, a conectividade local das quatro extremidades é a mesma do smoothing do seed. Esta é a razão de paridade que sustenta G7; não é uma consequência apenas do número ímpar sem a hipótese anti-paralela e a orientação compatível.

**G5–G6 — cruzamento efetivo.** A construção escolhe uma correspondência RII fixa entre os cruzamentos pareados. Nos estados Z+ e Z−, cada par tem sinais opostos e cancela, deixando um único crossing não pareado. O sinal desse crossing define o sinal do cruzamento efetivo. A prova do proxy depende de a mesma correspondência RII funcionar nos dois estados e de as isotopias serem relativas à fronteira do disco de plantio.

**G8 — duas máquinas.** Se as duas regiões de plantio forem discos disjuntos e todas as isotopias/cancelamentos forem suportados no interior de cada disco, as operações comutam e não alteram o diagrama exterior. Isso justifica a independência geométrica das duas coordenadas efetivas, desde que as hipóteses de disjunção e de suporte local sejam mantidas.

**Lema 6.7 — dependências exatas.** A prova escrita usa: (i) cancelamentos RII fixos de G5–G6 para produzir o crossing efetivo; (ii) a redução de G7 para transportar o smoothing até o seed; (iii) isotopias relativas à fronteira para comutar com qualquer smoothing exterior; (iv) disjunção dos discos para o caso de duas máquinas. A passagem algébrica é coerente com essas hipóteses. A questão ainda não resolvida é a certificação por portos orientados de que os diagramas desenhados satisfazem, em cada estado, exatamente essas hipóteses.

**Veredito desta subauditoria:** não encontramos contradição algébrica em G7/G8 ou na dedução formal do Lema 6.7. Também não os homologamos geometricamente: falta transcrição independente dos diagramas de G5–G7, incluindo a orientação e a correspondência de cada par RII. A principal pendência permanece a verificação de G2 e a realização completa da máquina em G5–G7.


## 10. Auditoria formal das dependências de Proposition 5.12 (17/12/2026)

A releitura linha a linha das pp. 38–48 do PDF v1 permite fixar a ordem lógica correta, sem confundir as hipóteses algébricas (C1)–(C4) com as realizações geométricas (G0)–(G8):

| Bloco | Afirmação geométrica | Papel lógico | Estado da auditoria |
|---|---|---|---|
| G0 | Z é twist anti-paralelo; smoothing de um crossing torna os demais nugatórios | fornece grafo anti-paralelo e redução local | descrição textual e identidade local verificadas; diagrama ainda precisa de portos |
| G1 | estados controlados têm reduções RII/R1 e teto Bhost+5 ou Bhost−1 | certifica overhead 11 | contas de cruzamentos/componentes conferidas; figuras locais pendentes |
| G2 | estados excepcionais all-positive/all-negative colapsam por R3/R1 nas duas pontas; depois inserção de par R2 (s,−s) | remove os dois vértices excepcionais do cubo | sequência textual explícita; verificação independente de portos e sinais de clasp pendente |
| G3 | cada clasp é anti-paralelo | permite aplicar a lei 31 | smoothing local descrito; portos pendentes |
| G4 | suavizar um crossing em cada clasp recupera twist anti-paralelo ordinário | identifica Qρ | alegação explícita; transcrição independente ainda pendente |
| G5–G6 | pareamento RII fixo deixa um crossing efetivo, com sinal ± | produz face de variação genuína de dimensão 1 | descrição explícita; correspondência de cada par RII ainda pendente |
| G7 | smoothing do crossing efetivo é proxy do smoothing do seed | transfere smoothings à topologia do diagrama original | dedução por G0 + paridade ímpar é coerente; precisa validar portos/orientação da figura |
| G8 | discos disjuntos e operações locais independentes | permite produto de duas faces | consequência formal da localidade, condicionada à realização local correta |

### Checagem importante sobre B_host

O PDF define explicitamente (B_{host}=3n+ell-1) para o host pré-plantio **com o seed crossing ainda contado** (p. 24 impressa). A máquina é plantada após suavizar o crossing, mas a contagem auxiliar compensa isso: os diagramas diretamente reduzidos têm (n_Ile n-1+2) e (ell_Ileell+2), dando (B_Ile B_{host}+5); no caso de smoothing residual, (n_{aux}le n-1+4), (ell_{aux}leell+3), dando (B_{aux}le B_{host}+12). Portanto não há contradição aritmética entre “seed smoothed before planting” e “seed still counted in B_host”: são a sombra original de referência e a sombra efetivamente reduzida, respectivamente. A folga +11 é exatamente usada porque (r>B_{host}+11) implica (r+1>B_{host}+12).

### Dependência exata de G7

O Lema 6.6 (p. 48 impressa) registra a identidade relativa à fronteira
[
D(a=0,b=\sigma)\cong D(a=-\sigma,b=0)
]
para crossings adjacentes anti-paralelos. Repetir essa identidade desliza o ponto de smoothing ao longo do twist, transportando os sinais. G7 usa ainda que L é ímpar para que a conectividade local das quatro pontas coincida com a do seed crossing. Assim, o argumento abstrato é coerente: a suavização de um crossing residual pode ser transportada até o seed, e os cruzamentos que ficam no caminho são removidos como kinks. A lacuna que resta é exclusivamente diagramática: conferir que as orientações e a ordem dos portos no desenho são as da hipótese anti-paralela em todos os pares adjacentes.

### Protocolo de transcrição independente (sem reutilizar PD externo)

Para cada frame relevante de G2, G4, G5–G7, a transcrição deverá registrar:
1. quatro portos da fronteira do disco, numerados no sentido anti-horário a partir do porto superior esquerdo;
2. pares de portos conectados por cada arco e orientação (seta de entrada/saída);
3. para cada crossing, ordem cíclica dos quatro semiarcos, ramo over/under e sinal orientado;
4. identificação dos quatro clasp coordinates (y_0,y'_0,y_{L+1},y'_{L+1}) e dos crossings (z_1,ldots,z_L);
5. para cada RII, os dois crossings pareados, os dois ramos comuns e os sinais opostos;
6. para R3, os três strands acompanhados antes/depois; para R1, o arco que forma o kink e o sentido do laço;
7. comparação dos tangle endpoints com os mesmos portos e orientação, antes de qualquer fechamento.

Um bracket de fechamento com valor diferente é certificado de não isotopia relativa à fronteira; igualdade de bracket é apenas condição necessária, não prova de isotopia. Usar pelo menos dois fechamentos independentes e preservar os dados orientados. Não importar os PDs da auditoria externa como se fossem transcrição própria.

**Conclusão desta etapa:** a estrutura lógica e as estimativas de grau de Proposition 5.12 estão agora separadas das pendências visuais. Não foi encontrada falha algébrica nova. O gargalo é a transcrição portuária independente, sobretudo G2 e G4; só depois disso será legítimo homologar G5–G7 e o Lema 6.7.


## 11. Inspeção visual das figuras G2 e G4–G6; correção de B_host (17/12/2026)

### Evidência visual direta

Foram abertas as páginas originais do PDF arXiv:2606.22410v1, impressas 45, 46 e 47 (índices PDF 44, 45 e 46).

- **G2, p. 45:** o desenho apresenta o crossing residual extremo deslizado sobre o strand-semente por R3 e removido por R1. O texto especifica que o procedimento é repetido na extremidade oposta e que, em seguida, se insere um par R2 de sinais (s,−s). A figura confirma a sequência visual R3→R1 em cada ponta; não foi feita ainda uma codificação de tangle orientado que permita certificar cada porto.
- **G2, p. 46:** para L=3, a figura mostra duas aplicações R3, duas aplicações R1 e a inserção final de R2. O estado inicial e o estado final estão desenhados com a mesma fronteira externa. A inspeção visual é compatível com a alegação de isotopia relativa à fronteira, mas não substitui uma prova local com portos numerados.
- **G4, p. 47:** os dois crossings não primados dos clasps são suavizados. O desenho resultante mostra o bloco Z como twist anti-paralelo ordinário entre os dois fios externos. Isso confirma a leitura da construção pretendida; ainda falta certificar formalmente a ordem cíclica e as orientações em cada conexão.
- **G5–G6, p. 47:** o texto fixa um padrão de pareamento RII; em Z+ e Z− cada par deve ter sinais opostos, restando um único crossing não pareado, cujo sinal é positivo ou negativo. A figura é consistente com esse mecanismo, mas ainda não identificamos e registramos individualmente todos os pares RII e seus quatro portos.

**Limite da evidência:** nenhum PD novo foi derivado nesta etapa. Não se reutilizam os PDs da auditoria externa. Assim, não há novo cálculo de bracket nem veredito de falha/sucesso geométrico definitivo para G2–G6.

### Correção explícita da seção 3 sobre B_host

A seção 3 deste documento continha a frase incorreta de que (B_{host}) seria calculado para o host já suavizado. Essa frase fica **retirada**.

A definição inequívoca está na p. 24 impressa, Remark 5.7: se a sombra host **pré-plantio** tem (n) crossings e (ell) componentes, então
[
B_{host}=3n+ell-1.
]
O seed crossing continua contado em (n). Só depois se suaviza o seed para plantar a máquina, com
[
n_0=n-1,qquad ell_0leq ell+1.
]
A máquina adiciona (L+4) crossings e no máximo uma componente fechada adicional; daí
[
n_M=n+L+3,qquad ell_Mleqell+2,
]
e o teto ambiental finito
[
A_Mleq 3(n+L+3)+(ell+2)-1.
]
A compressão usa (\widehat B=B_{host}+11), independente de L. Logo, para o host trevo de diagrama minimal com n=3 e ℓ=1, (B_{host}=9) antes da suavização; o smoothing não autoriza substituir retroativamente n e ℓ na definição de (B_{host}). A leitura externa que comparou grau residual com 22 ainda precisa identificar a mesma máquina e verificar todas as hipóteses do lema; esta correção contábil, isoladamente, não prova nem refuta a objeção residual.

A formulação antiga da seção 3, segundo a qual o host cap já incorporaria (n-1) e (ell+1), é incompatível com a definição explícita da p. 24 e não deve ser reutilizada. A seção 10 e este esclarecimento prevalecem.

### Estado da auditoria após a inspeção

- G2: sequência visual confirmada como descrita; transcrição de portos/orientações e prova relativa à fronteira ainda pendentes.
- G4: transformação visual para twist anti-paralelo identificada; portos ainda pendentes.
- G5–G6: mecanismo RII fixo descrito e visualmente compatível; correspondência crossing-a-crossing ainda pendente.
- Nenhuma nova falha algébrica ou contraexemplo à detecção do unknot foi obtido.


## 12. Reconstrução lógica refinada de G2 e G4–G6 (17/12/2026)

A inspeção em resolução ampliada das pp. 45–47 e a conferência do texto das pp. 38–39 e 44–47 permitem decompor as alegações em subpassos verificáveis.

### G2 — colapso excepcional

Para (s\in\{+,-\}), o estado excepcional tem quatro clasps com sinal s e todos os L crossings de Z com sinal s.

1. Como L≥3, os crossings extremos (z_L,z_R) são distintos.
2. Na extremidade esquerda, o desenho indica um R3 que desloca (z_L) através do strand-semente; o kink resultante é removido por R1.
3. A versão com sinais invertidos é invocada para s=−. O mesmo procedimento é repetido à direita, removendo (z_R).
4. O bloco restante tem L−2 crossings, todos de sinal s.
5. Insere-se um par R2 cancelável de sinais (s,−s). O bloco volta a ter L crossings, agora L−1 de sinal s e um de sinal −s, portanto deixa de ser extremo no cubo.

**O que a figura efetivamente confirma:** a sequência gráfica R3→R1 em cada ponta e a inserção posterior de R2; o exemplo L=3 mostra a configuração inicial e a configuração não excepcional final.

**O que ainda falta:** provar com portos numerados que cada R3 conserva a fronteira orientada, que o arco removido é realmente um kink R1, e que o R2 inserido tem os dois ramos e sinais de cancelamento compatíveis com a orientação. A afirmação de isotopia relativa a ∂Δs é mais forte do que a semelhança visual dos desenhos.

### G4 — recuperação do twist ordinário

A face ρ fixa y0=0 e yL+1=0, deixando os outros dois sinais dos clasps como especificados no artigo. O desenho da p.47 mostra que, após essas duas suavizações, o bloco Z fica entre os dois fios externos como twist anti-paralelo ordinário.

A checagem correta não é apenas contar crossings: deve-se comparar o tangle orientado resultante com o twist padrão, mantendo fixos os quatro portos da região de plantio. O desenho fornece evidência visual da conectividade pretendida, mas não enumera os quatro portos nem prova explicitamente que a identificação é relativa à fronteira. Portanto G4 continua **visualmente compatível, não geometricamente homologado**.

### G5–G6 — faces de sinal residual

O artigo fixa um padrão de pareamento RII no diagrama. Em cada um dos estados Z+ e Z−:
- cada par escolhido deve ter sinais opostos e cancelar por RII;
- exatamente um crossing deve permanecer;
- os diagramas reduzidos devem ser idênticos fora do sinal desse crossing;
- o crossing remanescente deve ser positivo em Z+ e negativo em Z−.

Se essas quatro condições forem verificadas, G5 dá a redução a um crossing efetivo e G6 identifica a face residual com um cubo genuíno de dimensão um. A afirmação D(ρ,Z◦) ≅ D exige ainda que o sinal sobrevivente coincida com o crossing-semente original.

**Ponto metodológico:** verificar apenas que os pares têm sinais opostos não basta. Um movimento RII exige também a configuração geométrica dos dois arcos e a orientação local adequada; além disso, o mesmo pareamento deve funcionar nos dois estados. A figura da p.47 sugere esse padrão, mas a transcrição cruzamento-a-cruzamento ainda não foi concluída.

### Consequência para G7 e para o Lema 6.7

G7 só pode ser aplicado depois de G4–G6 fornecerem um twist anti-paralelo e um crossing efetivo bem definidos. O smoothing-slide do Lema 6.6 transporta o smoothing ao longo do twist, mas não corrige uma identificação errada dos portos nem um pareamento RII inválido. Assim, a ordem rigorosa de homologação é G4 → G5/G6 → G7 → Lema 6.7. G8 é uma consequência de suporte em discos disjuntos depois que cada máquina local tiver sido validada.

### Veredito desta etapa

- G2: sequência de movimentos e contabilidade L→L−2→L entendidas; portos/orientações ainda não certificados.
- G4: conectividade do twist anti-paralelo visualmente identificada; equivalência relativa à fronteira pendente.
- G5–G6: critério exato de redução a um crossing isolado formalizado; pareamento geométrico ainda pendente.
- Nenhum novo cálculo de bracket foi feito, porque ainda não existe uma transcrição independente confiável dos tangles.
- Nenhuma refutação do teorema de detecção do unknot foi obtida. A auditoria permanece focada na validade da construção geométrica usada pelo preprint.

Fontes primárias: arXiv:2606.22410v1, Proposition 5.12 (pp.38–39), desenvolvimento de G2 (pp.44–45), G3–G7 (pp.46–47).


## 13. Certificado combinatório mínimo para G4–G6 (17/12/2026)

Esta seção fixa o formato de evidência que será exigido antes de declarar G4–G6 homologados. Ela não preenche dados que ainda não foram extraídos das figuras.

### 13.1 Tangle orientado com fronteira fixa

Considere o disco de implantação D com quatro portos rotulados ciclicamente p0,p1,p2,p3. Uma transcrição deve conter:
- lista de arcos orientados, cada um com extremos e sequência de crossings visitados;
- para cada crossing c, os dois ramos, qual está over, a ordem cíclica dos quatro semiarcos e o sinal orientado ε(c)∈{+1,−1};
- identificação dos segmentos de arco entre crossings;
- indicação explícita das regiões bigonais vazias.

A ordem cíclica local não pode ser inferida apenas da palavra de Gauss: deve vir do desenho planar ou de reconstrução planar independente. A orientação de cada ramo e a convenção de sinal devem ser declaradas uma vez e mantidas nos dois estados.

### 13.2 Testemunho de um cancelamento RII

Um par ci,cj só será aceito como RII se o registro demonstrar simultaneamente:
1. os mesmos dois ramos locais participam dos dois crossings;
2. esses ramos delimitam dois lados de um bigon sem crossings ou vértices adicionais;
3. o mesmo ramo é over nos dois crossings;
4. os sinais orientados são opostos: ε(ci)=−ε(cj);
5. a remoção do bigon não altera os quatro portos externos nem a orientação dos fios.

A condição 4 isolada não implica RII. A condição 3 também deve ser lida junto com a ordem dos ramos no bigon; sinais opostos sem bigon demonstrado não bastam.

### 13.3 Comparação entre Z+ e Z−

Para cada par RII, usar os mesmos identificadores de ramos e crossings nos dois estados. O certificado de G5 deve fornecer uma bijeção explícita dos pares cancelados em Z+ para os pares cancelados em Z−, preservando os ramos participantes e a posição relativa ao contorno.

Depois dos cancelamentos, deve restar exatamente um crossing c* em cada estado. G6 exige:
- mesma conectividade orientada fora do disco de c*;
- mesmo par de fios em c*;
- mesmos portos e mesmas orientações de fronteira;
- sinais opostos de c* nos dois estados;
- identificação documentada de c* com o seed crossing, se a conclusão usada for D(ρ,Z°) ≅ D.

Se algum par RII muda entre Z+ e Z−, ou se o crossing remanescente não é o seed, a inferência de uma face de crossing genuína precisa ser reavaliada.

### 13.4 Tabela de transcrição a preencher

| Estado | Crossing/par | Ramos | Over | Sinal | Bigon vazio | Ação |
|---|---|---|---|---|---|---|
| Z+ | par 1: c?,c? | a?,b? | a?/b? | +/− | sim/não | RII / rejeitar |
| Z+ | par 2: c?,c? | a?,b? | a?/b? | +/− | sim/não | RII / rejeitar |
| Z+ | residual c* | a?,b? | a?/b? | +/− | — | manter |
| Z− | par 1: c?,c? | a?,b? | a?/b? | +/− | sim/não | RII / rejeitar |
| Z− | par 2: c?,c? | a?,b? | a?/b? | +/− | sim/não | RII / rejeitar |
| Z− | residual c* | a?,b? | a?/b? | +/− | — | manter |

As interrogações são campos deliberadamente não preenchidos; não são valores inferidos.

### 13.5 Regra de decisão

- Aceitar G4 somente após provar equivalência de tangles orientados relativa aos quatro portos.
- Aceitar G5 somente se todos os pares RII passarem os cinco critérios em ambos os estados e houver bijeção do pareamento.
- Aceitar G6 somente se a redução deixar exatamente o crossing seed, com o restante do tangle idêntico relativamente à fronteira.
- Suspender se a figura não permitir decidir ordem cíclica, over/under, bigon vazio ou orientação. Não substituir a falta de dado por igualdade de bracket.

**Resultado desta etapa:** foi especificado um certificado finito e auditável para os cancelamentos. Ainda não há transcrição suficiente das figuras para preencher a tabela; portanto G4–G6 permanecem não homologados. Esta formalização é um protocolo de verificação, não uma nova prova da Proposition 5.12.


## 14. Verificador de consistência para certificados RII orientados

Foi criado `scripts/verify_oriented_rii_certificate.py` e sua suíte `scripts/tests/test_oriented_rii_certificate.py`, com workflow dedicado `.github/workflows/verify-oriented-rii-certificate.yml`.

O verificador recebe, para cada estado Z+ e Z−, pares de crossings, identificadores dos dois ramos, overstrand, sinais, confirmação de bigon vazio, preservação da fronteira, crossing residual, par de ramos residual e assinatura orientada dos quatro portos. Ele verifica:
- dois crossings e dois ramos distintos por par;
- overstrand pertencente ao par de ramos;
- sinais opostos;
- bigon vazio e preservação de fronteira declarados;
- mesmo pareamento entre Z+ e Z−;
- mesma identidade e mesmos ramos para o crossing residual;
- sinais opostos no crossing residual e mesma assinatura orientada da fronteira.

**Limite lógico:** o programa verifica a consistência interna dos dados fornecidos. Não deduz bigons vazios, ordem cíclica planar, over/under ou sinais a partir das figuras; esses campos continuam exigindo transcrição e prova geométrica independente. Portanto, um teste positivo futuro será um certificado de consistência dos dados, não uma prova autônoma de G4–G6.

Quatro testes unitários foram preparados: caso consistente, bigon não certificado, pareamento divergente e fronteira incompatível. O workflow está ativo no GitHub, mas ainda não há execução CI confirmada nesta etapa.

Commits:
- verificador: `b16a300d68592ef69e9852ff21f75591b8659fd2`;
- testes: `c1931e8433e83f84c410614244e33f70969cba2b`;
- workflow: `d20ff4434a9bfdf55c2a5e587e9765253e8dd0c4`.


## 15. Fortalecimento do verificador: disjunção dos cancelamentos e fronteira

A primeira versão verificava cada par isoladamente, mas não impedia que um mesmo crossing fosse reutilizado em dois pares RII, nem que o crossing residual fosse simultaneamente removido. Isso seria uma inconsistência combinatória relevante para qualquer alegação de redução.

A versão atual acrescenta `validate_state`, que exige:
- assinatura da fronteira com exatamente quatro portos distintos;
- dois ramos distintos no crossing residual;
- sinal residual pertencente a {−1,+1};
- disjunção dos conjuntos de crossings dos diferentes pares RII;
- crossing residual fora de todos os pares removidos.

Foram adicionados três testes negativos: reutilização de crossing em dois pares, crossing residual também removido e assinatura com número incorreto de portos.

**Resultado:** o verificador agora detecta essas inconsistências internas adicionais. Ainda não demonstra que a transcrição planar corresponde à figura original. O campo “bigon vazio” continua sendo uma premissa de entrada que requer testemunho geométrico.

Commits desta ampliação:
- `44e72ce77200d8bdcc75f04a110f04a9d12268a6` — validação de disjunção e fronteira;
- `62520a63a1534640109cd960eb06f7c71fc3861d` — três testes de regressão.

A consulta ao estado do commit não retornou status ou execução Actions; portanto não declaro CI executada nem aprovada. O clone local também não pôde ser feito por indisponibilidade de resolução de `github.com` no ambiente de execução. A validação executável permanece pendente.


## 16. Lema condicional de comutação: cancelamentos RII e smoothing

É possível isolar uma parte de G7 sem assumir que as figuras de G4–G6 já foram validadas.

**Lema.** Sejam (T,T') dois tangles orientados no mesmo disco, com a mesma fronteira orientada. Suponha que (T') é obtido de (T) por uma sequência finita de remoções RII cujos discos de suporte são disjuntos do disco local de um crossing (z) que permanece. Então a equivalência relativa à fronteira induz uma equivalência entre os smoothings orientados em (z):
[
operatorname{Sm}_z(T)simeq operatorname{Sm}_{z'}(T').
]

**Demonstração.** Cada remoção RII é uma isotopia relativa à fronteira, suportada em um disco (B_i). Como (B_i) é disjunto do disco (B_z) que contém (z), a isotopia é a identidade em uma vizinhança de (B_z). Portanto, a operação local de smoothing em (B_z) pode ser aplicada antes ou depois da isotopia, sem alterar a configuração local nem a orientação dos quatro semiarcos de (z). Compondo as isotopias, obtém-se a equivalência relativa à fronteira dos diagramas suavizados. (square)

**Aplicação limitada a G5–G7.** Se G5–G6 forem certificados por cancelamentos RII fixos, disjuntos do crossing residual sobrevivente, o smoothing desse crossing efetivo pode ser transportado através dos cancelamentos sem ambiguidade local. Isso justifica somente a primeira passagem “smooth e depois desfaz RII” usada no argumento de G7.

Ainda falta provar que, no bloco anti-paralelo original, o smoothing residual pode ser deslizado até o seed crossing por uma sequência válida de nugatory R1, com o sinal transportado corretamente (Lema 6.6). E, sobretudo, ainda falta demonstrar que os cancelamentos RII desenhados satisfazem as hipóteses do lema. Logo, o resultado é **condicional** e não homologa G5–G7.

### Condições de falha que ficam explícitas

O lema não se aplica se:
- algum disco RII intersecta o disco do crossing suavizado;
- o crossing residual é removido ou trocado durante o pareamento;
- a equivalência não preserva a fronteira orientada;
- a operação de smoothing usada nos dois lados não respeita a mesma orientação local.

A utilidade é separar uma questão formal já resolvida (comutação de operações em suportes disjuntos) da questão geométrica ainda aberta (verificar os suportes e os portos na figura original).


## 17. Critério rigoroso para o smoothing-slide no bloco anti-paralelo

A frase “depois do smoothing, os crossings restantes são nugatory e podem ser removidos por R1” contém duas afirmações distintas: (i) cada crossing restante realmente delimita um monogon admissível no diagrama corrente; (ii) a remoção sucessiva desses monogons termina no diagrama do host com o seed suavizado. A paridade ímpar do comprimento, por si só, não demonstra nenhuma das duas.

### Definição — certificado de peelabilidade por R1

Seja (D) um diagrama orientado e (z) um crossing marcado. Um certificado de peelabilidade de (D) após smoothing em (z) é uma sequência finita
[
D_0=operatorname{Sm}_z(D),quad
D_{j+1}=D_jsetminus 	ext{(um monogon R1 em }c_j	ext{)},quad
j=0,ldots,r-1,
]
tal que:
1. cada (c_j) é um crossing ainda presente em (D_j);
2. existe um disco (B_j) cuja fronteira intersecta o diagrama apenas nos dois pontos do ramo que forma o monogon, e o interior de (B_j) não contém outros crossings nem arcos do diagrama;
3. a remoção é um movimento Reidemeister I realizado dentro de (B_j), preservando os dados fora de (B_j);
4. nenhum (c_j) é o crossing (z), que já foi suavizado;
5. o diagrama final (D_r) é explicitamente identificado com o diagrama de referência (por exemplo, o host com o seed crossing suavizado), relativamente à fronteira do disco de implantação.

### Lema — redução condicionada por monogons

Se existe tal certificado, então
[
operatorname{Sm}_z(D)simeq D_r
]
por isotopia ambiente do link representado, mantendo fixa a região externa ao disco de implantação.

**Demonstração.** Para cada índice (j), a condição 2 identifica um disco de suporte de um movimento R1. Pela condição 3, (D_j) e (D_{j+1}) representam links isotópicos, com a isotopia suportada em (B_j). A composição finita dessas isotopias fornece (D_0simeq D_r). Como todos os discos estão dentro do disco de implantação, a isotopia é identidade fora dele. A condição 5 identifica o resultado final com o diagrama de referência. (square)

### O que o lema não prova

O lema não demonstra que o certificado existe. Em particular:
- “os crossings são nugatory” não pode ser inferido apenas de o bloco ter comprimento ímpar;
- monogons que aparecem apenas depois de remover outros crossings exigem uma ordem de remoção explícita;
- a orientação dos arcos deve continuar compatível em cada etapa;
- o último diagrama deve coincidir com o host suavizado, não apenas ter o mesmo número de crossings;
- uma sequência de R1 não pode corrigir uma falha anterior de equivalência de tangles em G4–G6.

### Dados necessários para homologar o Lema 6.6 no artigo

Para cada estado e para cada crossing residual suavizado, a transcrição deve fornecer:
1. identificador do crossing suavizado e escolha explícita do smoothing orientado;
2. lista ordenada (c_1,ldots,c_r) dos crossings removidos;
3. para cada (c_j), os dois segmentos que formam o monogon e a região planar que o delimita;
4. prova de que o interior dessa região não contém outros trechos do diagrama corrente;
5. confirmação de que os movimentos anteriores não alteram o monogon ainda não removido;
6. identificação planar/orientada do diagrama final com o host suavizado, preservando os quatro portos.

**Conclusão desta etapa:** a implicação “certificado de monogons R1 (Rightarrow) smoothing-slide” está demonstrada. A existência do certificado para o bloco anti-paralelo de Carmi–Cohen continua em aberto; não homologamos o Lema 6.6 nem a aplicação do Lema 6.7.


## 18. Verificador de certificados de peelabilidade por Reidemeister I

Foi implementado um verificador independente para a etapa R1 do smoothing-slide. O formato de entrada registra:
- diagrama inicial e crossing suavizado;
- lista ordenada dos crossings removidos;
- para cada remoção, arco do monogon, número de interseções da fronteira do disco, crossings e arcos interiores;
- declaração de movimento R1 local, invariância fora do disco e preservação da orientação;
- diagrama final, diagrama-alvo (host suavizado), conjunto de crossings do alvo e assinatura orientada dos quatro portos.

O verificador rejeita, entre outras inconsistências, discos cuja fronteira não tenha exatamente duas interseções com o diagrama, interiores contendo crossings/arcos adicionais, tentativa de remover o crossing já suavizado, remoção duplicada, conjunto final de crossings incorreto e ausência de identificação do diagrama final com o host.

Arquivos:
- `scripts/verify_r1_peelability_certificate.py`
- `scripts/tests/test_r1_peelability_certificate.py`
- `.github/workflows/verify-r1-peelability-certificate.yml`

Foram preparados 11 testes: um caso positivo sintético e dez casos negativos (fronteira, interior, localidade, orientação, crossing suavizado, duplicação, conjunto final, identificação do alvo e portos). O verificador checa a consistência dos dados transcritos; não encontra monogons automaticamente, não reconstrói o embedding planar e não prova que a figura do artigo satisfaz as declarações de entrada. Portanto, a geometria do Lema 6.6 continua pendente.


### Resultado da CI do verificador R1

O workflow `Verify R1 peelability certificate consistency` executou com sucesso: run `50140936152`, job `154612874217`. O log confirma **11 testes executados, todos aprovados**. Isso homologa apenas o comportamento do verificador sobre certificados sintéticos; não valida a existência dos monogons no diagrama de Carmi–Cohen nem o Lema 6.6.


## 19. Reinspeção visual independente das figuras G2 (17/12/2026)

A cópia integral v1 do manuscrito foi aberta novamente em uma fonte pública alternativa (PDF de 62 páginas). A página impressa 45 foi inspecionada como imagem em alta resolução, não apenas por extração de texto. Ela mostra explicitamente:

1. o estado excepcional com os quatro clasp coordinates iguais a \(s\) e o bloco residual \(Z=(s)^L\);
2. dois crossings terminais distintos \(z_L,z_R\), destacados nas extremidades;
3. no extremo esquerdo, um R3 que desliza \(z_L\) através do seed strand, seguido de R1 que o remove;
4. a mesma sequência no extremo direito;
5. inserção posterior de um par R2 com sinais \((s,-s)\), restaurando o comprimento \(L\) e deixando um crossing residual com sinal oposto.

A página impressa 46 foi inspecionada como imagem para o exemplo \(L=3\). A sequência desenhada é compatível, em nível esquemático, com dois R3, dois R1 e um R2. As setas de orientação e os quatro ramos do seed são visíveis, mas a figura não fornece uma codificação combinatória explícita (ordem cíclica completa dos semiarcos, identificadores de todos os segmentos e correspondência inequívoca dos quatro portos antes/depois). Não é seguro converter o desenho em um certificado RII/R1 sem fixar convenções de leitura e transcrever cada arco.

### Resultado da reinspeção

- **Confirmado visualmente:** a sequência de tipos de movimento alegada no texto G2 está de fato representada no desenho; não há base para dizer que a figura omite os dois movimentos R3 ou os dois R1.
- **Ainda não certificado:** equivalência de tangles relativa aos quatro portos, preservação da orientação em cada porto, e a alegação de que o estado final pertence ao mesmo cubo de clasp coordinates fixos. O desenho esquemático não substitui uma transcrição planar completa.
- **Sem novo cálculo de bracket:** nenhum PD foi inferido nesta etapa; os códigos PD externos permanecem fora da evidência independente.

### Consequência para o estado lógico

G2 continua **plausível e não refutado**, com a sequência local de movimentos confirmada visualmente em nível de figura. A questão que resta não é a mera presença dos movimentos, mas a equivalência relativa à fronteira e a identificação dos sinais/portos. O verificador RII/R1 continua sendo apenas um validador de certificados fornecidos; não pode preencher essas lacunas a partir da imagem.

Fonte primária consultada: Carmi–Cohen, arXiv:2606.22410v1, p. 45–46 (PDF público de 62 páginas). A cópia consultada mantém a identificação v1 e a data de submissão de 21/06/2026.


## 20. Formato de transcrição orientada de tangle e correção do verificador (17/12/2026)

Foi criado `scripts/verify_oriented_tangle_transcription.py` com testes e workflow próprios. O esquema representa quatro portos em ordem cíclica, cada crossing com quatro semiarcos em ordem cíclica, par superior, sinal e arcos orientados que conectam portos a semiarcos ou semiarcos entre si.

A primeira execução da CI (`50142016777`) falhou no caso sintético positivo: o formato declarado para endpoints de crossing não correspondia à normalização usada internamente. O log foi inspecionado; a falha era do verificador, não uma inconsistência do diagrama de Carmi–Cohen. A implementação foi corrigida para resolver rótulos globais de semiarcos à incidência (crossing, halfedge).

A CI seguinte (`50143254701`), job `154620954927`, concluiu com sucesso: **6 testes aprovados**. Commit da correção: `c955ffeebb8ad24e87df09cbcb5eeaf50c7c70f5`.

**Limite:** o esquema e a CI validam a consistência interna de uma transcrição fornecida. Não inferem ordem cíclica, portos, sinais, sobrecruzamentos nem orientação a partir da figura. Nenhuma transcrição real das páginas 45–47 foi preenchida. G2/G4–G6 permanecem sem homologação geométrica.


## 11. Reauditoria comparativa das páginas 45–46 e do certificado externo (17/12/2026)

**Fonte primária reaberta nesta sessão:** Carmi–Cohen, arXiv:2606.22410v1, PDF, páginas impressas 45–46 (páginas PDF 44–45). As duas páginas foram novamente abertas como imagens, além da leitura textual extraída do PDF.

### 11.1 O que a fonte primária efetivamente afirma

Na p. 45, o texto especifica o estado excepcional
\[
\Xi_s=([s,s;s,s];Z=\{s\}^{L}),
\]
afirma que os dois crossings residuais extremos são distintos para L≥3 e descreve R3 seguido de R1 em cada extremidade, preservando a fronteira do disco de plantio. Depois insere um par R2 de sinais (s,−s), mantendo os quatro sinais de clasp e convertendo o bloco residual em uma palavra não homogênea.

Na p. 46, a ilustração L=3 apresenta três linhas: estado inicial, resultado após 2×R3 e 2×R1, e resultado após R2. A legenda final escreve o residual como (−s,s,s), enquanto o texto geral permite reindexação para (s,s,−s). Essa diferença de ordem, isoladamente, não é contradição: exige fixar a orientação do eixo e a convenção de enumeração.

### 11.2 Comparação com a objeção de Barnett

A auditoria externa de Caleb Barnett, datada de 31/10/2026, afirma que a figura final efetivamente desenhada altera os quatro clasp crossings e reverte as setas do componente fechado. Ela fornece três códigos PD: diagrama inicial, endpoint hipotético com clasps fixos e endpoint que afirma corresponder à figura final. Para esses códigos, apresenta brackets de Kauffman com spans 20, 4 e 20, respectivamente; o bracket do endpoint figurado é A^6 vezes o inicial.

A consequência matemática condicional é forte: se os códigos PD realmente representam as figuras indicadas, o endpoint com clasps fixos não pode ser isotópico ao inicial, pois o span do bracket de Kauffman é invariante sob movimentos de Reidemeister. O fechamento usado é não orientado; uma isotopia relativa à fronteira orientada implicaria uma isotopia não orientada após esse fechamento. Logo, a discrepância seria suficiente para invalidar a isotopia relativa à fronteira alegada em G2.

### 11.3 O que foi e o que não foi reproduzido nesta reauditoria

- **Reproduzido diretamente da fonte:** texto e imagens das pp. 45–46, sequência declarada de movimentos, estado inicial e palavra residual final.
- **Conferido como código do projeto:** o script `scripts/verify_carmi_cohen_g2_bracket.py` enumera exatamente os 128 estados dos três PDs fornecidos e reproduz os polinômios/span registrados na auditoria externa.
- **Não reproduzido independentemente:** a leitura de cada porto, a ordem cíclica, os over/under e a conversão das cinco imagens da p. 46 em nossos próprios PDs. Os PDs existentes no script são explicitamente os códigos fornecidos pela auditoria externa; não são uma transcrição nossa.
- **Não concluído:** a correspondência figura→PD e, portanto, a refutação geométrica independente de G2.

### 11.4 Protocolo para a próxima etapa

1. Fixar uma convenção gráfica única: orientação do plano, numeração dos quatro portos externos, orientação de cada strand e regra de sinal.
2. Transcrever separadamente os cinco painéis \(\omega_1,\ldots,\omega_5\), sem consultar os PDs externos durante a primeira passagem.
3. Registrar, em cada crossing, os quatro semiarcos na ordem cíclica e a relação over/under; rastrear cada arco entre crossings e portos.
4. Verificar a planaridade e a consistência de incidências do PD obtido.
5. Só então comparar a transcrição própria com os três PDs externos e calcular o bracket por uma segunda implementação independente.
6. Se houver divergência, localizar o primeiro porto/ramo em que as leituras diferem; não ajustar a transcrição para forçar concordância com qualquer conclusão.
7. Manter separadas as conclusões: (a) fidelidade da transcrição, (b) diferença de invariantes dos fechamentos, (c) consequência para a isotopia relativa à fronteira, (d) alcance lógico para a Proposição 5.12 e para o teorema principal.

### 11.5 Estado atualizado

**G2 permanece sob objeção séria e não homologado.** A fonte primária foi reaberta e a objeção externa foi comparada com o texto e a ilustração. O cálculo algébrico dos PDs externos é reproduzido pelo script do projeto, mas a transcrição geométrica independente continua pendente. Não declarar G2 validado; tampouco declarar a objeção como reconstrução própria concluída.

**Referências consultadas nesta reauditoria**
- Carmi, Avishy; Cohen, Eliahu. *On trivial Jones–Vassiliev polynomials*. arXiv:2606.22410v1 (21 jun. 2026), pp. 45–46. https://arxiv.org/pdf/2606.22410
- Barnett, Caleb. *Jones unknot detection: a concrete failure in the claimed proof*. Auditoria de Carmi–Cohen v1, 31 out. 2026, seções 1–2. https://raw.githubusercontent.com/barnettcaleb1/jones-unknot-research/main/archive/outputs/jones-preprint-local-move-audit.txt
