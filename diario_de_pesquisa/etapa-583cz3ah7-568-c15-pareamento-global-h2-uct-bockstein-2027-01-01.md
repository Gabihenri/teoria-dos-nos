# AH.7.568-C15 — pareamento global de \(H^2\), bases de extensão e coordenadas UCT/Bockstein

**Data:** 01/01/2027

## 1. Correção preliminar da AH.567

A CI AH.567 já havia confirmado o vetor \(c_{03}\) na base de M1, mas a redação da etapa e do capítulo transcreveu \(c_{02}\). Como \(c_{02}=0\) é uma das equações do espaço válido de M1, essa transcrição era impossível. A base correta é
\[
M1:\quad [b_3],[b_1],[b_0],[c_{13}],[c_{03}],[c_{01}].
\]
O diário e o capítulo foram corrigidos; o verificador AH.7567 já continha o vetor correto.

## 2. Cociclos das extensões centrais

Para cada vetor de parâmetros \((c,b,q)\) da base AH.567, usamos a lei de grupo construída em AH.539. Se \(g=(v,\epsilon)\), \(h=(w,\delta)\) e
\[
g h=(v+H^\epsilon w+\epsilon\delta a,\epsilon+\delta\!\!\pmod2),
\]
a seção normal \(t^v s^\epsilon\) define o cociclo \(F_{c,b,q}(g,h)\) como a coordenada central do produto
\[
(t^v,0)\,\varphi^\epsilon(t^w,0)\,\alpha(\epsilon,\delta)
\]
em \(N_c\), com \(\alpha(1,1)=z^q t^a\) e \(\alpha=1\) nos demais casos. A associatividade da extensão em AH.539 garante a identidade de 2-cociclo global. O verificador reavalia a identidade em uma amostra determinística para auditar a implementação.

## 3. Completação das cadeias bar

As seis cadeias de comutadores de translações e as cadeias de Tor de AH.7516 não bastavam, isoladamente, para a família de M1: o pareamento com a base de \(H^2\) tinha posto 5, abaixo da dimensão 6. Acrescentamos ciclos mistos do tipo
\[
[s\mid t^u]-[t^u\mid s],
\qquad Hu=u.
\]
Eles são ciclos porque \(s\) e \(t^u\) comutam quando \(Hu=u\). Usamos bases integrais do reticulado invariante:
- M1: \(u=e_2,e_3\), na indexação \(e_0,\ldots,e_3\);
- M2 e M3: \(u=e_1,e_2\).

O pareamento entre esses ciclos e os cociclos da base AH.567 tem posto 6, 4 e 4. Como as dimensões de \(H^2(M_i;\mathbb F_2)\) são 6, 4 e 4, respectivamente, a família de ciclos gera \(H_2(M_i;\mathbb F_2)\). Isso fecha a lacuna de geração deixada nas etapas AH.7516–528.

## 4. Coordenadas do produto cup integral reduzido

A avaliação de \(\bar x_1\smile\bar x_2\), para as reduções dos dois geradores integrais de \(H^1\), na base de AH.567 fornece:
\[
\begin{array}{c|c}
M1 &[b_3]+[b_1]\\
M2 &0\\
M3 &0
\end{array}
\]
As avaliações nas cadeias de Tor são, respectivamente, \((0,1)\), \((0)\), \((0)\), reproduzindo AH.501/AH.502. Em M1, \([b_1]\) é a redução de uma classe torsional de \(H^2(M_1;\mathbb Z)\), enquanto \([b_3]\) representa a componente restante da redução integral. Em M2/M3, o produto integral é divisível por dois e sua redução módulo dois é zero.

## 5. Bockstein de grau um e \(Sq^1\)

Para uma classe \(\alpha\in H^1(M_i;\mathbb F_2)\), o cociclo integral de Bockstein é
\[
\beta_1(\alpha)(g,h)=
\frac{\widetilde\alpha(g)+\widetilde\alpha(h)-\widetilde\alpha(gh)}2.
\]
Sua redução módulo dois coincide com \(\alpha\smile\alpha=Sq^1(\alpha)\). As coordenadas obtidas na base AH.567 são:
- M1: as duas classes adicionais de \(H^1(\mathbb F_2)\) dão \([b_0]\) e \([b_1]\);
- M2: a classe adicional dá \([b_3]\);
- M3: a classe adicional dá \([b_3]\).

Essas classes são independentes e têm posto 2, 1 e 1, conforme a contribuição \(\operatorname{Ext}(H_1,\mathbb F_2)\) da UCT. A imagem de \(Sq^1\) aqui é a redução das classes torsionais obtidas por \(\beta_1:H^1(\mathbb F_2)\to H^2(\mathbb Z)\); não deve ser confundida com o Bockstein de grau dois \(H^2(\mathbb F_2)\to H^3(\mathbb Z)\).

## 6. Correção necessária na AH.471

A auditoria encontrou um erro no denominador usado para o alvo de \(d_2^{0,2}\). Para o módulo \(M=H^1(T^4;\mathbb Z)\), o grupo
\[
H^2(C_2;M)=M^{C_2}/(1+H^T)M
\]
usa a imagem da norma em **todo** o módulo \(M\), e não apenas em \(M^{C_2}\). A AH.471 usou indevidamente \((1+H^T)M^{C_2}\), sub-reticulado geralmente menor. Corrigindo a rede de cobordos para \((1+H^T)\mathbb Z^4\), as projeções livres de \(x_1\smile x_2\) em \(E_\infty^{0,2}\) passam a ser
\[
M1:(1,6),\qquad M2:(-2,6),\qquad M3:(2,-6).
\]
A projeção é primitiva apenas em M1; em M2/M3 é duas vezes uma classe primitiva. Como as componentes torsionais de M2/M3 são zero, a redução módulo dois do produto é nula nesses dois modelos. Em M1, a redução é não nula e corresponde a \([b_3]+[b_1]\).

Consequentemente, os registros AH.471, AH.474, AH.502 e AH.511 foram atualizados. A imagem integral do mapa \(H^1\otimes H^1\to H^2\) continua isomorfa a \(\mathbb Z\), mas seu gerador tem divisibilidade livre \(1,2,2\) nos modelos M1, M2 e M3.

## 7. Verificador e limites

Verificador: \`verificadores/ah7568_c15_h2_bar_pairing.py\`.

- **Demonstrado por construção:** os fatores de extensão são cociclos globais, pela associatividade da AH.539.
- **Verificado computacionalmente:** o pareamento completo tem posto 6/4/4; os ciclos bar usados geram \(H_2(-;\mathbb F_2)\); as coordenadas de cup e \(Sq^1\) acima são reproduzidas.
- **Corrigido:** o alvo integral de \(d_2^{0,2}\) na AH.471 deve usar a imagem da norma em todo o módulo.
- **Ainda em aberto:** produtos de duas classes adicionais de \(H^1(\mathbb F_2)\) em M1 e a estrutura multiplicativa integral em graus superiores.
- **Fora do escopo:** a torção de Whitehead em \(C_{15}\), que permanece não resolvida.

## Homologação

**Homologada computacionalmente:** CI `53065195684`, job `164319451651`, concluída com `success` no commit `ee46f9ff2f035b34a28f2705d2031d2e5e2223eb`. O log confirma: posto do pareamento bar 6/4/4; coordenadas de (x_1\smile x_2) iguais a ([b_3]+[b_1]), (0), (0); classes (Sq^1) adicionais ([b_0],[b_1]) em M1 e ([b_3]) em M2/M3; avaliações Tor ((0,1),(0),(0)). A mesma CI executou com sucesso as regressões corrigidas AH.471, AH.474, AH.502 e AH.511.
