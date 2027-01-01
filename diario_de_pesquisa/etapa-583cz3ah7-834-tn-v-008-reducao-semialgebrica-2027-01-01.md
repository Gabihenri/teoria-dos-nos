# AH.7.834 — redução semialgébrica da interpolação PL com extremos fixos

**Data:** 01/01/2027  
**Escopo:** Teoria dos Nós; TN-V-008, continuação da AH.833.  
**Estado:** construída uma candidata PL com extremos fixos e redução exata a um conjunto finito de polinômios de evento. A propriedade de isotopia ainda não foi certificada.

## 1. Subdivisão comum

As poligonais transportadas pela AH.833 têm números de vértices possivelmente distintos. Para cada fio, atribuímos aos vértices de cada poligonal os parâmetros racionais uniformes \(k/m\), onde \(m\) é o número de segmentos. Tomamos a união das partições Before e After. Avaliamos ambas as poligonais nessa mesma subdivisão, obtendo listas com os mesmos parâmetros e os mesmos extremos.

A parametrização é apenas uma escolha PL explícita para formular uma candidata. Não se afirma que seja a parametrização geometricamente privilegiada.

## 2. Candidata de interpolação

Para cada vértice da subdivisão comum, definimos
\[
H_i(t)=(1-t)P_i^-+tP_i^+,\qquad 0\leq t\leq1.
\]
Os seis extremos são fixos porque as cartas da AH.833 os enviam aos mesmos seis pontos marcados do disco-modelo. Entre vértices consecutivos, estendemos \(H_t\) linearmente no parâmetro do fio.

Isso define uma família contínua de mapas PL dos três intervalos no disco-modelo. Não se conclui ainda que cada \(H_t\) seja uma imersão regular nem que o sistema de arcos tenha somente os cruzamentos pretendidos.

## 3. Polinômios de evento

As coordenadas de cada vértice são afins em \(t\). Para cada par de segmentos de fios distintos, calculamos os quatro determinantes de orientação que testam a posição dos extremos de um segmento relativamente à reta suporte do outro.

Cada determinante é um polinômio racional de grau no máximo dois:
\[
\Delta(t)=c_0+c_1t+c_2t^2,\qquad c_i\in\mathbb Q.
\]
Uma mudança de sinal, tangência ou alinhamento colinear só pode ocorrer em uma raiz de um desses polinômios. Portanto, a análise da candidata reduz-se a um conjunto finito e explícito de eventos algébricos.

O verificador AH.834 reconstrói as poligonais diretamente do SVG, repete o transporte exato da AH.833, forma as subdivisões comuns e calcula todos os coeficientes racionais. Também verifica que os extremos permanecem fixos.

## 4. Limite lógico

A obtenção dos polinômios não certifica que a candidata seja uma isotopia. É necessário:
1. isolar todas as raízes em \(0<t<1\);
2. agrupar eventos simultâneos;
3. determinar se cada evento é um cruzamento permitido, um contato tangencial ou uma degeneração proibida;
4. verificar os intervalos abertos entre eventos;
5. confirmar que a ordem espacial A>B>C pode ser mantida no levantamento.

Se a candidata linear falhar, isso não provará inexistência de outra isotopia. Apenas rejeitará essa parametrização específica.

## 5. Próxima etapa

AH.835: isolamento exato das raízes dos polinômios de evento e classificação da primeira obstrução da candidata. Se todos os eventos forem compatíveis, construir certificados de sinais por intervalos; caso contrário, procurar uma parametrização alternativa sem confundir falha da candidata com obstrução topológica.
