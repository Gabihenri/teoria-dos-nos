# Etapa 583-CZ.3-AH.7.127 — obstrução no nível dos conjuntos de sessenta e sete elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49974013569 aprovada em 17/12/2026; artefato `ah7127-67set-obstruction` (ID 17079297873), SHA-256 `4a709a957e0ddac1b95d590cf2cf2657c5d9f99d3a4b331d843ee869dac084e6`.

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
-\sum_{r=2}^{65}(66-r)\binom mr.}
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
| 198 | 401.734.447.369.307.469.818.788.652.314.625.785.565.296.411.499.423.289.096.964 |
| 199 | 803.468.902.525.807.761.593.059.504.970.538.118.415.788.060.535.517.439.142.993 |
| 200 | 1.606.937.830.343.358.840.539.435.362.465.299.581.035.135.904.305.579.200.797.972 |
| 201 | 3.213.875.718.539.956.860.954.781.780.143.526.160.770.992.170.785.180.325.640.638 |
| 202 | 64.277.501.123.938.370.248.182.426.327.776.012.958.128.655.220.996.002.016.640.718 |

Os valores são limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g67) tem 66 coordenadas não negativas e soma ≤m. Para universo de m elementos, as coordenadas g_{m+1},...,g67 são zero. A enumeração exaustiva reduz-se às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A auditoria usa exatamente o termo excepcional da estrela \(\binom{g_2}{66}\), sem substituir por uma soma de binomiais. A enumeração finita testa a implementação e não substitui a demonstração estrutural geral.

## 6. Arquivos e homologação

Script de análise, sete testes, workflow dedicado e certificado JSON serão associados a esta etapa. A homologação só será registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa é um limite superior combinatório. CI verde confirma testes, enumeração paramétrica e geração do certificado; não demonstra atingibilidade do limite nem substitui uma prova estrutural geral.


## 8. Homologação

A execução homologatória [49974013569](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49974013569) terminou com conclusão `success`:
- sete testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17079297873`, nome `ah7127-67set-obstruction`;
- SHA-256 `4a709a957e0ddac1b95d590cf2cf2657c5d9f99d3a4b331d843ee869dac084e6`.

A homologação confirma a implementação e os testes delimitados; não demonstra atingibilidade do limite superior nem substitui a prova estrutural geral.
