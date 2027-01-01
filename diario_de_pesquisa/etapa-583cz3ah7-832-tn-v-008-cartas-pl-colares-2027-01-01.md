# AH.7.832 — cartas PL explícitas dos colares do TN-V-008

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; continuação direta da AH.7.831.  
**Estado:** construção exata de dois discos poligonais de tangle e cartas PL para um disco-modelo comum. Interpolação dos fios e isotopia ambiente permanecem abertas.

## 1. Dados geométricos efetivos

Foram relidos do arquivo \`diagramas/reidemeister-III.svg\` os extremos dos seis caminhos. A ordem cíclica correta na fronteira é
\[
R_B,\ R_A,\ R_C,\ L_B,\ L_A,\ L_C.
\]
A leitura considera a coordenada vertical SVG (que cresce para baixo): no lado direito, os pontos aparecem de baixo para cima como B,A,C; no lado esquerdo, de cima para baixo como B,A,C.

Para cada painel, escolhemos um decágono de colar com seis vértices marcados exatamente nos extremos reais e quatro vértices auxiliares para fechar as partes superior e inferior da fronteira.

### Before

\[
\begin{aligned}
&(560,430),(600,275),(600,165),(600,100),(140,100),\\
&(120,190),(120,250),(120,430),(140,500),(600,500).
\end{aligned}
\]

Os vértices marcados são 0,1,2,5,6,7, respectivamente \(R_B,R_A,R_C,L_B,L_A,L_C\).

### After

\[
\begin{aligned}
&(1400,470),(1400,370),(1400,155),(1400,100),(940,100),\\
&(920,190),(920,370),(920,430),(940,520),(1400,520).
\end{aligned}
\]

A mesma indexação marca os seis extremos correspondentes.

## 2. Convexidade e inclusão dos fios

Os dois decágonos são fracamente convexos no sentido horário: todos os produtos vetoriais de três vértices consecutivos são não positivos, e os dez determinantes do leque a partir do centroide são estritamente negativos. Há trechos retos com três vértices consecutivos, correspondentes aos pontos marcados que estão no mesmo lado vertical; isso não degenera os triângulos do leque porque o centroide é estritamente interior.

Cada vértice de cada poligonal SVG está no decágono ou em seu interior. Como o decágono é convexo, os segmentos entre vértices consecutivos também permanecem no disco. Os seis extremos são exatamente os vértices marcados da fronteira; os demais vértices das poligonais ficam no interior.

## 3. Disco-modelo comum e cartas PL

Usamos o decágono-modelo racional, com orientação horária:
\[
\begin{aligned}
&(10,0),(8,-6),(3,-10),(-3,-10),(-8,-6),\\
&(-10,0),(-8,6),(-3,10),(3,10),(8,6).
\end{aligned}
\]
Os índices marcados 0,1,2,5,6,7 correspondem aos mesmos rótulos \(R_B,R_A,R_C,L_B,L_A,L_C\). Os índices 3,4,8,9 são vértices auxiliares de fronteira.

Em cada painel, seja \(o\) o centroide do decágono e \(o_*\) o centroide do modelo. Triangulamos ambos os discos pelos dez triângulos de leque. Definimos \(F(o)=o_*\), enviamos cada vértice de fronteira ao vértice-modelo de mesmo índice e estendemos \(F\) afim em cada triângulo.

Todos os determinantes de origem e destino são estritamente negativos; logo, cada razão de determinantes é positiva. As aplicações afins coincidem nas arestas compartilhadas e as dez peças cobrem os discos. Isso fornece homeomorfismos PL explícitos
\[
F_-\colon D_-\to D_*,\qquad F_+\colon D_+\to D_*,
\]
que levam os seis extremos SVG aos mesmos seis pontos marcados do disco-modelo.

Assim, a correspondência abstrata da AH.831 ganha uma realização por colares poligonais concretos, ancorados nos extremos efetivos do SVG.

## 4. Verificação reproduzível

Verificador: \`verificadores/tn_v_008_pl_collar_charts.py\`.

O script:
1. lê os caminhos do SVG;
2. confere que os extremos coincidem exatamente com os seis vértices marcados de cada decágono;
3. verifica convexidade fraca e os dez determinantes estritamente negativos de cada leque;
4. verifica, com aritmética racional, que todos os vértices das poligonais pertencem aos respectivos discos;
5. calcula as dez razões exatas de determinantes das cartas para o disco-modelo.

A CI AH.7.832 deve executar esse verificador. A certificação é relativa aos colares e à marcação da fronteira.

## 5. Limites e próximo passo

Ainda não se provou:
- que a composição \(F_+^{-1}\circ F_-\) leve cada poligonal Before à poligonal After;
- que haja uma isotopia dos três fios dentro do disco-modelo mantendo os seis pontos marcados fixos;
- que todos os parâmetros intermediários evitem cruzamentos extras;
- que a isotopia planar possa ser estendida à isotopia ambiente espacial com os dados de altura A>B>C.

Próxima etapa AH.833: transportar exatamente as seis poligonais para o disco-modelo, obter uma parametrização comum dos três fios e estudar uma isotopia relativa aos seis pontos marcados. O controle de cruzamentos em todos os parâmetros deverá ser demonstrado, não presumido.
