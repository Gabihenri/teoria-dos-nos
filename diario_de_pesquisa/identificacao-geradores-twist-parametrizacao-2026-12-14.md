# Identificação dos geradores sob transporte da parametrização — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** proposição geométrica demonstrada; comparação com a parametrização fixa e shift absoluto permanecem em aberto.

## 1. Hipóteses

Seja \(\gamma=s_{2n}(0)\) uma multicurva representada de modo que um representante \(D\) do twist horizontal seja a identidade numa vizinhança aberta \(U\) de toda a imagem de \(\gamma\). Sejam \(a_1,a_2\) os arcos parametrizadores transversais a \(\gamma\), e considere a parametrização transportada \(D(a_1),D(a_2)\).

A hipótese sobre \(U\) é mais forte do que a igualdade de classes de isotopia \([D(\gamma)]=[\gamma]\): ela exige o representante escolhido no argumento de suporte, fixando a curva ponto a ponto.

## 2. Proposição: correspondência dos geradores

**Proposição.** A aplicação de conjuntos
\[
\gamma\cap(a_1\cup a_2)\longrightarrow
\gamma\cap(D(a_1)\cup D(a_2)),\qquad x\longmapsto D(x)
\]
é a identidade nos pontos de interseção. Em particular, preserva a identificação de cada gerador com o arco parametrizador de origem.

**Prova.** Como \(x\in\gamma\subset U\) e \(D|_U=\mathrm{id}\), temos \(D(x)=x\). Além disso, \(D(a_j)\) contém \(D(x)=x\), e a aplicação induz bijeção entre as interseções porque \(D\) é homeomorfismo e \(D(\gamma)=\gamma\). Como \(D\) é identidade numa vizinhança de \(x\), preserva também o germe local do arco em \(x\), incluindo a transversalidade e o sinal local da interseção. \(\square\)

## 3. Consequência para os caminhos diferenciais

Na construção por multicurvas, os geradores são as interseções com os dois arcos pontilhados, e os caminhos ao longo da multicurva codificam os diferenciais. Sob o transporte simultâneo \((\gamma,a_1,a_2)\mapsto(D\gamma,D a_1,D a_2)\), cada caminho \(\eta\subset\gamma\) é fixado ponto a ponto, pois \(D|_\gamma=\mathrm{id}\). Logo a incidência combinatória entre geradores e caminhos é preservada.

Isso mostra que, na parametrização transportada, o complexo não graduado tem a mesma apresentação por geradores e caminhos. A afirmação não depende de uma conjectura sobre o valor de um shift.

## 4. Limite: por que isso ainda não calcula a bigraduação absoluta

A graduação Khovanov não é determinada apenas pelo conjunto de interseções e pela incidência dos caminhos. A construção utiliza os dados graduados dos morfismos e, na formulação geométrica, as medidas de Euler dos domínios de conexão. Para um domínio \(\varphi\), a fórmula local é
\[
\delta(x')-\delta(x)=-2e(\varphi).
\]
Para um ponto de interseção entre curvas, o Lema 6.2 de *Thin links and Conway spheres* usa
\[
\delta(\bullet)=\delta(y)-\delta(x)-\tfrac12+2e(\varphi).
\]

O transporte por \(D\) leva os domínios e a estrutura de graduação junto com os arcos; nessa descrição transportada, a graduação é transportada, não recalculada. Para comparar com a apresentação original usando os arcos fixos \(a_1,a_2\), é necessário escolher uma equivalência entre \(D(a_j)\) e \(a_j\) na categoria de arcos pontilhados e calcular o grau dessa equivalência. A identidade local perto de \(\gamma\) não determina a contribuição global dessa isotopia.

Portanto, não se pode concluir ainda:
- que o shift absoluto é zero;
- que a graduação quântica absoluta coincide;
- que a identificação com os arcos fixos é uma equivalência de grau zero.

## 5. Resultado preciso

**Demonstrado sob a hipótese de suporte:** a ação transportada identifica os geradores ponto a ponto e preserva os germes locais das interseções; os caminhos diferenciais sobre \(\gamma\) também são fixados ponto a ponto. Assim, a apresentação não graduada transportada é a mesma.

**Ainda em aberto:** o grau da comparação entre a parametrização transportada \((D(a_1),D(a_2))\) e a parametrização fixa \((a_1,a_2)\), incluindo qualquer contribuição absoluta homológica e quântica.

## 6. Próximo cálculo

É necessário construir uma isotopia explícita de arcos pontilhados \(H_t\) entre \(D(a_j)\) e \(a_j\), mantendo os endpoints e evitando os punctures. Em seguida, decompor o traço \(H_t(a_j)\) em domínios elementares e somar as medidas de Euler/rótulos algébricos. Sem uma codificação combinatória dos arcos e de seus endpoints, não há valor numérico justificável para o shift.

## Referência

Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, Compositio Math. 160 (2024), §§5.1 e 6.1–6.3. Os autores definem a parametrização Khovanov por dois arcos pontilhados, identificam geradores com interseções e diferenciais com caminhos; os Lemas 6.1–6.2 fornecem as fórmulas de graduação local.
