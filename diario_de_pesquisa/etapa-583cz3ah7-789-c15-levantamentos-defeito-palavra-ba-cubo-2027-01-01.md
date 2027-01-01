# AH.7.789-C15 — levantamentos integrais e defeito de (ba)^3

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run 53135206283; job verify, etapa Verify exact integral lifts and cube defect).

## Auditoria de homologações anteriores

- AH.7.734: a execução antiga 53123518903 falhou. Após reforço do teste da lei de escala dos fatores de Smith, a execução 53132800493 concluiu com sucesso; job verify, etapa Verify quotient lattice layers. AH.7.734 está homologada por essa execução corrigida.
- AH.7.760: não há workflow nem CI própria identificada. É uma redução estrutural/formulação matemática, não uma etapa homologada por CI.

## Construção integral do centro e dos levantamentos

Nos grupos auxiliares N_v dos modelos M1–M3, o centro foi escrito
em uma base integral T⊕Z², com T≅C2². Pondo m=2^k, os vetores
quadrados dos três geradores não centrais são:

- M1: q1=(-1,0,m,0), q2=(0,-1,0,3m), q3=(0,0,1,0).
- M2: q1=(-1,0,0,3m/2), q2=(0,-1,m,0), q3=(0,0,1,0).
- M3: q1=(-1,0,0,3m/2), q2=(0,-1,m,m/2), q3=(0,0,1,0).

As duas primeiras coordenadas são torsão módulo 2; as duas
últimas são coordenadas livres inteiras. Os comutadores não
triviais são c1=(1,0,0,0) para [x1,x3] e
c2=(0,1,0,0) para [x2,x3]. O terceiro comutador é trivial.

Para um par de isometrias (A,B), escolhemos um mapa central integral
C(t,f)=(Bt+Ff mod 2, Uf), com U∈GL(2,Z) e F∈M2(F2).
Cada uma das oito escolhas compatíveis módulo 2 para a e b foi
levantada a U integral unimodular (a matriz 0/1 correspondente).
As imagens dos geradores foram construídas como
x_i ↦ X(Ae_i) z_i, com a parte livre de z_i igual a metade da
diferença C(q_i)-q(Ae_i); a parte de torsão é o twist livre em T.
As relações de quadrados e comutadores foram verificadas exatamente.

## Cubo canônico

Para a=(2 3) e b=(1 2), os levantamentos canônicos satisfazem,
em todos os quatro casos representativos (M1,k=1; M1,k=2;
M2,k=2; M3,k=2):
- b~²=1;
- a~² é o twist central x2↦x2 c1, fixando x1 e x3;
- w=(b~a~)^3 é o twist central
  x1↦x1 c2, x2↦x2 c1c2, x3↦x3;
- w fixa o centro integral ponto a ponto.

Portanto, para essas escolhas, o defeito do relator está em
H=Hom(V,T) e não na parte que atua não trivialmente no centro.
Ele é explícito e não trivial.

## Variação dos levantamentos

1. **Resíduos dos mapas centrais C0 módulo 2.** Foram testadas as
   64 combinações dos oito mapas para a e dos oito para b:
   - M1,k=1: (a~²=b~²=1) 0/64; w=1 4/64; ambos 0/64.
   - M1,k=2: 0/64; 0/64; 0/64.
   - M2,k=2: 1/64; 4/64; 0/64.
   - M3,k=2: 2/64; 4/64; 1/64.

2. **Twists H=Hom(V,T).** Para um par fixo de mapas centrais
   integrais canônicos, foram enumerados os 64 twists de cada
   levantamento, isto é, 4096 pares:
   - a~²=b~²=1: 64/4096;
   - w=1: 1024/4096;
   - ambas as condições: 32/4096.
   Esses twists pertencem a H; não devem ser confundidos com C0.

3. **Amostra de elementos integrais de C0.** Foram construídos
   20 automorfismos-kernel por gerador, usando cinco matrizes
   U unimodulares que estabilizam W módulo 2 e quatro matrizes
   F que anulam W. Para os 400 pares de modificações:
   - M1,k=1: local 0/400; w=1 4/400; ambas 0/400; 180 defeitos distintos.
   - M1,k=2: 0/400; 0/400; 0/400; 45 defeitos distintos.
   - M2,k=2: 1/400; 4/400; 1/400; 180 defeitos distintos.
   - M3,k=2: 2/400; 4/400; 1/400; 72 defeitos distintos.

A amostra demonstra que o defeito muda sob modificações integrais
de C0; não é uma enumeração exaustiva do grupo infinito C0.

Um exemplo explícito em M1,k=1 toma u_a=1 e u_b com
U_b=[[1,1],[0,1]], F_b=0, que pertence a C0 pois estabiliza
W=<e1> módulo 2. Para os levantamentos modificados, a ação do
cubo sobre a base livre (f1,f2) do centro é
f1↦f1, f2↦3f1+f2, isto é,
U_w=[[1,3],[0,1]]. Portanto, uma mudança integral em C0 pode
introduzir uma componente não trivial na parte livre do centro.

## Fórmula geral de mudança

Se levantamentos integrais a~ e b~ forem modificados por
u_a,u_b∈C0, ponha x=b~a~, c=u_b alpha_b(u_a) e
alpha_g(u)=g~u g~^{-1}. Então
(b~'a~')^3=c alpha_x(c) alpha_x²(c) x³,
sem hipótese de que C0 seja abeliano.

## Limites

A CI verifica uma apresentação integral dos grupos auxiliares N_v
codificados e os levantamentos nela construídos. Não identifica
esses modelos com a colagem topológica original C15. Além disso,
a e b são apenas um transpositor escolhido em cada fator D8:
mesmo anular a², b² e (ba)³ não fornece, sozinho, seções completas
dos dois fatores, pois faltam os outros geradores e todas as
relações internas de D8 e de amalgamação.

A cisão da extensão integral global continua sem decisão.
A identificação da classe de Whitehead do problema original C15
permanece em aberto.

Verificador: verificadores/ah7789_c15_integral_lift_defect_finite_model.py.
