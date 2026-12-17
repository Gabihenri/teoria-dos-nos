# Etapa 583-CZ.3-AH.7.127 — obstrução no nível dos conjuntos de sessenta e sete elementos

**Data:** 17/12/2026  
**Estado:** EM HOMOLOGAÇÃO — aguardando CI.

## 1. Estrutura geradora

Para um conjunto-alvo de 67 elementos, uma subfamília mínima de geradores não unitários possui no máximo 66 membros, pois cada gerador tem um elemento privado e esses elementos são distintos.

Se há exatamente 66 geradores, os 66 elementos privados deixam um único elemento comum x. Cada gerador é então um par {x,p_i}: a família é uma estrela de 66 pares.

Com q=g2 e a soma dos números de geradores de tamanhos 2 a 66, a contagem de conjuntos de 67 elementos gerados é limitada por
\[
N_{67}\le g_{67}+\sum_{r=2}^{65}\binom ar+\binom q{66}.
\]
O último termo é a exceção estrutural da estrela: para formar um conjunto de 67 elementos a partir de pares da estrela, escolhem-se exatamente 66 folhas.

## 2. Déficit

A estimativa correspondente é
\[
\boxed{D_{67}\ge\binom m{67}
-\sum_{r=2}^{65}(65-r)\binom mr.}
\]

A expressão é um limite inferior para o déficit; não afirma que exista família que o atinja.

## 3. Comparação com AH.7.126

\[
\boxed{D_{67}-D_{66}
=\binom m{67}-\binom m{66}
-\sum_{r=2}^{65}\binom mr.}
\]

Em m=197, a razão
\[
\frac{\binom{197}{66}+\sum_{r=2}^{65}\binom{197}{r}}{\binom{197}{67}}
=\frac{83031960334386203996135692809656591710775086986005}{82843541274303534164657782118801145642309447750267}>1,
\]
e a diferença é
\[
-965.082.425.743.434.876.829.858.558.561.594.762.681.004.165.450.036<0.
\]

Em m=198, a razão
\[
\frac{\binom{198}{66}+\sum_{r=2}^{65}\binom{198}{r}}{\binom{198}{67}}
=\frac{357336950719255356324717966894341905873534210829263}{361729050449630698795299628793543933644282474146204}<1,
\]
e a diferença é
\[
7.787.192.821.955.482.200.341.286.547.285.195.237.536.670.860.936.393>0.
\]

Cada parcela \(\binom mr/\binom m{67}\), r<67, decresce com m. Portanto o primeiro limiar é m=198.

Para m≥198:
\[
\boxed{\mu(G)\le\max\{2^m-D_{67},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 198 | 401.734.139.342.375.904.897.832.347.623.293.239.577.986.854.829.020.415.341.842 |
| 199 | 803.468.448.013.883.097.774.005.318.867.715.898.673.790.832.675.762.016.075.105 |
| 200 | 1.606.937.161.221.343.503.487.512.262.812.208.045.686.743.136.239.433.114.260.566 |
| 201 | 3.213.874.735.706.050.617.348.987.828.953.005.874.391.014.588.757.028.552.943.506 |
| 202 | 6.427.750.112.393.837.024.818.242.632.777.601.295.812.865.522.099.600.201.664.071.8 |

Os valores são limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g67) tem 66 coordenadas não negativas e soma ≤m. Para universo de m elementos, as coordenadas g_{m+1},...,g67 são zero. A enumeração exaustiva reduz-se às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A auditoria usa exatamente o termo excepcional da estrela \(\binom{g_2}{66}\), sem substituir por uma soma de binomiais. A enumeração finita testa a implementação e não substitui a demonstração estrutural geral.

## 6. Arquivos e homologação

Script de análise, seis testes, workflow dedicado e certificado JSON serão associados a esta etapa. A homologação só será registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa é um limite superior combinatório. CI verde confirma testes, enumeração paramétrica e geração do certificado; não demonstra atingibilidade do limite nem substitui uma prova estrutural geral.
