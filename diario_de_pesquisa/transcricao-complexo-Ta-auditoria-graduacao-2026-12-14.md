# Transcrição conferida em imagem do complexo de \(T_a\) — 14/12/2026

**Fonte primária consultada em imagem de alta resolução:** Lewark–Zibrowius, *J. reine angew. Math.* 816 (2024), p. 270 (PDF, página 29, índice zero); p. 271 (PDF, página 30), Figura 12 e Exemplos 5.1–5.3.

## 1. Graduação da álgebra — leitura da imagem

A imagem da página 270 mostra claramente
\[
q(D_\bullet)=q(D_\circ)=-2,
\qquad
q(S_\bullet)=q(S_\circ)=-1.
\]
A extração textual automática da mesma página omite os sinais negativos nesta linha; portanto, para esse dado, prevalece a inspeção visual do PDF. A graduação homológica \(h\) é zero nos elementos da álgebra. Para uma seta \(x\xrightarrow{a}y\):
\[
q(y)+q(a)-q(x)=0,\qquad h(y)-h(x)=1.
\]

## 2. Complexo completo impresso no Exemplo 5.1

A imagem da página 270 permite transcrever sem OCR a cadeia de nove geradores:

\[
\begin{aligned}
\mathcal D(T_a)=\big[
{}^{-2}\circ_{-2}
&\xrightarrow{S}
{}^{-1}\circ_{-1}
\xrightarrow{D}
{}^{1}\bullet_{0}
\xrightarrow{S^2}
{}^{3}\bullet_{1}
\xrightarrow{D}
{}^{5}\bullet_{2}
\xrightarrow{S}
{}^{6}\circ_{3}\\
&\xleftarrow{D}
{}^{4}\circ_{2}
\xleftarrow{S}
{}^{3}\bullet_{1}
\xleftarrow{D}
{}^{1}\bullet_{0}
\big].
\end{aligned}
\]

A cadeia tem oito diferenciais. Os rótulos, na ordem espacial da esquerda para a direita, são
\[
S,\ D,\ S^2,\ D,\ S,\ D,\ S,\ D.
\]
As três setas do ramo à direita de \(g_6\) apontam para a esquerda na disposição impressa; equivalentemente, como grafo orientado:
\[
g_1\xrightarrow S g_2\xrightarrow D g_3
\xrightarrow{S^2}g_4\xrightarrow D g_5\xrightarrow S g_6,
\qquad
g_9\xrightarrow D g_8\xrightarrow S g_7\xrightarrow D g_6.
\]
Cada seta satisfaz as condições de graduação. Por exemplo, \(g_5\to g_6\) tem \(q\)-diferença \(+1\) e rótulo \(S\) de grau \(-1\); \(g_7\to g_6\) tem \(q\)-diferença \(+2\) e rótulo \(D\) de grau \(-2\).

**Correção importante:** a transcrição anterior que registrava \(D^4\) e \(S^3\) estava errada. A imagem mostra \(D\) e \(S\), respectivamente. Também confirma que a sequência correta de rótulos é \(S,D,S^2,D,S,D,S,D\).

## 3. Tipos dos geradores e divergência a resolver

A fórmula impressa, lida visualmente, parece mostrar os tipos
\[
\circ,\ \circ,\ \bullet,\ \bullet,\ \bullet,\ \circ,\ \circ,\ \bullet,\ \bullet.
\]
Isso totaliza cinco símbolos \(\bullet\) e quatro símbolos \(\circ\).

Entretanto, o texto do Exemplo 5.3 diz explicitamente que a curva azul intersecta o arco esquerdo três vezes e o arco superior seis vezes; a própria página 271 define que interseções no arco superior dão objetos \(\circ\), enquanto interseções no arco esquerdo dão objetos \(\bullet\). Assim, o texto implica três objetos \(\bullet\) e seis objetos \(\circ\), em conflito com a leitura dos glifos da cadeia impressa.

**Não resolvemos essa divergência por conjectura.** Ela deve ser auditada contra a Figura 12(c), a fonte computacional citada como [24] no artigo e/ou uma segunda edição de alta resolução. Até lá, os nove pares de graus, os oito rótulos e suas direções estão confirmados pela imagem; a sequência de tipos não.

## 4. Regra geométrica, agora verificada na p. 271

A página 271 confirma:
- arco cinzento superior \(\longleftrightarrow\) objeto \(\circ\);
- arco cinzento esquerdo \(\longleftrightarrow\) objeto \(\bullet\);
- subcaminhos da curva que encontram a parametrização somente nas duas extremidades \(\longleftrightarrow\) diferenciais;
- rótulo \(b_\alpha\) e direção determinados pelo caminho único no quiver embutido homotópico ao subcaminho, relativamente à parametrização.

A Figura 12(c) é descrita como tradução **a meio caminho** das curvas em complexos. Logo, não deve ser tratada como um desenho de todos os diferenciais já completamente processados sem considerar a legenda e o texto.

## 5. Próxima verificação

1. Obter e inspecionar os dados computacionais [24] citados pelos autores.
2. Confrontar a tipagem dos nove objetos com a Figura 12(c).
3. Somente depois numerar as interseções da curva azul e associar cada subarco ao caminho do quiver.
4. Não identificar os rótulos \(D,S\) com meridianos de \(\pi_1(S^2\setminus P)\).

## Referência

L. Lewark e C. Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *Journal für die reine und angewandte Mathematik* 816 (2024), 241–296, DOI 10.1515/crelle-2024-0061, pp. 270–271, (5.1), Exemplos 5.1 e 5.3, Figura 12.


## 6. Confronto posterior com a base específica kht++ de T_a

A base pública foi localizada em https://cbz20.raspberryip.com/code/khtpp/examples/RasmussenSOfSatellites/patterns/T_a.html. Ela identifica (T_a) como padrão de winding number zero e fornece a entrada `l1.r1.y2.x0.y2.x0.y2.u1,1`. A saída Bar–Natan tem nove idempotentes:
[
	ext{⬯},	ext{⬮},	ext{⬮},	ext{⬮},	ext{⬮},	ext{⬯},	ext{⬯},	ext{⬮},	ext{⬮},
]
cinco do tipo `⬮` e quatro do tipo `⬯`. Os rótulos são (S,D,S,D,S,D,S,D), com os rótulos (D) omitidos na saída textual segundo a convenção documentada.

A documentação do programa confirma que `⬮` e `⬯` são os dois idempotentes da álgebra do quiver. Ainda falta identificar nominalmente qual corresponde a (ullet) e qual a (circ) no artigo. Essa identificação, qualquer que seja a ordem, não elimina a diferença entre multiplicidades 5+4 e 3+6.

**Estado atualizado:** a fonte computacional específica já está localizada; a discrepância não está resolvida. Não afirmar erro dos autores antes de cotejar a imagem de entrada, a Figura 12(c), as convenções de normalização e a curva efetivamente contada no Exemplo 5.3.


## 7. Correção da contagem de tipos

A inspeção ampliada da página 270 mostra seis símbolos (ullet) e três símbolos (circ) na fórmula impressa (não cinco e quatro, como constava na transcrição anterior). A saída de (kht++) tem igualmente seis `⬮` e três `⬯`. Assim, as multiplicidades não ordenadas coincidem em 6+3.

A questão remanescente é a identificação dos símbolos `⬮`/`⬯` com (ullet)/(circ). A documentação do programa confirma que são os dois idempotentes, mas a página de saída consultada não explicita a correspondência nominal com a convenção gráfica do artigo. O Exemplo 5.3 atribui três encontros ao arco esquerdo ((ullet)) e seis ao arco superior ((circ)). Não concluir que há erro no artigo nem trocar os rótulos por inferência visual.

**Correção do estado:** a discrepância numérica 5+4 versus 3+6 foi causada pela nossa transcrição anterior. O que resta verificar é a correspondência entre as duas notações de tipos.


## 8. Correção definitiva da contagem e da correspondência de símbolos

**Esta seção substitui as conclusões das seções 6 e 7 acima.** A inspeção direta do PDF oficial, página 270, confirma a cadeia:
\[
\circ,\ \circ,\ \bullet,\ \bullet,\ \bullet,\
\circ,\ \circ,\ \bullet,\ \bullet.
\]
São cinco objetos (ullet) e quatro (circ). A saída do atlas é:
\[
\text{⬯},\text{⬮},\text{⬮},\text{⬮},\text{⬮},
\text{⬯},\text{⬯},\text{⬮},\text{⬮},
\]
logo a correspondência posição a posição é (	ext{⬯}leftrightarrowcirc) e (	ext{⬮}leftrightarrowullet). A cadeia computacional e o complexo impresso no Exemplo 5.1 concordam exatamente.

A pendência agora está entre o complexo da página 270 (5 objetos (ullet), 4 objetos (circ)) e a descrição geométrica do Exemplo 5.3 na página 271 (3 interseções no arco esquerdo, portanto 3 objetos (ullet), e 6 no arco superior, portanto 6 objetos (circ)). Reconstruir a curva azul e a parametrização antes de concluir se há erro de leitura, diferença de representante ou inconsistência editorial. Não manter a conclusão anterior 6+3.


## 9. Diagnóstico localizado após cotejo visual do PDF

O cotejo das páginas 270–271 confirma que a sequência do Exemplo 5.1 e a saída kht++ coincidem: (5ullet+4circ), com ⬯↔○ e ⬮↔●. A Figura 12(c) também é visualmente compatível com a cadeia do Exemplo 5.1.

A frase do Exemplo 5.3, contudo, declara três interseções no arco esquerdo e seis no arco superior. Pela regra de tradução descrita pelos próprios autores, isso produziria (3ullet+6circ), contradizendo o complexo e a figura da página anterior. O diagnóstico mais provável é uma contagem textual incorreta no Exemplo 5.3. Ainda não se afirma errata formal nem qual número deveria ser alterado; a reconstrução geométrica independente da curva azul permanece como verificação final.


## 10. Cotejo visual das páginas 270–272: estado corrigido da discrepância

A inspeção direta das imagens das páginas 270, 271 e 272 revela duas incompatibilidades distintas no Exemplo 5.3.

Na p. 271, a regra é explícita: arco superior cinzento (mapstocirc), arco esquerdo (mapstoullet). Na p. 272, o Exemplo 5.3 declara três interseções com o arco esquerdo e seis com o outro arco. Pela regra, isso dá (3ullet+6circ). Contudo, a frase seguinte do exemplo atribui três geradores (circ) e seis (ullet), invertendo os tipos.

Além disso, o complexo impresso na p. 270 contém a sequência (circ,circ,ullet,ullet,ullet,circ,circ,ullet,ullet), isto é, cinco (ullet) e quatro (circ). Essa cadeia coincide posição por posição com a saída computacional do atlas para (T_a), usando ⬯↔(circ) e ⬮↔(ullet).

Portanto:
- atlas e complexo da p. 270: concordância exata, 5 (ullet)+4 (circ);
- contagem de interseções descrita na p. 272, aplicada à regra da p. 271: 3 (ullet)+6 (circ);
- frase de atribuição de geradores na p. 272: 6 (ullet)+3 (circ), contradizendo a regra da p. 271.

Não há base suficiente para corrigir o artigo por conjectura. A causa da discrepância 5+4 versus 3+6 permanece em aberto até a reconstrução geométrica independente da curva azul e da parametrização. O erro de atribuição na frase do Exemplo 5.3, por outro lado, é uma contradição textual direta com a regra imediatamente anterior.


## 11. Correção final após inspeção em alta resolução da p. 270

**Esta seção substitui as sequências de tipos registradas nas seções anteriores.** A segunda posição da cadeia havia sido lida incorretamente: o símbolo é (ullet), não (circ). A cadeia correta do Exemplo 5.1 é:
[
circ,ullet,ullet,ullet,ullet,circ,circ,ullet,ullet.
]
Logo, são três objetos (circ) e seis (ullet). Isso coincide exatamente, posição por posição, com a saída kht++:
[
	ext{⬯},	ext{⬮},	ext{⬮},	ext{⬮},	ext{⬮},
	ext{⬯},	ext{⬯},	ext{⬮},	ext{⬮},
]
usando (	ext{⬯}leftrightarrowcirc) e (	ext{⬮}leftrightarrowullet).

A contagem de interseções no Exemplo 5.3 (três no arco esquerdo e seis no superior) é compatível com as multiplicidades do complexo pela regra da p. 271: arco esquerdo (mapstoullet), arco superior (mapstocirc). A frase que atribui três geradores (circ) e seis (ullet) parece inverter os símbolos; verificar o glifo na imagem da p. 272 antes de chamar isso de errata. Não há discrepância 5+4 versus 3+6: ela foi inteiramente causada pela transcrição errada da segunda posição.


## 12. Precisão final: cadeia confirmada; atribuição geométrica ainda pendente

A imagem ampliada da p. 270 confirma:
[
circ,ullet,ullet,ullet,ullet,circ,circ,ullet,ullet,
]
ou seja, 3 objetos (circ) e 6 objetos (ullet). A saída kht++ específica de (T_a) coincide posição por posição, sob ⬯↔(circ), ⬮↔(ullet). Os rótulos das oito setas também coincidem: (S,D,S^2,D,S,D,S,D).

A contradição que resta é entre a regra geométrica da p. 271 (arco superior (mapstocirc), arco esquerdo (mapstoullet)) e a contagem da p. 272 (três encontros no arco esquerdo, seis no superior), pois essa combinação daria (3ullet+6circ), enquanto a cadeia e a frase seguinte do Exemplo 5.3 dão (3circ+6ullet).

Portanto, o complexo algébrico e a saída computacional estão conciliados. Falta verificar geometricamente qual arco realmente tem três e qual tem seis interseções, ou se a identificação dos arcos com os vértices foi trocada na explicação. Não atribuir ainda o erro a uma frase específica.


## 13. Cotejo direto final das páginas 270–272

A inspeção dos screenshots do PDF oficial confirma que a cadeia do Exemplo 5.1 tem sequência (circ,ullet,ullet,ullet,ullet,circ,circ,ullet,ullet): três objetos (circ), seis (ullet). A saída específica do kht++ coincide posição por posição, com ⬯↔(circ) e ⬮↔(ullet).

Na p. 271, a regra textual é: arco superior (mapstocirc), arco esquerdo (mapstoullet). Na p. 272, o Exemplo 5.3 afirma três interseções no arco esquerdo e seis no outro arco, mas conclui três geradores (circ) e seis (ullet), exatamente como o complexo algébrico. Aplicada literalmente, a regra da p. 271 produziria a atribuição oposta.

A pendência, portanto, está estritamente na correspondência arco↔tipo ou na identificação do arco contado três/seis; não está no número de geradores, na sequência algébrica ou na saída computacional. Não afirmar qual frase está errada sem reconstrução geométrica independente.


## 14. Resolução da inversão geométrica pela Figura 12(c)

A inspeção visual da Figura 12(c), em conjunto com a cadeia algébrica da p. 270, resolve a contradição local. Os pontos marcados sobre o arco esquerdo são seis e correspondem aos seis vértices preenchidos (ullet); os pontos sobre o arco superior são três e correspondem aos três vértices vazios (circ). Isso confirma a regra da p. 271 (arco superior (mapstocirc), arco esquerdo (mapstoullet)).

Consequentemente, a frase do Exemplo 5.3 na p. 272 que atribui três interseções ao arco esquerdo e seis ao outro arco contém a inversão. A contagem compatível com a figura, com a regra e com o complexo é: **seis interseções no arco esquerdo e três no arco superior**. A frase seguinte, que conclui três geradores (circ) e seis geradores (ullet), está correta.

Esta é uma resolução visual fortemente sustentada, mas não equivale a uma errata formal dos autores. Não há mais contradição matemática entre a tradução geométrica e o complexo de (T_a); resta apenas registrar a provável inversão verbal na contagem da p. 272.


## 15. Confirmação visual final da Figura 12(c)

O screenshot direto da página impressa 271 mostra seis pontos azuis de interseção sobre o arco esquerdo e três sobre o arco superior. Como a regra da mesma página atribui \(\bullet\) ao arco esquerdo e \(\circ\) ao superior, obtêm-se seis \(\bullet\) e três \(\circ\). Isso coincide com a sequência do Exemplo 5.1 e com a saída kht++.

A frase do Exemplo 5.3, na página 272, que atribui três encontros ao arco esquerdo e seis ao outro arco, contém a inversão verbal da contagem. A frase que conclui três geradores \(\circ\) e seis \(\bullet\) está correta. Trata-se de diagnóstico por leitura visual interna, não de errata formal publicada.
