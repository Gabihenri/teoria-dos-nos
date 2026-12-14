# Estabilidade local de arcos próprios sob perturbações \(C^1\)

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** proposição com prova; resultado padrão de estabilidade de embeddings em dimensão um, formulado aqui para o modelo relativo adotado. Não há alegação de novidade.

## 1. Hipóteses e convenções

Seja \(B^3\subset\mathbb R^3\) uma bola fechada e convexa, com pontos distintos \(p_-,p_+\in\partial B^3\). Seja
\[
a:[0,1]\longrightarrow B^3
\]
um arco suave próprio, isto é, um embedding, com \(a(0)=p_-\), \(a(1)=p_+\) e \(a((0,1))\subset\operatorname{int}(B^3)\).

Fixe \(0<\delta<1/2\). Consideraremos apenas perturbações \(b\) que coincidam com \(a\) nos colares de extremidade:
\[
b(s)=a(s)\quad\text{para }s\in[0,\delta]\cup[1-\delta,1].
\]
Essa condição evita ambiguidades de contato com a fronteira e garante que a isotopia seja estacionária perto dos extremos. Também exigimos que a perturbação não toque a fronteira em pontos interiores do parâmetro.

A norma \(C^1\) usada é
\[
\|b-a\|_{C^1}
=\sup_{s\in[0,1]}\|b(s)-a(s)\|
+\sup_{s\in[0,1]}\|b'(s)-a'(s)\|.
\]

## 2. Proposição — estabilidade \(C^1\)

**Proposição.** Existe \(\varepsilon>0\), dependente do arco \(a\) e dos colares fixados, tal que, para toda aplicação suave \(b:[0,1]\to B^3\) que coincida com \(a\) nos colares, satisfaça \(b((0,1))\subset\operatorname{int}(B^3)\) e
\[
\|b-a\|_{C^1}<\varepsilon,
\]
a aplicação \(b\) também é um arco próprio embutido. Além disso, \(a\) e \(b\) são isotópicos por uma isotopia de arcos que fixa os colares. Consequentemente, são equivalentes na categoria relativa à fronteira adotada neste projeto.

## 3. Demonstração

A prova separa controle local da injetividade e controle global de pares de parâmetros afastados.

### Passo 1 — Derivada não nula e controle local

Como \(a\) é uma imersão e o intervalo é compacto,
\[
m:=\min_{s\in[0,1]}\|a'(s)\|>0.
\]
Escolha \(\varepsilon<m/4\). Se \(\|b-a\|_{C^1}<\varepsilon\), então
\[
\|b'(s)\|\geq \|a'(s)\|-\|b'(s)-a'(s)\|
>m-\varepsilon>0.
\]
O mesmo controle vale para toda a interpolação
\[
a_t=(1-t)a+tb,\qquad 0\leq t\leq1,
\]
pois
\[
\|a_t'-a'\|\leq\|b'-a'\|<\varepsilon.
\]
Logo, todas as \(a_t\) são imersões.

Para obter injetividade local uniformemente em \(t\), use a continuidade uniforme de \(a'\). Para cada \(s_0\), projete \(a_t'\) sobre a direção unitária \(a'(s_0)/\|a'(s_0)\|\). Existe uma vizinhança de \(s_0\), escolhida uniformemente por uma cobertura finita do intervalo, na qual essa projeção permanece estritamente positiva para todo \(t\), desde que \(\varepsilon\) seja reduzido se necessário. Assim, nessa vizinhança a coordenada escalar correspondente é estritamente crescente, o que impede que dois parâmetros distintos suficientemente próximos tenham a mesma imagem.

### Passo 2 — Controle global de pares afastados

Escolha \(\eta>0\) menor que o raio de vizinhança local obtido no Passo 1. O conjunto
\[
C_\eta=\{(s,u)\in[0,1]^2:|s-u|\geq\eta\}
\]
é compacto. Como \(a\) é injetiva,
\[
d_\eta:=\min_{(s,u)\in C_\eta}\|a(s)-a(u)\|>0.
\]
Se \(\|b-a\|_{C^0}<d_\eta/4\), então, para todo \(t\in[0,1]\),
\[
\|a_t(s)-a_t(u)\|
\geq \|a(s)-a(u)\|-2\|a_t-a\|_{C^0}
>d_\eta/2
\]
sempre que \(|s-u|\geq\eta\). Portanto, nenhum par de parâmetros afastados é identificado pela interpolação.

Combinando os Passos 1 e 2, cada \(a_t\) é injetiva e uma imersão. Como o domínio é compacto e \(B^3\) é Hausdorff, cada \(a_t\) é um embedding.

### Passo 3 — Condições de fronteira e isotopia

A interpolação é estacionária nos colares, pois \(a=b\) neles. Portanto, todos os \(a_t\) têm os mesmos extremos e o mesmo comportamento local junto à fronteira; fora dos colares, as imagens permanecem no interior de \(B^3\), já que \(B^3\) é convexo e os pontos correspondentes de \(a\) e \(b\) estão no interior.

Assim, \(a_t\) é uma isotopia suave de arcos próprios, estacionária perto da fronteira. Pelo teorema de extensão de isotopia na versão relativa ao colar, essa isotopia estende-se a uma isotopia ambiente de \(B^3\) que fixa a fronteira ponto a ponto. Logo, \(a\sim_{\partial}b\).

Isso conclui a prova. \(\square\)

## 4. O que a proposição garante — e o que não garante

A proposição fornece uma vizinhança \(C^1\) de cada arco próprio suave, dentro da qual todas as perturbações que respeitam os colares permanecem na mesma classe relativa.

Ela **não** fornece:
- um valor universal de \(\varepsilon\), válido para todos os arcos;
- uma estimativa em função apenas do comprimento do fio;
- estabilidade sob perturbações que movem as extremidades ou alteram os colares;
- estabilidade quando há autointerseções, contato com a fronteira fora dos extremos ou reconexões;
- um limite para o número de cruzamentos de um diagrama projetado.

O parâmetro \(\varepsilon\) depende da geometria do arco, incluindo o mínimo de \(\|a'\|\), o controle de variação da tangente e a separação entre partes não adjacentes.

## 5. Consequência para a dinâmica

Se uma trajetória temporal \(t\mapsto a_t\) é contínua na topologia \(C^1\), permanece no espaço de arcos próprios e respeita os colares fixos, então a classe relativa é constante ao longo do tempo. A proposição mostra, além disso, que essa classe é localmente estável em torno de cada configuração.

Uma mudança de classe exige que a evolução deixe o espaço admissível ou viole as condições de contorno. Em particular, um cruzamento que aparece apenas na projeção não é suficiente para produzir uma mudança topológica.

## 6. Próximas questões

1. Remover a hipótese de colares fixos e substituir por condições geométricas precisas de transversalidade na fronteira.
2. Estudar a versão PL, com controle dos comprimentos e ângulos dos segmentos e prevenção de interseções entre arestas não adjacentes.
3. Investigar se há estimativas explícitas para \(\varepsilon\) em termos de alcance tubular, curvatura e separação mínima.
4. Tratar fios de espessura positiva como tubos, distinguindo a isotopia da linha central da possibilidade de contato entre superfícies.
5. Estender o resultado a tangles com múltiplas componentes e condições de fronteira marcadas.

## 7. Referências matemáticas a verificar na auditoria bibliográfica

A prova usa dois fatos gerais: embeddings compactos são estáveis sob pequenas perturbações \(C^1\), e isotopias de subvariedades próprias estacionárias perto da fronteira admitem extensão ambiente relativa. A versão e as hipóteses exatas do teorema de extensão de isotopia deverão ser conferidas em uma fonte de topologia diferencial antes da publicação formal desta proposição.
