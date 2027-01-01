# AH.7.832 — cartas PL explícitas dos colares do TN-V-008

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; continuação direta da AH.7.831.  
**Estado:** construção exata de dois discos poligonais de tangle e cartas PL para um disco-modelo comum. Interpolação dos fios e isotopia ambiente permanecem abertas.

## 1. Dados geométricos efetivos

Foram relidos do arquivo \`diagramas/reidemeister-III.svg\` os extremos dos seis caminhos. A ordem cíclica da fronteira é
\[
R_B,\ R_A,\ R_C,\ L_B,\ L_A,\ L_C.
\]
A leitura considera a coordenada vertical SVG (que cresce para baixo): no lado direito, os pontos aparecem de baixo para cima como B,A,C; no lado esquerdo, de cima para baixo como B,A,C.

Para cada painel, escolhemos um polígono simples de colar com dezoito vértices. Seis vértices são exatamente os extremos reais e doze vértices auxiliares fazem a fronteira passar externamente aos três fios.

### Before

\[
\begin{aligned}
&(560,430),(650,450),(680,350),(650,260),(600,275),\\
&(650,180),(650,120),(600,165),(500,80),(200,80),\\
&(70,100),(120,190),(120,250),(120,430),(70,500),\\
&(200,600),(500,600),(520,500).
\end{aligned}
\]

Os vértices marcados são 0,4,7,11,12,13, respectivamente \(R_B,R_A,R_C,L_B,L_A,L_C\).

### After

\[
\begin{aligned}
&(1400,470),(1500,500),(1520,400),(1500,350),(1400,370),\\
&(1500,250),(1500,120),(1400,155),(1300,80),(1000,80),\\
&(870,100),(920,190),(920,370),(920,430),(870,520),\\
&(1000,620),(1300,620),(1360,540).
\end{aligned}
\]

A mesma indexação marca os seis extremos correspondentes.

## 2. Simplicidade, estrela e contenção dos fios

O verificador testa todos os pares de arestas não adjacentes e não encontra auto-interseções. Para cada painel, foi escolhido um ponto racional estritamente interior que vê todas as arestas com a mesma orientação:
- Before: \(o_-=(560,290)\);
- After: \(o_+=(1380,375)\).

Os dezoito determinantes \(\det(v_i-o,v_{i+1}-o)\) são estritamente negativos em cada painel. Assim, os leques triangulam os discos poligonais sem sobreposição. Todos os vértices das poligonais dos fios pertencem ao disco; cada segmento interno evita a fronteira, exceto pelos extremos designados. O verificador confirma essas interseções exatamente.

## 3. Disco-modelo comum e cartas PL

Usamos o decágono? Não: o disco-modelo tem dezoito vértices racionais, com orientação horária:
\[
\begin{aligned}
&(100,0),(94,-34),(77,-64),(50,-87),(17,-98),(-17,-98),\\
&(-50,-87),(-77,-64),(-94,-34),(-100,0),(-94,34),(-77,64),\\
&(-50,87),(-17,98),(17,98),(50,87),(77,64),(94,34).
\end{aligned}
\]
Os índices marcados 0,4,7,11,12,13 correspondem aos rótulos \(R_B,R_A,R_C,L_B,L_A,L_C\). Os demais vértices definem as subdivisões auxiliares da fronteira.

Em cada painel, seja \(o\) o ponto interior indicado acima e \(o_*\) a origem do modelo. Triangulamos ambos os discos pelos dezoito triângulos de leque. Definimos \(F(o)=o_*\), enviamos cada vértice de fronteira ao vértice-modelo de mesmo índice e estendemos \(F\) afim em cada triângulo.

Todos os determinantes de origem e destino são estritamente negativos; logo, cada razão de determinantes é positiva. As aplicações afins coincidem nas arestas compartilhadas e as dezoito peças cobrem os discos. Isso fornece homeomorfismos PL explícitos
\[
F_-\colon D_-\to D_*,\qquad F_+\colon D_+\to D_*,
\]
que levam os seis extremos SVG aos mesmos seis pontos marcados do disco-modelo.

## 4. Verificação reproduzível

Verificador: \`verificadores/tn_v_008_pl_collar_charts.py\`.

O script:
1. lê os caminhos do SVG;
2. confere que os extremos coincidem exatamente com os seis vértices marcados de cada colar;
3. verifica simplicidade dos polígonos e os dezoito determinantes estritamente negativos de cada leque;
4. verifica, com aritmética racional, que todos os segmentos dos fios ficam dentro dos discos e só tocam a fronteira nos extremos designados;
5. calcula as dezoito razões exatas de determinantes das cartas para o disco-modelo.

A CI AH.7.832 executará esse verificador. A certificação é relativa aos colares, às cartas PL e à contenção dos fios.

## 5. Limites e próximo passo

Ainda não se provou:
- que a composição \(F_+^{-1}\circ F_-\) leve cada poligonal Before à poligonal After;
- que haja uma isotopia dos três fios dentro do disco-modelo mantendo os seis pontos marcados fixos;
- que todos os parâmetros intermediários evitem cruzamentos extras;
- que a isotopia planar possa ser estendida à isotopia ambiente espacial com os dados de altura A>B>C.

Próxima etapa AH.833: transportar exatamente as seis poligonais para o disco-modelo, obter uma parametrização comum dos três fios e estudar uma isotopia relativa aos seis pontos marcados. O controle de cruzamentos em todos os parâmetros deverá ser demonstrado, não presumido.
