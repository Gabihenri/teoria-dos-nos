# AH.7.831 — correspondência PL explícita da fronteira marcada do TN-V-008

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; continuação da auditoria TN-V-008 / AH.7.830.  
**Estado:** correspondência PL entre discos abstratos com seis pontos marcados construída e verificada exatamente. Não é uma isotopia das poligonais SVG.

## 1. Dados de fronteira

Os extremos dos caminhos riii-before-A/B/C e riii-after-A/B/C foram novamente lidos do SVG. No painel After, a translação horizontal de 800 unidades é usada apenas para comparar a posição relativa dos painéis.

Em ambos os painéis:
- no lado direito, a ordem de baixo para cima (coordenada y decrescente) é B, A, C;
- no lado esquerdo, a ordem de cima para baixo (coordenada y crescente) é B, A, C.

Percorrendo a fronteira de um disco orientado no sentido anti-horário, começando no lado direito junto ao extremo inferior, a ordem cíclica dos seis pontos marcados é
\[
R_B,\ R_A,\ R_C,\ L_B,\ L_A,\ L_C.
\]
A mesma sequência ocorre no Before e no After. Logo, a bijeção que identifica os extremos de cada fio preserva a ordem cíclica.

## 2. Construção PL explícita

Considere dois discos abstratos convexos \(D_-\) e \(D_+\), com seis vértices de fronteira, identificados na ordem cíclica acima. Para tornar a construção explícita, use os polígonos racionais:
\[
\begin{aligned}
D_-:\quad &v_0=(3,0),\ v_1=(2,2),\ v_2=(-2,2),\\
&v_3=(-3,0),\ v_4=(-2,-2),\ v_5=(2,-2);\\[2mm]
D_+:\quad &w_0=(4,0),\ w_1=(2,3),\ w_2=(-2,3),\\
&w_3=(-4,0),\ w_4=(-3,-2),\ w_5=(2,-3).
\end{aligned}
\]
Os vértices \(v_i,w_i\) correspondem, respectivamente, a \(R_B,R_A,R_C,L_B,L_A,L_C\).

Triangule cada polígono pelo leque a partir do centro \(o=(0,0)\). Defina \(F(o)=o\), \(F(v_i)=w_i\), e estenda \(F\) afim em cada triângulo
\[
[o,v_i,v_{i+1}]\longrightarrow[o,w_i,w_{i+1}],
\]
com índices módulo 6. Em coordenadas baricêntricas,
\[
F(\lambda_0o+\lambda_1v_i+\lambda_2v_{i+1})
=\lambda_0o+\lambda_1w_i+\lambda_2w_{i+1},
\qquad \lambda_0+\lambda_1+\lambda_2=1.
\]

Os dois polígonos são estritamente convexos e cada triângulo do leque tem orientação positiva. A transformação em cada triângulo tem determinante positivo
\[
\frac{\det(w_i,w_{i+1})}{\det(v_i,v_{i+1})}>0.
\]
As aplicações coincidem nas arestas compartilhadas. Portanto, colam-se numa aplicação PL bijetiva e orientada \(F:D_-\to D_+\), levando os seis pontos marcados aos correspondentes.

## 3. Verificação computacional

Verificador: verificadores/tn_v_008_marked_boundary_pl_map.py. Ele:
1. lê os seis caminhos diretamente do SVG;
2. confere a ordem dos extremos em ambos os painéis;
3. verifica convexidade estrita dos dois hexágonos racionais;
4. verifica os seis determinantes dos triângulos do leque e suas razões exatas.

A CI dedicada 53190584388 concluiu com sucesso. A verificação é combinatória e racional; não usa aproximações numéricas.

## 4. Limite essencial

A construção resolve a correspondência PL **entre discos abstratos com os seis pontos de fronteira marcados**. Ela não fornece ainda:
- uma realização dos dois discos marcados como vizinhanças planas específicas dos seis extremos no sistema de coordenadas do SVG;
- uma extensão/camisa PL que transporte as poligonais efetivas aos discos abstratos mantendo os segmentos internos controlados;
- uma interpolação dos três fios com extremos fixos e sem cruzamentos extras em todos os parâmetros;
- uma isotopia ambiente relativa à fronteira.

Assim, AH.7.831 supera a obstrução de ordem cíclica da AH.7.830 e constrói a identificação abstrata da fronteira, mas não resolve a correspondência geométrica completa do TN-V-008.

## 5. Próximo passo

AH.7.832: construir explicitamente as cartas PL/camisas entre os seis extremos reais do SVG e os seis pontos marcados dos discos, ou demonstrar que uma escolha de discos de tangle com fronteira fixa realiza diretamente a identificação construída. Somente depois disso deve ser tentada a interpolação dos arcos poligonais.
