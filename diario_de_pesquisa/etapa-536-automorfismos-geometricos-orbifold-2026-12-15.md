# Etapa 536 — automorfismos geométricos do orbifold triangular — 15/12/2026

## Objetivo

Calcular a ação dos automorfismos geométricos da base orbifold sobre o resíduo
\[
c=sq\pmod\Delta,\qquad s=\operatorname{sgn}(p-6q),
\]
introduzido na etapa 535. É essencial distinguir automorfismos induzidos por homeomorfismos do orbifold de automorfismos abstratos do grupo triangular.

## Estrutura orbifold para \(\Delta\ge7\)

A base é o orbifold triangular orientável
\[
\mathcal O=S^2(2,3,\Delta),
\]
com três pontos cônicos de ordens \(2,3,\Delta\). Como \(\Delta\ge7\), essas ordens são distintas. Um homeomorfismo de orbifolds preserva os tipos locais dos pontos cônicos; portanto, fixa cada um dos três pontos como conjunto.

Escolha um laço periférico positivo \(z\) em torno do ponto cônico de ordem \(\Delta\), baseado por um caminho até o ponto-base. Um homeomorfismo que preserva a orientação leva esse laço a um conjugado de \(z\); um homeomorfismo que inverte a orientação leva-o a um conjugado de \(z^{-1}\). A mudança do caminho de base produz apenas conjugação.

Assim, na apresentação da extensão, a ação geométrica sobre o gerador periférico de ordem \(\Delta\), depois de ignorar conjugação, é
\[
z\longmapsto z^{\varepsilon},\qquad \varepsilon\in\{+1,-1\}.
\]
A escolha de orientação da fibra central também pode ser invertida. Para o resíduo da relação \(x_3^\Delta=h^c\), isso produz no máximo a identificação \(c\sim-c\). Não aparece, por homeomorfismo orbifold, uma potência arbitrária \(z\mapsto z^u\) com \(u\in(\mathbb Z/\Delta)^\times\).

O argumento usa apenas a estrutura local dos pontos cônicos e a orientação dos laços periféricos. Não depende de uma afirmação de rigidez de Mostow.

## Aplicação ao par de inclinações da etapa 535

Para
\[
(p,q)=(3,-1),\quad (p',q')=(3,2),
\]
temos
\[
\Delta=\Delta'=9,\qquad |p|=|p'|=3.
\]
Os resíduos são \(c=8\) e \(c'=7\) em \(\mathbb Z/9\mathbb Z\). As órbitas geométricas são
\[
\{8,-8\}=\{8,1\},\qquad
\{7,-7\}=\{7,2\}.
\]
São disjuntas. Logo as duas extensões não podem ser identificadas por uma equivalência que induza um homeomorfismo da base orbifold e as mudanças de orientação da fibra consideradas.

## Lacuna decisiva: automorfismos abstratos

O resultado anterior não autoriza concluir que os grupos totais não são isomorfos.

Um isomorfismo abstrato
\[
G\longrightarrow G'
\]
induz, porque o centro é característico, um isomorfismo entre os quocientes triangulares. Ainda falta demonstrar que todo isomorfismo abstrato de \(\Gamma(2,3,\Delta)\) preserva a estrutura periférica até conjugação e inversão. Em outras palavras, ainda falta provar que
\[
\operatorname{Out}(\Gamma(2,3,\Delta))
\]
não contém ações adicionais sobre o gerador da classe cônica de ordem \(\Delta\).

Não se deve substituir essa demonstração por uma identificação automática entre \(\operatorname{Aut}(\Gamma)\) e o grupo de homeomorfismos do orbifold. Essa identificação é justamente uma questão de realização que exige um teorema apropriado.

Portanto, a etapa estabelece uma obstrução sob equivalências geométricas de extensões, mas não um invariante completo de isomorfismo abstrato.

## Conclusões

1. Para \(\Delta\ge7\), a diferença entre as ordens cônicas força qualquer homeomorfismo orbifold a preservar cada ponto cônico.
2. A ação geométrica sobre o laço de ordem \(\Delta\) é identidade ou inversão, a menos de conjugação.
3. Os resíduos \(8\) e \(7\) do exemplo com \(\Delta=9\) estão em órbitas geométricas distintas.
4. A suficiência de \((\Delta,|p|)\) permanece em aberto no nível de grupos abstratos, até classificar a ação de todos os automorfismos de \(\Gamma\).

O caso euclidiano \(\Delta=6\) não é incluído neste argumento: sua base é um orbifold euclidiano e deve ser analisada separadamente.

## Verificação computacional

O verificador confirma as relações aritméticas do exemplo, a distinção das órbitas sob \(c\mapsto\pm c\), e que a primitividade de \((p,q)\) implica \(\gcd(c,\Delta)=1\). Ele não calcula o grupo abstrato de automorfismos, nem prova o teorema topológico sobre laços periféricos.

## Próxima etapa

Investigar um teorema de realização para automorfismos de grupos Fuchsianos triangulares: provar, sob hipóteses explícitas, se todo automorfismo abstrato preserva a estrutura de subgrupos elípticos e se sua ação nos geradores cônicos é necessariamente conjugação seguida de inversão. Em paralelo, tratar separadamente o caso euclidiano \(\Delta=6\).

## Dependências

- Etapa 525: quociente triangular da cirurgia.
- Etapa 530: apresentação da extensão central.
- Etapa 534: invariantes necessários \((\Delta,|p|)\).
- Etapa 535: resíduo candidato \(sq\bmod\Delta\).

## Homologação

CI aprovada nas execuções `49614481823` e `49614474523`; job `verify` concluído com `success`.
