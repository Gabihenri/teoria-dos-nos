# AH.7.825-C15 — testemunhas explícitas de seções integrais D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53153103918, job 164596544386, etapa Verify explicit D8 section witnesses.

## Resultado

Foram extraídas testemunhas explícitas de seções D8 integrais
para M2 e M3, k=1. As matrizes dos blocos livres e os twists
são:

### M2
\[
U_r=\begin{pmatrix}-1&-2\\1&1\end{pmatrix},
\quad
\tau_r=(0,0,1,0,0,0),
\]
\[
U_s=\begin{pmatrix}-1&0\\1&1\end{pmatrix},
\quad
\tau_s=(0,0,1,0,0,0).
\]

### M3
\[
U_r=\begin{pmatrix}-1&-2\\1&1\end{pmatrix},
\quad
\tau_r=(0,0,0,1,0,0),
\]
\[
U_s=\begin{pmatrix}-1&0\\1&1\end{pmatrix},
\quad
\tau_s=(0,1,0,0,0,1).
\]

Em ambos os casos, as matrizes são unimodulares e as
aplicações integrais construídas satisfazem exatamente
\[
R^4=S^2=SRSR=1.
\]
A verificação compara as aplicações nos geradores integrais
do grupo auxiliar, não apenas as reduções módulo 2.

As famílias individuais na janela |Uᵢⱼ|≤2 têm 256
levantamentos de R e 64 de S por modelo. A testemunha
acima é um elemento explícito dessas famílias.

## Relação com AH.824

A AH.824 descartou a fibra da reflexão específica de AH.802,
na qual não havia levantamentos individuais de ordem 4 ou 2.
As testemunhas acima usam outros blocos livres U_r,U_s.
Logo, não há contradição: a fibra AH.802 falha, mas existem
outras fibras com seções D8 completas.

## Alcance e limites

Isso prova que a extensão integral dos modelos auxiliares
M2/M3, k=1, admite seção D8. Combinado com AH.790, que
construiu seções S4 nos casos M1 k=1,…,8 e M2/M3 k=2,…,8,
a extensão auxiliar cinde em todos os casos codificados
cobertos por esses resultados.

A busca que originou as famílias foi limitada a entradas
|Uᵢⱼ|≤2; isso não limita a validade das testemunhas
explícitas, mas impede usar as contagens como classificação
global de todas as seções.

Não identifica os modelos auxiliares com a colagem original
C15 e não determina Wh(C15).
