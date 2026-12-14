# Modelo topológico para fios abertos: arcos relativos e tangles

**Autor:** Leandro Sabino dos Santos  
**Data:** 14/12/2026  
**Estado:** formalização de base; não constitui resultado original.

## 1. Convenções de categoria

Trabalharemos inicialmente na categoria suave (embeddings suaves) ou PL (embeddings lineares por partes), sempre em versão *tame*. As duas categorias não devem ser misturadas dentro de uma mesma demonstração sem explicitar a passagem entre elas.

Seja \(B^3\) uma bola fechada tridimensional e \(S^2=\partial B^3\) sua fronteira. Fixem-se dois pontos distintos \(p_-,p_+\in S^2\).

## 2. Definição do espaço de arcos

Um **arco próprio com extremos marcados** é um embedding
\[
a:[0,1]\longrightarrow B^3
\]
tal que
\[
a(0)=p_-,\qquad a(1)=p_+,\qquad
a((0,1))\subset\operatorname{int}(B^3).
\]

Na categoria suave, exige-se também que o arco encontre a fronteira de modo adequado (transversalmente, ou com uma estrutura de colar fixada perto dos extremos). Na categoria PL, exige-se que seja um arco PL próprio.

Denote por
\[
\operatorname{Emb}_{p_-,p_+}([0,1],B^3)
\]
o conjunto desses embeddings. Para estudar continuidade de configurações, equipa-se esse espaço com a topologia \(C^r\) no caso suave (com \(r\geq 1\), conforme a regularidade necessária) ou a topologia PL apropriada no caso PL.

**Interpretação:** o fio é representado apenas por sua linha central. Espessura, diâmetro e contato físico ainda não fazem parte deste objeto topológico.

## 3. Equivalência relativa à fronteira

Duas configurações \(a_0,a_1\) são **isotópicas relativamente à fronteira** se existe uma isotopia ambiente
\[
H:B^3\times[0,1]\longrightarrow B^3
\]
tal que:
- para cada \(t\), \(H_t=H(\,\cdot\,,t)\) é um homeomorfismo (ou difeomorfismo, na categoria suave) de \(B^3\);
- \(H_0=\operatorname{id}_{B^3}\);
- \(H_t|_{\partial B^3}=\operatorname{id}_{\partial B^3}\) para todo \(t\);
- \(H_1\circ a_0=a_1\).

Escrevemos \(a_0\sim_{\partial}a_1\).

A exigência de fixar toda a fronteira é deliberadamente forte: ela mantém os pontos terminais e toda a estrutura de referência na fronteira imóveis. Uma variante que fixa apenas \(p_-\) e \(p_+\) deve ser definida separadamente; ela permite mais movimentos na fronteira e pode induzir uma relação de equivalência diferente.

## 4. Evoluções admissíveis

Uma evolução \(a_t\), \(t\in[0,1]\), é uma família contínua de embeddings próprios com os mesmos extremos marcados. Se a família é uma isotopia no espaço de arcos, então \(a_0\) e \(a_1\) pertencem à mesma componente por caminhos de
\[
\operatorname{Emb}_{p_-,p_+}([0,1],B^3).
\]

Sob as hipóteses usuais de regularidade e local planura da categoria suave/PL, o teorema de extensão de isotopia permite estender uma isotopia do arco a uma isotopia ambiente. Para a versão relativa, a extensão deve respeitar a fronteira fixa; essa condição precisa ser incluída na formulação do teorema utilizado.

**Consequência definicional:** uma evolução que permanece no espaço de embeddings próprios e representa uma isotopia relativa não altera a classe do arco. Uma mudança de classe exige abandonar pelo menos uma das condições: pode ocorrer autointerseção, tocar a fronteira fora dos extremos permitidos, mover as extremidades de modo não permitido, cortar ou reconectar o fio.

## 5. Extremidades livres: por que a convenção muda

Se as extremidades puderem deslizar na fronteira, a relação de equivalência deve permitir explicitamente esse movimento. Se puderem sair pela fronteira ou atravessar uma à outra, a classe pode mudar ainda mais.

Para um fio físico com pontas livres no interior de uma região, há duas opções matemáticas distintas:

1. **Modelo relativo:** escolher uma região \(B^3\), prolongar/conduzir as pontas até pontos marcados na fronteira por convenções explícitas e estudar o arco relativo. O resultado depende dessa escolha de referência.
2. **Fechamento auxiliar:** ligar as pontas por um caminho externo para obter uma curva fechada. O tipo do nó resultante pode depender do caminho de fechamento; portanto, não é um invariante canônico do fio aberto sem hipóteses adicionais.

Não se deve escolher silenciosamente um fechamento e depois tratar seu tipo de nó como propriedade intrínseca do fio aberto.

## 6. Extensão para tangles

Um **tangle** em \(B^3\) é, nesta formulação, uma união finita de 1-variedades compactas propriamente embutidas, com pontos de fronteira marcados; podem existir componentes em arco e componentes fechadas. A convenção exata (número de extremos, orientação, rótulos, permissão de círculos fechados e comportamento na fronteira) deve acompanhar cada problema.

A equivalência de tangles será dada por isotopia ambiente que fixa a fronteira ponto a ponto, salvo quando outra condição for declarada.

O modelo de arco único é o primeiro caso para estudar um fio. Tangles tornam-se necessários quando há vários fios, vários segmentos com extremidades, ou quando se deseja registrar a interação entre diferentes componentes.

## 7. O que esta formalização permite afirmar

- Para o arco com extremos fixos, a classe relativa é constante ao longo de qualquer isotopia admissível.
- A aparência de cruzamentos em uma projeção não define, sozinha, a classe do arco; é preciso conservar os dados espaciais e a informação de sobre/baixo.
- O número de cruzamentos de um diagrama depende da projeção e pode mudar durante uma isotopia sem que a classe do arco mude.
- Para pontas livres, não há classificação única até que se escolha uma relação de equivalência ou uma estrutura de fechamento.

Estas afirmações são consequências das definições e dos princípios padrão de isotopia; não são apresentadas como teoremas novos.

## 8. Decisão de modelagem para a pesquisa

**Modelo-base escolhido para a próxima etapa:** arco próprio em \(B^3\), com dois extremos marcados e isotopia ambiente relativa à fronteira.

**Extensão posterior:** tangles para múltiplos fios/componentes.

A escolha é metodológica, não uma afirmação de que todo fio físico com pontas livres possua naturalmente extremos fixos na fronteira. Essa diferença será explicitada em qualquer aplicação.

## 9. Próximo problema matemático

Definir uma noção quantitativa de distância entre arcos e estabelecer condições suficientes para que uma perturbação pequena de um arco próprio continue sendo um embedding pertencente à mesma classe relativa. Será necessário especificar:
- a norma da perturbação;
- a regularidade e a condição de transversalidade na fronteira;
- uma cota inferior para a separação entre partes não adjacentes do arco;
- controle local para impedir que a derivada se anule;
- preservação dos extremos e do comportamento perto da fronteira.

Somente após isso será formulado um teorema de estabilidade quantitativa. Nenhum limite universal é afirmado neste documento.
