# Demonstração geral do grau da família residual — auditoria Carmi–Cohen

**Data:** 17/12/2026  
**Escopo:** consequência algébrica da recorrência residual publicada na auditoria externa. Este documento não reivindica a identificação geométrica da família com o cubo residual do manuscrito.

## 1. Base algébrica

Trabalhamos em (mathbb Z[p]{1,x}), com
[
p=x-x^{-1},qquad x^2=px+1.
]
Como (x) é invertível na extensão, cada potência (x^n), para (nge0), tem representação única
[
x^n=A_n(p)+xB_n(p).
]

Multiplicando por x e usando (x^2=px+1):
[
x^{n+1}=A_nx+B_n(px+1)
=B_n+x(A_n+pB_n).
]
Logo
[
A_{n+1}=B_n,qquad B_{n+1}=A_n+pB_n.
]

Com (A_0=1,B_0=0), obtemos (A_1=0,B_1=1), (A_2=1,B_2=p). Por indução:
- para (nge1), (B_n) é mónico de grau (n-1);
- para (nge2), (A_n=B_{n-1}), de grau (n-2).

A indução do primeiro item é imediata: (B_{n+1}=A_n+pB_n); o segundo somando tem grau n e coeficiente líder 1, enquanto (A_n) tem grau no máximo n−2.

## 2. Família residual e termo líder

Para (L=2m+1), a recorrência auditada é
[
V_L=x^{4m}(x^2+x^6-x^8)
+(x^2-x^4+x^6-x^8)sum_{j=0}^{m-1}x^{4j}.
]

O primeiro bloco contém (-x^{4m+8}=-x^{2L+6}). Todos os outros monômios do primeiro bloco têm expoente no máximo (4m+6=2L+4).

No segundo bloco, o maior expoente é
[
4(m-1)+8=4m+4=2L+2.
]
Portanto o monômio (-x^{2L+6}) é o único termo de maior expoente em toda a expressão.

Na representação (x^N=A_N+xB_N), para (Nge1), (B_N) é mónico de grau (N-1), enquanto (A_N) tem grau (N-2). Assim, o coeficiente de maior grau na componente (xB(p)) de (V_L) vem exclusivamente de (-x^{2L+6}), e vale −1.

Conclui-se:
[
oxed{deg_p V_L=2L+5,qquad [p^{2L+5}]B(p)=-1.}
]

Em particular, para (L=23):
[
deg_pV_{23}=51,qquad b_{51}=-1.
]

## 3. Consequência lógica condicional

Se:
1. a expressão fechada representa de fato o estado all-positive do cubo residual (Q_ho) para cada L ímpar;
2. o host de três cruzamentos e uma componente satisfaz os parâmetros usados no limite do manuscrito;
3. a quantificação do Lema 5.8 inclui esses comprimentos L sem hipótese adicional omitida;

então a lei (deg_pV_L=2L+5) contradiz qualquer teto residual uniforme 22 quando (Lge9) (pois (2L+5>22)).

A demonstração acima fecha apenas a álgebra. As três premissas geométricas/lógicas da aplicação continuam exigindo verificação no manuscrito e no diagrama marcado. Não se conclui que a conjectura de detecção do unknot é falsa, nem que existe um nó não trivial com Jones igual a 1.

## 4. Verificação computacional

O script `scripts/verify_carmi_cohen_residual_degree.py` realiza a conversão exata para a base (1,x). A suíte foi ampliada para todos os comprimentos ímpares de 1 a 101, além dos casos destacados L=23 e L=31. A prova geral, porém, é a indução algébrica das seções 1–2; a bateria computacional é uma checagem independente de implementação.

## 5. Origem da correção da recorrência pela relação skein

A revisão externa fornece também os dados locais para a relação skein na família marcada:
[
V_1=x^2+x^6-x^8,qquad H=-x-x^5,
]
onde H é o smoothing orientado fixo. Na convenção da fonte,
[
x^{-2}V_+-x^2V_-=pV_0.
]
Multiplicando por (x^2):
[
V_+=x^4V_-+x^2pV_0.
]
Se a troca do crossing marcado no diagrama residual é de fato reduzida por um RII ao diagrama de comprimento (L-2), então (V_-=V_{L-2}), e com (V_0=H):
[
V_L=x^4V_{L-2}+x^2pH.
]
O cálculo exato em Laurent polynomials dá
[
x^2(x-x^{-1})(-x-x^5)
=x^2-x^4+x^6-x^8=C(x).
]
Isso recupera a recorrência usada nas seções anteriores.

**Separação da evidência:** a manipulação skein e a identidade (x^2pH=C(x)) foram verificadas exatamente no código desta pesquisa. A identificação geométrica (V_-=V_{L-2}), isto é, que o diagrama após a troca do crossing realmente contém o par RII cancelável sem alterar o restante do tangle marcado, ainda depende da figura/descrição da família e precisa ser reconstruída independentemente. A auditoria externa recomenda que essa identificação seja explicitada em uma figura própria; substituir um crossing arbitrário do braid usual do trevo não basta.

## 6. Família distinta: twists sobre o anchor unknot

A auditoria externa também descreve uma segunda família, que não deve ser confundida com (K_L) das seções 1–3. Começa-se com o diagrama de trevo de três cruzamentos, troca-se o cruzamento de unknotting e obtém-se um diagrama do unknot. No cruzamento marcado, adicionam-se (m) twists completos positivos. O smoothing orientado fixo é (H=-x-x^5).

Na convenção skein:
[
R_0=1,qquad R_{m+1}=x^4R_m+C(x),qquad C=x^2-x^4+x^6-x^8.
]
Resolvendo:
[
R_m=x^{4m}+Csum_{j=0}^{m-1}x^{4j}
=1+Dsum_{j=0}^{m-1}x^{4j},
]
onde
[
D=x^4-1+C=x^2+x^6-x^8-1.
]
A fatoração
[
D=-(x^2-1)(x^6-1)
]
mostra também que (D
e0).

Para (mge1), o único monômio de maior expoente é (-x^{4m+4}), vindo de (D x^{4(m-1)}); os outros termos têm expoente no máximo (4m+2). Pela redução (x^N=A_N+xB_N), o termo (x^{4m+4}) produz coeficiente (x)-componente líder de grau (4m+3), com sinal −. Portanto:
[
oxed{deg_pR_m=4m+3,quad b_{4m+3}(R_m)=-1quad(mge1).}
]
A família tem grau não limitado apesar de (R_0=1), isto é, o anchor ser o unknot. Isso mostra que a condição de anchor Jones-trivial, isoladamente, não força o smoothing (H) a ser o smoothing do unlink nem produz um teto uniforme para essa família.

**Separação geométrica:** a recorrência e a conclusão de grau são demonstradas algebricamente e testadas exatamente. A construção geométrica específica (cruzamento de unknotting, orientação anti-paralela e inserção de twists completos) ainda está apoiada na descrição/figura da auditoria externa; não a apresentamos como reconstrução visual independente concluída.

## 7. Critério geral: quando o smoothing permite grau uniformemente limitado?

A família com anchor Jones-trivial admite uma formulação mais geral. Seja (H(x)) o Jones polynomial do smoothing orientado fixo, na mesma convenção, e ponha
[
C_H(x)=x^2pH(x),qquad p=x-x^{-1}.
]
A relação skein gera
[
R_0=1,qquad R_{m+1}=x^4R_m+C_H.
]
Iterando:
[
R_m=x^{4m}+C_Hsum_{j=0}^{m-1}x^{4j}
=1+D_Hsum_{j=0}^{m-1}x^{4j},
]
onde
[
D_H=x^4-1+x^2pH.
]

**Proposição.** A família ({R_m}_{mge0}) tem grau (p) uniformemente limitado se, e somente se,
[
H(x)=-(x+x^{-1}),
]
isto é, se o smoothing tem o Jones polynomial do unlink de duas componentes.

**Prova.** Se (D_H=0), então (R_m=1) para todo m. Como (x^2p=x(x^2-1)), a equação (D_H=0) equivale, no domínio (mathbb Z[x,x^{-1}]), a
[
H=rac{1-x^4}{x^2p}=-(x+x^{-1}).
]
Reciprocamente, esse H dá (D_H=0). Se (D_H
e0), seja (d) o maior expoente de x em (D_H), com coeficiente não nulo. Em (D_Hsum_{j=0}^{m-1}x^{4j}), o termo de expoente (d+4(m-1)) vem unicamente do produto do termo líder de (D_H) por (x^{4(m-1)}); nenhum termo anterior alcança esse expoente. Logo o maior expoente cresce linearmente com m. A redução de (x^N), para N positivo, à base (1,x) tem grau (p) igual a N−1, com coeficiente líder não nulo; assim (deg_pR_m) é ilimitado. (square)

Para (H=-x-x^5),
[
D_H=x^2+x^6-x^8-1=-(x^2-1)(x^6-1)
e0,
]
e recuperamos (deg_pR_m=4m+3).

Este critério identifica precisamente o canal que falta controlar na estratégia de compressão: não basta que o anchor seja o unknot; é necessário controlar o Jones polynomial do smoothing, e o único valor que elimina o crescimento nesta família é o do unlink de duas componentes.
