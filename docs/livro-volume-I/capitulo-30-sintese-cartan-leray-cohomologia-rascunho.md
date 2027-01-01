# Capítulo 30 — Síntese editorial de Cartan–Leray e cohomologia (rascunho de trabalho)

**Estado:** consolidação editorial para revisão matemática; não substitui o arquivo técnico e não está liberada para submissão.  
**Escopo:** seções 30.27–30.104 do arquivo de pesquisa. A síntese distingue resultados estruturais, cálculos cochain-level, auditorias computacionais e questões que permanecem abertas.

## 1. Modelo geométrico e sequência de Cartan–Leray

A análise considera três modelos cristalográficos \(M_i=\mathbb R^4/\Gamma_i\), obtidos de extensões
\[
1\longrightarrow T_i\cong\mathbb Z^4\longrightarrow\Gamma_i
\longrightarrow C_2\longrightarrow1.
\]
O gerador afim \(g\) atua na rede por uma involução integral \(H_i\), com relação quadrática \(g^2=T(a_i)\). A ação livre e cocompacta permite identificar \(M_i\) como \(K(\Gamma_i,1)\); assim, o complexo bar do grupo calcula a cohomologia global desses modelos.

A sequência espectral de Cartan–Leray tem
\[
E_2^{p,q}=H^p(C_2;H^q(T_i;\mathbb Z))
\Longrightarrow H^{p+q}(M_i;\mathbb Z).
\]
A classe da extensão afim \(a_i\) controla os diferenciais de transgressão. Para \(\lambda\in(T_i^*)^{C_2}\),
\[
d_2^{0,1}(\lambda)=\lambda(a_i)\pmod2.
\]
O cálculo integral mostra que esse mapa é sobrejetivo nos três modelos e que o núcleo tem índice dois na rede invariante. O diferencial \(d_2^{0,2}\), dado por contração com \(a_i\), tem imagem \(\mathbb Z/2\) em \(M_1\) e é nulo em \(M_2,M_3\). Os mapas subsequentes \(d_2^{2,1}\) e \(d_2^{1,2}\) são sobrejetivos nos três modelos; os cálculos de \(d_2^{0,3}\), \(d_2^{1,3}\) e \(d_2^{0,4}\) completam a faixa necessária.

Uma cautela metodológica é essencial: para determinar \(E_3^{p,q}\), deve-se calcular simultaneamente o núcleo do diferencial que sai e o quociente pela imagem do que entra. A compilação AH.468 corrigiu leituras anteriores que consideravam apenas a imagem entrante. A anulação de \(d_3^{0,4}\) depende da identificação de \(E_3^{3,2}=0\), não de uma extrapolação automática da fórmula de contração de \(d_2\).

## 2. Cohomologia integral aditiva

A estabilização da sequência espectral até grau quatro fornece
\[
\begin{array}{c|ccc}
&M_1&M_2&M_3\\\hline
H^0&\mathbb Z&\mathbb Z&\mathbb Z\\
H^1&\mathbb Z^2&\mathbb Z^2&\mathbb Z^2\\
H^2&\mathbb Z^2\oplus(\mathbb Z/2)^2&
\mathbb Z^2\oplus\mathbb Z/2&
\mathbb Z^2\oplus\mathbb Z/2\\
H^3&\mathbb Z^2\oplus(\mathbb Z/2)^2&
\mathbb Z^2\oplus\mathbb Z/2&
\mathbb Z^2\oplus\mathbb Z/2\\
H^4&\mathbb Z&\mathbb Z&\mathbb Z
\end{array}
\]
As extensões aditivas de \(H^2\) e \(H^3\) cindem abstratamente porque os quocientes livres são livres; a cisão não é canônica. A identificação de \(H^4\cong\mathbb Z\) é compatível com orientabilidade e resulta da sobrevivência do termo superior \(E_\infty^{0,4}\).

Esses grupos são a estrutura aditiva. Eles não determinam, por si, o anel de cohomologia nem os produtos envolvendo classes torsionais.

## 3. Produto cup integral em grau um

Se \(x_1,x_2\) geram \(H^1(M_i;\mathbb Z)\), os quadrados são nulos:
\[
x_1^2=x_2^2=0.
\]
O produto cruzado \(z_i=x_1\smile x_2\) tem projeção livre não nula. As coordenadas da projeção na rede \(E_\infty^{0,2}\) são \((1,6)\), \((-2,6)\), \((2,-6)\), respectivamente para \(M_1,M_2,M_3\). Sua divisibilidade é 1 em \(M_1\) e 2 em \(M_2,M_3\).

O mapa \(H^1\otimes H^1\to H^2\) tem imagem cíclica gerada por \(z_i\); seu núcleo é gerado pelos dois quadrados e pela soma simétrica dos tensores cruzados. A componente torsional de \(z_i\) não é determinada apenas pela projeção livre nem por restrições ao toro ou a subgrupos livres: toda aplicação de um grupo de torção para um grupo livre se anula. O cálculo bar global e a comparação com os ciclos Tor são necessários para reter essa informação.

## 4. Bockstein, UCT e coeficientes módulo dois

A UCT e a sequência de Bockstein dão as dimensões de cohomologia módulo dois e identificam as imagens torsionais dos Bocksteins. Para \(T_1=(\mathbb Z/2)^2\) e \(T_2=T_3=\mathbb Z/2\), os postos relevantes de \(Sq^1=\rho_2\beta\) são 2, 1 e 1. Os quadrados das classes integrais de grau um são nulos; as classes adicionais de \(H^1(M_i;\mathbb F_2)\) que não levantam integralmente são detectadas por seus quadrados.

A AH.511 determina a redução módulo dois de \(x_1x_2\): ela é não nula em \(M_1\), incluindo a componente torsional, e nula em \(M_2,M_3\). A AH.513, com correção explícita de escopo, calcula os produtos mistos para bases complementares concretas escolhidas em AH.514. A AH.509 usa a estrutura spin para provar \(Sq^2=0\); as relações de Adem e a instabilidade eliminam as demais operações positivas, de modo que apenas \(Sq^1\) pode ser não nula.

Não se deve dizer que os produtos descem automaticamente a um mapa canônico no quociente das classes adicionais por reduções integrais: a escolha de representantes afeta os produtos. A tabela calculada vale para as bases concretas declaradas.

## 5. Homologia, ciclos bar e a reconstrução de \(H_2\)

As primeiras famílias de ciclos de comutadores não geravam todas as dimensões exigidas pela UCT. As AH.517 e AH.522 registram corretamente esse limite: os postos 5, 2 e 2 eram postos de pareamentos restritos, não dimensões completas de \(H_2(M_i;\mathbb F_2)\). A AH.568 acrescentou ciclos mistos do reticulado invariante e certificou a geração por pareamento com postos 6, 4 e 4; a AH.569 completou a tabela cup de grau \((1,1)\) para as bases fixadas.

No cálculo homológico, a AH.488 propôs a fórmula de \(d_2\) por cap com a classe afim, mas a AH.489 manteve a identificação da linha \(q=0\) condicional, pois faltava uma derivação por cadeias. Essa lacuna foi fechada pela construção explícita em AH.496–497: no bar normalizado, o gerador \([h|h|h]\) é enviado à classe \(a_i[h]\), e a classe afim tem ordem dois. Assim, \(d_2:E^2_{3,0}\to E^2_{1,1}\) é injetivo. A reconstrução resultante é
\[
H_2(M_1;\mathbb Z)\cong\mathbb Z^2\oplus(\mathbb Z/2)^2,\qquad
H_2(M_2;\mathbb Z)\cong H_2(M_3;\mathbb Z)
\cong\mathbb Z^2\oplus\mathbb Z/2.
\]
Em \(M_1\), a extensão aditiva é livre-acoplada e envolve uma sobre-rede de índice dois na parte livre; o tipo abstrato está determinado, mas a escolha de uma inclusão geométrica concreta não é canônica.

## 6. Spin e forma de interseção

Os levantamentos spin construídos na AH.506 mostram \(w_2(M_i)=0\). O conjunto das estruturas spin é um torsor sob \(H^1(M_i;\mathbb F_2)\), sem origem canônica. Pela fórmula de Wu, a forma de interseção é par. Como é também unimodular, indefinida e de posto dois, sua classe é a forma hiperbólica
\[
\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
A conclusão refere-se aos três modelos cristalográficos \(M_i\), não à colagem original C15 sem a identificação geométrica necessária.

## 7. Extensões centrais de classe dois: correções e escopo

As etapas AH.529–532 começaram com um ansatz de extensões centrais de classe dois. A auditoria AH.533 corrigiu a lei de multiplicação e as restrições lineares; por isso, as contagens e órbitas anteriores dependentes da lei defeituosa ficam substituídas. AH.534 fornece representantes canônicos apenas relativamente à ação especificada de mudanças dos levantamentos e à ordem lexicográfica escolhida.

As etapas AH.536–538 verificam a identidade de cociclo por associatividade, o automorfismo integral e a condição de ação quadrada nos parâmetros admissíveis. Esses resultados validam a camada algébrica do ansatz sob as hipóteses indicadas. Não constituem classificação completa de \(H^2(\Gamma;\mathbb F_2)\), nem prova de que todas as extensões centrais estejam capturadas pelo ansatz.

## 8. Quadro de status: provado, restrito e aberto

**Resultados estabelecidos nos modelos \(M_i\):**
- estrutura aditiva de \(H^*(M_i;\mathbb Z)\) até grau quatro;
- diferenciais necessários da sequência de Cartan–Leray e estabilização do termo superior;
- quadrados de classes integrais de grau um, produto cruzado e sua redução módulo dois;
- Bocksteins e operações de Steenrod nos escopos indicados;
- reconstrução de \(H_2\) e forma de interseção hiperbólica par;
- tabela cup completa para as bases módulo dois explicitamente escolhidas, conforme AH.568–569.

**Resultados com escopo restrito:**
- postos de matrizes de avaliação nos ciclos inicialmente selecionados (AH.517/522);
- órbitas e representantes do ansatz de extensões centrais, após as correções AH.533–538;
- escolhas de bases e cisões de grupos livres, que não são canônicas.

**Questões que não ficam resolvidas por esta síntese:**
- classificação completa de todas as extensões centrais além do ansatz;
- invariantes adicionais das estruturas spin;
- identificação geométrica da colagem original C15 com os modelos cristalográficos \(M_i\);
- qualquer conclusão sobre a torção de Whitehead da colagem original a partir apenas desses modelos auxiliares.

A identificação topológica da colagem original C15 e \(\mathrm{Wh}(C15)\) permanecem em aberto. A síntese não transforma resultados de cohomologia dos modelos \(M_i\) em uma afirmação sobre a colagem original sem uma ponte geométrica/celular demonstrada.

## 9. Referências e rastreabilidade

A edição final deverá apresentar referências completas para a sequência espectral de Cartan–Leray, UCT, Bockstein, operações de Steenrod, dualidade de Poincaré, estruturas spin, formas de interseção e teoria de extensões. Os scripts, logs de CI e diários AH devem ficar em suplemento técnico ou referências cruzadas, preservando a reprodutibilidade sem interromper a exposição.

**Decisão editorial:** rascunho de leitura para revisão matemática especializada. Não está liberado para submissão.
