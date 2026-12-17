# Auditoria crítica da compressão de grau no preprint Carmi–Cohen (v1)

**Objeto:** Avishy Carmi e Eliahu Cohen, *On trivial Jones--Vassiliev polynomials*, arXiv:2606.22410v1.  
**Estado:** objeção externa reproduzida no nível algébrico; identificação geométrica do diagrama ainda pendente; não é contraexemplo à conjectura de detecção do unknot.

## 1. Escopo lógico

Uma auditoria pública de Caleb Barnett, preparada em 03/11/2026, aponta uma incompatibilidade na cadeia intermediária que combina Proposition 5.12, Theorem 5.6 e Lemma 5.8 do manuscrito v1. O alvo é a alegação de que, para um hospedeiro de três cruzamentos fixo, o cubo ordinário de torções residuais teria grau Jones–Vassiliev uniformemente limitado, independentemente do comprimento ímpar (L).

A auditoria não afirma que o teorema principal é falso. Afirma que o pacote intermediário, com a quantificação universal indicada, não pode ser correto se a família de torções residuais estiver identificada como descrita.

## 2. Convenções e recorrência

Usa-se a base livre (mathbb Z[p]{1,x}), com
[
p=x-x^{-1},qquad x^2=px+1,
]
e a forma única (V=A(p)+xB(p)). O grau (deg_p V) é o máximo dos graus de (A) e (B).

A auditoria externa apresenta, para a família residual anti-paralela marcada no diagrama do trevo:
[
V_1=x^2+x^6-x^8,
qquad C(x)=x^2-x^4+x^6-x^8,
]
e, para (L) ímpar,
[
V_L=x^4V_{L-2}+C(x).
]
Iterando, com (L=2m+1):
[
V_L=x^{4m}(x^2+x^6-x^8)
+C(x)sum_{j=0}^{m-1}x^{4j}.
]

O primeiro termo tem termo líder único (-x^{4m+8}=-x^{2L+6}). Os demais termos têm grau em (x) estritamente menor.

## 3. Verificação algébrica independente nesta pesquisa

Foi implementada uma conversão exata de potências de (x) para a base (1,x), usando apenas a relação (x^2=px+1), com coeficientes inteiros. Para (L=1,3,5,23), a rotina retorna:
[
deg_p V_L=7,11,15,51
]
respectivamente, e o coeficiente (b_{deg_p V_L}=-1) em cada caso.

A expressão fechada dá, em geral, (deg_p V_L=2L+5), pois o termo (x^N), para (Ngeq1), tem coeficiente de (x) monômio líder de grau (N-1) na base (1,x), enquanto a parte escalar tem grau menor.

Para (L=23):
[
deg_p V_{23}=51,qquad b_{51}=-1.
]

Esta reprodução confirma a aritmética da conversão e a consequência da recorrência. Não verifica, por si só, a leitura das figuras ou a identificação do diagrama geométrico.

## 4. Conflito com o pacote intermediário alegado

Segundo a análise de dependências externa:
- o hospedeiro pré-plantio é o diagrama mínimo do trevo, com (n=3) cruzamentos e uma componente;
- a estimativa ordinária de partida é (B_{host}=3n+ell-1=9);
- o overhead alegado da máquina é 11, logo (widehat B=20);
- Theorem 5.6 e Lemma 5.8 combinados implicariam um teto uniforme (22) para o cubo residual ordinário;
- o estado extremo all-positive de comprimento (L=23) pertence ao cubo e, pela recorrência, tem grau 51.

Se todas essas identificações e quantificações estiverem corretas, (51>22) contradiz a estimativa uniforme. O conflito é com o pacote intermediário universal, não com o resultado final isoladamente.

## 5. Limites e pendências essenciais

1. A recorrência algébrica foi reproduzida; a leitura independente do diagrama anti-paralelo marcado e dos seus portos ainda não foi concluída.
2. A auditoria externa declara que não verificou independentemente a reconstrução geométrica do diagrama do trevo para a recorrência.
3. Não se deve afirmar que Theorem 5.6 foi refutado com todas as hipóteses satisfeitas: é necessário estabelecer precisamente que a família pertence à classe geométrica e ao cubo quantificado.
4. Uma segunda auditoria externa reporta possível falha de G2 em Proposition 5.12, envolvendo inversão dos quatro clasp crossings e orientação do componente fechado. Isso requer reconstrução própria do PD e soma de estados antes de qualquer conclusão.
5. Não foi produzido nó não trivial com Jones igual a 1.
6. Não foi provado que a conjectura de detecção do unknot é falsa.
7. Não se conclui que nenhum argumento alternativo possa provar o teorema.

## 6. Estado científico adotado

- **Reproduzido:** recorrência de Laurent apresentada pela auditoria e conversão para a base (1,x), incluindo (L=23), (deg_p=51), (b_{51}=-1).
- **Objeção condicional:** incompatibilidade com o teto residual uniforme 22, se a identificação geométrica e os quantificadores estiverem corretos.
- **Pendente:** reconstrução diagramática independente e verificação das hipóteses geométricas de Proposition 5.12.
- **Não demonstrado:** falsidade da conjectura de Jones; existência de contraexemplo; refutação isolada do teorema principal.
- **Status do preprint:** alegação de solução sob auditoria crítica, não homologada neste projeto.

## Fontes

- Carmi–Cohen, arXiv:2606.22410v1, https://arxiv.org/abs/2606.22410.
- Caleb Barnett, *Carmi–Cohen obstruction: exact claim and dependency review* (03/11/2026), https://raw.githubusercontent.com/barnettcaleb1/jones-unknot-research/main/archive/work/paper/carmi-cohen-obstruction/claim-review.md.
- Caleb Barnett, *Jones unknot detection: a concrete failure in the claimed proof* (31/10/2026), https://raw.githubusercontent.com/barnettcaleb1/jones-unknot-research/main/archive/outputs/jones-preprint-local-move-audit.txt.

As duas últimas são auditorias externas independentes no sentido de serem produzidas fora deste repositório, mas não equivalem a revisão por pares nem a confirmação por especialista independente.


## 7. Verificação independente do certificado de bracket associado a G2

Foi implementado um segundo verificador, separado da recorrência residual, para os três códigos PD de sete cruzamentos transcritos na auditoria externa de G2. O programa enumera os (2^7=128) estados de suavização, conta exatamente os círculos e soma os pesos em (mathbb Z[A,A^{-1}]), na convenção (delta=-A^2-A^{-2}), (langleigcircangle=1).

Resultados reproduzidos:
[
egin{aligned}
langle D_{ini}angle={}&A^{-15}-A^{-11}+2A^{-7}-A^{-3}+2A-A^5,\
langle D_{fix}angle={}&A^{-5}+A^{-1},\
langle D_{fig}angle={}&A^{-9}-A^{-5}+2A^{-1}-A^3+2A^7-A^{11}.
end{aligned}
]
Os spans são, respectivamente, 20, 4 e 20. Além disso,
[
langle D_{fig}angle=A^6langle D_{ini}angle.
]

Como o span do bracket é preservado por movimentos de Reidemeister (a normalização de Jones só introduz fator monomial), os dois primeiros códigos não representam fechamentos isotópicos. O terceiro é compatível com o efeito de fator monomial indicado pela auditoria.

**O que foi independentemente confirmado:** a incidência dos rótulos nos três PDs, a enumeração de todos os 128 estados, os três polinômios e os spans.

**O que permanece como entrada não revalidada por nós:** a transcrição dos portos e da ordem cíclica das figuras originais do manuscrito para os três códigos PD. Portanto, a conclusão geométrica sobre G2 é condicional à fidelidade dessa transcrição. A aritmética não substitui a leitura direta das figuras.

CI específica: workflow `50135355763`, job `154593294761`, sucesso em todas as etapas e testes.

Arquivos do verificador:
- `scripts/verify_carmi_cohen_g2_bracket.py`
- `scripts/tests/test_carmi_cohen_g2_bracket.py`
- `.github/workflows/verify-carmi-cohen-g2-bracket.yml`

## 8. Estado atualizado da auditoria

A evidência agora é mais forte do que a objeção de grau isolada: há uma incompatibilidade explícita entre o fechamento inicial e o endpoint que G2 afirma obter mantendo fixos os quatro clasp crossings, segundo os códigos PD auditados. Contudo, a origem geométrica desses códigos ainda requer conferência direta com as figuras do PDF original.

Formulação permitida: **“O certificado de bracket reproduzido detecta que o PD do endpoint fixo-clasp alegado não é equivalente ao PD inicial; se a transcrição das figuras estiver correta, G2 falha como isotopia relativa à fronteira.”**

Formulações ainda não permitidas: “a conjectura de Jones é falsa”, “há um contraexemplo”, ou “o teorema principal foi refutado”.


## 9. Correção metodológica posterior — G2 não está refutado nesta pesquisa

A conclusão da seção 8 que sugeria falha de G2 está **retirada**. O verificador de 128 estados comprova os brackets dos três códigos PD fornecidos, mas a pesquisa não havia derivado independentemente esses códigos das figuras originais. O rótulo `ACTUAL_PICTURED_ENDPOINT` não estava justificado por uma reconstrução de portos e ordem cíclica a partir do PDF.

O PDF integral foi posteriormente obtido. Na página impressa 45, G2 descreve dois movimentos R3 e dois R1, um em cada extremidade, seguidos da inserção de um par R2 cancelável ((s,-s)). A página impressa 46 ilustra o caso L=3. Essas figuras foram inspecionadas, mas ainda não foram convertidas em PDs independentes nesta pesquisa.

Uma revisão externa de dependências afirma explicitamente que a objeção de grau residual não dá, por si só, veredito isolado sobre G2. Assim, a formulação válida é: **G2 permanece sob auditoria; a alegação anterior de sua falha foi prematura.**

A CI `50135355763` continua válida apenas como certificação aritmética dos códigos PD submetidos. Não certifica a transcrição das figuras nem a geometria do movimento. A objeção ao limite uniforme residual continua separada e condicionada à identificação da família.

Ver a correção detalhada em `fundamentals/correcao-auditoria-G2-carmi-cohen-2026-12-17.md`.

## 10. Correção após leitura direta do PDF original (17/12/2026)

Foi consultado o PDF integral de 62 páginas via cópia pública do arXiv. A p. 45 impressa apresenta G2 com dois R3 e dois R1, um em cada extremidade do bloco residual, reduzindo L para L−2; em seguida, insere-se um par R2 com sinais (s,−s), restaurando L e criando um estado não excepcional. A figura da p. 46 ilustra L=3. Não identificamos contradição interna na sequência textual de G2. A auditoria anterior baseada em três códigos PD sem derivação independente não refuta G2 e não deve ser usada como evidência geométrica.

A leitura também exige corrigir a contabilidade do teto:
- (B_{host}=3n+ell-1) para o host após o seed crossing ter sido suavizado;
- (widehat B=B_{host}+11);
- Lemma 5.8 inicializa o residual para (r>widehat B+2=B_{host}+13);
- Theorem 5.10 exige ainda vanishing do host até (widehat B+2) e (L>widehat B+2).

Logo, o número 22 não é um teto universal: depende de um valor específico de (B_{host}). Se o host é obtido suavizando um crossing do diagrama original, n diminui em um e o número de componentes aumenta em um, de modo que o cap cai em dois. A comparação anterior grau 51 > teto 22 foi insuficientemente justificada sem reconstruir o host suavizado e conferir as hipóteses do teorema.

A objeção residual permanece aberta, mas não homologada. G2 permanece sob auditoria, sem falha demonstrada. Documento detalhado: `fundamentals/leitura-direta-G2-e-limites-carmi-cohen-2026-12-17.md`.

## 11. Errata: definição exata de Bhost e alcance da objeção residual

A seção 10 continha uma correção incorreta ao afirmar que (B_{host}) era calculado após suavizar o seed. A seção 5.1.1 do manuscrito diz expressamente que o pre-planting host shadow conta o seed crossing. Assim, para o host trevo mínimo (n=3, ℓ=1), (B_{host}=9), (widehat B=20), e Lemma 5.8 dá o cap residual 22 (vanishing para (r>22)). Não se deve substituir n por n−1 neste cálculo.

A objeção de grau de Barnett tem o escopo correto descrito em sua revisão: a combinação universal de Proposition 5.12, Theorem 5.6 e Lemma 5.8 prediz grau residual no máximo 22 para o cubo residual inteiro no host de três cruzamentos. O cálculo fornecido para a família marcada dá grau (2L+5), portanto 51 em L=23. A hipótese posterior de Theorem 5.10 sobre vanishing do host não é necessária para esta objeção, pois ela já atinge a conclusão do Lema 5.8.

**Limite epistemológico:** nós reproduzimos a aritmética da recorrência e a mudança de base, mas a derivação geométrica da recorrência e a identificação do estado (K_{23}) como vértice all-positive do cubo residual ainda precisam ser refeitas independentemente a partir do diagrama marcado. Logo, temos uma objeção algébrica condicional séria, não uma refutação já homologada de toda a prova.

A fonte externa de revisão identifica separadamente uma possível falha em G2 (mudança dos quatro clasp signs e reversão da orientação do componente fechado). Nosso verificador de bracket reproduz os polinômios para os PDs fornecidos por essa auditoria, mas ainda não derivamos independentemente esses PDs das figuras. Assim, G2 também permanece como objeção externa específica sob conferência, não como falha estabelecida por nossa reconstrução.

## 12. Objeção externa específica a G2: discrepância texto–figura

A revisão externa de Barnett afirma que, na sequência ilustrada para L=3, os quatro clasp crossings mudam de sinal e a orientação do componente fechado é revertida, embora o texto de G2 trate o endpoint como pertencente ao mesmo cubo com clasps fixos. A revisão apresenta três PDs e soma de estados: span 20 no inicial, span 4 no endpoint de clasps fixos e span 20 no endpoint desenhado (bracket multiplicado por (A^6)).

Nosso verificador reproduz a soma de estados dos três PDs. Ainda não derivamos independentemente os PDs das figuras, portanto a correspondência figura→PD permanece dependente da auditoria externa. A sequência textual R3/R1/R2 é plausível como movimento local sob as condições descritas, mas isso não basta se a figura final efetivamente altera sinais/orientação. G2 permanece uma objeção séria sob validação visual independente, não uma falha estabelecida diretamente por nós.

A objeção residual ao cap 22 é uma linha distinta. A revisão externa afirma que ela atinge a conclusão universal do Lema 5.8 antes de qualquer hipótese posterior de âncora do Theorem 5.10. Ambas as linhas impedem, se confirmadas, que o argumento submetido seja aceito tal como está; nenhuma fornece contraexemplo à conjectura de detecção do unknot.

## 13. Explicitação da origem skein da recorrência

A auditoria externa especifica os dados locais da família marcada:
[
V_1=x^2+x^6-x^8,qquad H=-x-x^5,
]
com (H) o smoothing orientado fixo. Na convenção da fonte,
[
x^{-2}V_+-x^2V_-=pV_0
quadLongrightarrowquad
V_+=x^4V_-+x^2pV_0.
]
Se a troca do crossing marcado se reduz por RII ao residual de comprimento L−2, então (V_-=V_{L-2}), (V_0=H), e
[
x^2pH=x^2(x-x^{-1})(-x-x^5)
=x^2-x^4+x^6-x^8=C(x).
]
Logo (V_L=x^4V_{L-2}+C(x)). A identidade Laurent foi adicionada ao verificador e a teste unitário.

A parte algébrica da relação skein está agora reproduzida independentemente. A redução geométrica do diagrama trocado por RII, com preservação do tangle marcado e da orientação, ainda precisa de reconstrução própria. A revisão externa ressalta que a família deve ser definida por diagrama marcado explícito; um crossing arbitrário do braid padrão do trevo não é substituto.
