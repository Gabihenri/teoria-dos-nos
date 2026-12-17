# Etapa 583-CZ.3-AH.7.124 — obstrução no nível dos conjuntos de sessenta e quatro elementos

**Data:** 17/12/2026  
**Estado:** EM HOMOLOGAÇÃO — aguardando CI.

## 1. Estrutura geradora

Em um conjunto de 64 elementos, uma subfamília mínima de geradores não unitários possui no máximo 63 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 63 geradores, os 63 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 63 pares.

Com q=g2 e a=g2+...+g63:
\[
\boxed{N_{64}\le g_{64}+\sum_{r=2}^{62}\binom ar+\binom q{63}.}
\]

## 2. Déficit

\[
\boxed{D_{64}\ge\binom m{64}
-\sum_{r=2}^{62}(63-r)\binom mr.}
\]

## 3. Comparação com AH.7.123

\[
\boxed{D_{64}-D_{63}
=\binom m{64}-\binom m{63}
-\sum_{r=2}^{62}\binom mr.}
\]

Em m=188, a razão
\[
\frac{\binom{188}{63}+\sum_{r=2}^{62}\binom{188}{r}}{\binom{188}{64}}
=\frac{1414054121844509374036830165058449546300226072827619}{1410560397859778650097864708541253193416373417114250}>1,
\]
e a diferença é
\[
-3.493.723.984.730.723.938.965.456.517.196.352.883.852.655.713.369<0.
\]

Em m=189, a razão
\[
\frac{\binom{189}{63}+\sum_{r=2}^{62}\binom{189}{r}}{\binom{189}{64}}
=\frac{1052950659992406039611776799671888728785634478046465}{1066383660781992659473985719657187414222778303338373}<1,
\]
e a diferença é
\[
26.866.001.579.173.239.724.417.807.097.705.973.708.742.876.505.838.816>0.
\]

Cada parcela \(\binom mr/\binom m{64}\), r<64, decresce com m. Logo, o primeiro limiar é m=189.

Para m≥189:
\[
\boxed{\mu(G)\le\max\{2^m-D_{64},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 189 | 784637496818724057443865523077197718642562747840694348177 |
| 190 | 1569275020503449694060970770572235407882496369969039291699 |
| 191 | 3138550128592352095103108592328903761949811130506341773173 |
| 192 | 6277100457679056116926782170673378420001993538128197245047 |
| 193 | 12554201316346816087294694313377898632208729630487421875715 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g64) possui 63 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g64 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7124-64set-obstruction.json` associados à etapa. A homologação final será registrada somente após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.
