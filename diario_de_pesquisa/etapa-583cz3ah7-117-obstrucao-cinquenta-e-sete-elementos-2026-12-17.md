# Etapa 583-CZ.3-AH.7.117 — obstrução no nível dos conjuntos de cinquenta e sete elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 57 elementos, uma subfamília mínima de geradores não unitários possui no máximo 56 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 56 geradores, os 56 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 56 pares.

Com q=g2 e a=g2+...+g56:
\[
\boxed{N_{57}\le g_{57}+\sum_{r=2}^{55}\binom ar+\binom q{56}.}
\]

## 2. Déficit

\[
\boxed{D_{57}\ge\binom m{57}
-\sum_{r=2}^{55}(56-r)\binom mr.}
\]

## 3. Comparação com AH.7.116

\[
\boxed{D_{57}-D_{56}
=\binom m{57}-\binom m{56}
-\sum_{r=2}^{55}\binom mr.}
\]

Em m=167, a razão
\[
\frac{\binom{167}{56}+\sum_{r=2}^{55}\binom{167}{r}}{\binom{167}{57}}
=\frac{21131119335273014674564038996544068784057}{21066447139038061722258388112473035890790}>1,
\]
portanto
\[
D_{57}-D_{56}=-7.171.370.496.101.462.975.269.015.232.868.695.468.591.096<0.
\]

Em m=168, a razão
\[
\frac{\binom{168}{56}+\sum_{r=2}^{55}\binom{168}{r}}{\binom{168}{57}}
=\frac{6959679122088924886138439600966031918695659}{7057070003765687270995098230398174473541760}<1,
\]
portanto
\[
D_{57}-D_{56}=48.792.831.720.057.954.813.185.973.345.503.419.977.896.601>0.
\]

Cada parcela \(\binom mr/\binom m{57}\), r<57, decresce com m. Logo, o primeiro limiar é m=168.

Para m≥168:
\[
\boxed{\mu(G)\le\max\{2^m-D_{57},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 168 | 374.144.017.559.963.365.378.216.702.110.515.412.384.972.489.881.776 |
| 169 | 748.288.083.912.758.450.814.388.217.407.004.170.273.364.957.669.225 |
| 170 | 1.496.576.328.546.753.054.005.566.824.909.958.842.794.380.786.219.570 |
| 171 | 2.993.153.025.747.977.476.358.027.921.469.148.973.711.041.387.857.379 |
| 172 | 5.986.306.788.804.897.689.409.844.386.236.760.523.666.642.406.541.940 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g57) possui 56 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g57 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7117-57set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49970903909** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17078986194`, nome `ah7117-57set-obstruction`;
- SHA-256 do ZIP do artefato: `f8513f5b41dc19bd3adf4272da620143ed528e0fdbe0b0f3cdc1d965065c0e7a`.

**Conclusão:** AH.7.117 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
