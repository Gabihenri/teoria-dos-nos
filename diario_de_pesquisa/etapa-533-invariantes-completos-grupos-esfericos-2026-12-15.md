# Etapa 533 — invariantes completos dos grupos esféricos — 15/12/2026

## Objetivo

Determinar se os parâmetros \((\Delta,|p|)\) podem ser recuperados abstratamente do grupo fundamental nos preenchimentos esféricos da família do trevo.

## Dados geométricos e de grupo

Mantemos \(\Delta=|p-6q|\), \(\gcd(p,q)=1\), \(p\ne0\). Para \(\Delta=1\), o grupo é cíclico de ordem \(|p|\), gerado por \(h\).

Para \(2\leq\Delta\leq5\), a etapa 527 identifica
\[
Z(G)=\langle h\rangle,\qquad |Z(G)|=2|p|.
\]
A projeção de Seifert tem quociente triangular orientado
\[
G/\langle h\rangle\cong\Delta(2,3,\Delta),
\]
de ordens \(6,12,24,60\), respectivamente. Portanto, pelo teorema do homomorfismo,
\[
|G|=|Z(G)|\,|\Delta(2,3,\Delta)|.
\]

## Invariantes abstratos

A razão
\[
\rho(G)=\frac{|G|}{|Z(G)|}
\]
é um invariante de isomorfismo de grupos finitos. Na família:
\[
\boxed{
\rho(G)=
\begin{cases}
1,&\Delta=1,\\
6,&\Delta=2,\\
12,&\Delta=3,\\
24,&\Delta=4,\\
60,&\Delta=5.
\end{cases}}
\]
Os cinco valores são distintos. Assim, \(\rho(G)\) recupera \(\Delta\) unicamente.

Uma vez conhecido \(\Delta\), o tamanho do centro recupera \(|p|\):
\[
\boxed{
|p|=
\begin{cases}
|Z(G)|,&\Delta=1,\\
|Z(G)|/2,&2\leq\Delta\leq5.
\end{cases}}
\]

Para \(\Delta=1\), \(G\) é cíclico e \(Z(G)=G\). Para \(2\leq\Delta\leq5\), o quociente triangular não é trivial e o grupo não é cíclico; a fórmula do centro permite distinguir o caso cíclico. Portanto não há colisão entre \(\Delta=1\) e os demais casos.

## Teorema de classificação por isomorfismo

Sejam \(G_{p/q}\) e \(G_{p'/q'}\) grupos fundamentais de preenchimentos primitivos com \(1\leq\Delta,\Delta'\leq5\), excluindo \(p=0\). Então:
\[
\boxed{
G_{p/q}\cong G_{p'/q'}
\iff
\Delta=\Delta'\ \text{e}\ |p|=|p'|.
}
\]

A implicação direta decorre dos invariantes abstratos \(|G|/|Z(G)|\) e \(|Z(G)|\). A recíproca para \(\Delta\) fixo e \(|p|\) fixo é a classificação das extensões centrais da etapa 532 (e, para \(\Delta=1\), ambos os grupos são cíclicos de mesma ordem).

Este é um teorema de classificação dos grupos fundamentais dentro da faixa esférica indicada. Não afirma classificação de homeomorfismo das variedades, nem inclui \(\Delta=0\) ou os regimes não esféricos \(\Delta\geq6\).

## Tabela de invariantes

| \(\Delta\) | Quociente triangular | \(|G|/|Z(G)|\) | \(|Z(G)|\) |
|---:|---|---:|---:|
| 1 | trivial | 1 | \(|p|\) |
| 2 | \(S_3\) | 6 | \(2|p|\) |
| 3 | \(A_4\) | 12 | \(2|p|\) |
| 4 | \(S_4\) | 24 | \(2|p|\) |
| 5 | \(A_5\) | 60 | \(2|p|\) |

## Verificação computacional

O script percorre inclinações primitivas \(p=6q\pm\Delta\) numa faixa simétrica de \(q\), verifica as fórmulas de ordem e centro e confirma que os cinco valores de \(|G|/|Z(G)|\) são distintos. A rotina verifica as consequências aritméticas das fórmulas; as fórmulas de ordem e centro são os resultados teóricos importados das etapas 527 e 528.

## Limitações e cautelas

1. A conclusão depende da apresentação periférica e das convenções de cirurgia fixadas nas etapas anteriores.
2. O isomorfismo dos grupos não implica homeomorfismo das variedades.
3. O caso \(\Delta=0\) é especial e permanece fora do teorema.
4. A extensão dos resultados para \(\Delta\geq6\) exige invariantes para grupos infinitos e geometrias Nil/\(\widetilde{SL_2\mathbb R}\).

## Homologação

CI aprovada nas execuções `49613461028` e `49613456368`; job `verify` concluído com `success`.
