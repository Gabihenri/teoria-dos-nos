# Decodificação algébrica de s₄(0): número de geradores e regras de graduação — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** leitura textual da cadeia e regras de graduação confirmadas em fontes primárias; reconstrução geométrica e ação de D₀ não calculadas.

## 1. Registro de referência

Página kht++:
https://cbz20.raspberryip.com/code/khtpp/examples/braids/3_1.html

Na seção “Khovanov multicurve”, opção \`-c2-d\`, a segunda componente listada é:
\`\`\`text
h = -6, q = -19, δ = -7/2
⬯~~S~>⬮—>⬮~>⬮—>⬮~>⬯—>⬯<~⬮<—⬮<~⬮<—⬮<~⬯<—
s4(0), q̄ = -14, δ_| = -4
\`\`\`

A página registra o arquivo gerado \`cxKhr-c2-d\`, pelo kht++ v0.1-26-g9b33898, em 23/08/2021. O parâmetro \`-c2\` indica coeficientes em \(\mathbb Z/2\). A página apresenta ainda três cópias adicionais de \(s_4(0)\) na mesma saída, com outras graduações.

## 2. Contagem combinatória

A cadeia contém **12 ocorrências de idempotentes**, portanto 12 geradores na apresentação cíclica. Os rótulos de idempotente, na ordem em que aparecem na linha, são:

\`\`\`text
⬯, ⬮, ⬮, ⬮, ⬮, ⬯, ⬯, ⬮, ⬮, ⬮, ⬮, ⬯
\`\`\`

A apresentação é cíclica: a última seta fecha a cadeia. As setas omitidas na notação são \(D\); as setas curvas indicam \(S\) ou a potência de \(S\) explicitamente indicada. A documentação oficial de saída do kht++ explica que:
- \(D^n\) liga idempotentes do mesmo tipo;
- potências pares de \(S\) ligam idempotentes do mesmo tipo;
- potências ímpares de \(S\) ligam idempotentes opostos;
- a cadeia deve ser lida ciclicamente.

A contagem de 12 geradores é uma leitura direta da cadeia textual; não é uma contagem de cruzamentos geométricos da curva sem reconstruir a parametrização.

## 3. Regras de graduação que podem ser aplicadas

Em *Cosmetic operations and Khovanov multicurves*, §2.3, a álgebra \(\mathcal B\) recebe as graduações:
\[
q(D_\bullet)=q(D_\circ)=-2,\qquad
q(S_\bullet)=q(S_\circ)=-1,
\]
e a graduação homológica de todos os elementos da álgebra é zero.

Se um termo diferencial contém \(x\xrightarrow{a}y\), as condições de homogeneidade são:
\[
q(a)+q(y)-q(x)=0,\qquad h(a)+h(y)-h(x)=1.
\]
Logo, para \(a=D\) ou \(S\):
\[
q(y)=q(x)-q(a),\qquad h(y)=h(x)+1.
\]

Essas relações permitem propagar as graduações ao longo das setas **depois** que cada seta, sua direção e o gerador de origem/destino estejam identificados sem ambiguidade. A linha HTML compacta deve ser transcrita como grafo dirigido cíclico antes de efetuar essa propagação; não se deve inferir os graus dos 11 geradores restantes apenas pela alternância visual dos símbolos.

A tripla \((-6,-19,-7/2)\) é a graduação do primeiro gerador, conforme a documentação kht++. Os números \(\bar q=-14\) e \(\delta_{|}=-4\) são metadados da componente (média quântica e graduação vertical), não uma lista de graus dos geradores.

## 4. Limite da reconstrução

A página HTML disponibiliza o resumo textual e um link para a figura SVG do tangle. A tentativa de recuperar o SVG e o arquivo bruto \`cxKhr-c2-d\` pelas ferramentas disponíveis nesta sessão não teve êxito. Assim, ainda não temos:
- a geometria vetorial da curva \(s_4(0)\);
- a posição e os lifts dos dois arcos parametrizadores;
- a identificação geométrica dos 12 geradores;
- uma tabela validada de todas as setas com origem e destino;
- a ação de \(D_0\) no grafo ou na curva.

Não atribuímos coordenadas nem completamos os graus dos demais geradores por suposição.

## 5. Próxima operação matemática

1. Recuperar o SVG e/ou o arquivo bruto \`cxKhr-c2-d\` do diretório do exemplo.
2. Transcrever o grafo dirigido, incluindo a seta de fechamento, e conferir a alternância de idempotentes e morfismos.
3. Propagar \((h,q)\) pelas relações da §3 e verificar a consistência em todos os ciclos.
4. Reconstruir a curva e os arcos parametrizadores.
5. Aplicar \(D_0(x,y)=(x+2y,y)\), comparar a classe livre e a regular homotopia, e só então estudar o mapa de tipo D.

## 6. Fontes

1. kht++, exemplo \`examples/braids/3_1\`, opção \`-c2-d\`: https://cbz20.raspberryip.com/code/khtpp/examples/braids/3_1.html
2. kht++, documentação oficial \`docs/Output.md\`: https://github.com/cbz20/khtpp/blob/main/docs/Output.md
3. Kotelskiy, Lidman, Moore, Watson e Zibrowius, *Cosmetic operations and Khovanov multicurves*, §2.3, Math. Ann. 389 (2024), DOI 10.1007/s00208-023-02697-5: https://doi.org/10.1007/s00208-023-02697-5

## Conclusão

**Confirmado:** uma componente \(s_4(0)\) da saída contém 12 geradores na cadeia cíclica; o primeiro tem graduação \((-6,-19,-7/2)\); as regras algébricas para propagar as graduações são conhecidas.

**Em aberto:** transcrição inequívoca do grafo dirigido e recuperação do modelo geométrico. Sem esses dados, não há cálculo legítimo da ação de \(D_0\) nem do shift graduado.
