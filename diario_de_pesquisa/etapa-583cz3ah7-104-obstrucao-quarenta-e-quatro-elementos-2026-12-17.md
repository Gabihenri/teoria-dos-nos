# Etapa 583-CZ.3-AH.7.104 — obstrução no nível dos conjuntos de quarenta e quatro elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 44 elementos, uma subfamília mínima de geradores não unitários tem no máximo 43 membros, pois cada gerador possui um elemento privado distinto.

Se existem exatamente 43 geradores, os 43 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; logo, a família é uma estrela de 43 pares.

Com q=g2 e a=g2+...+g43:
\[
\boxed{N_{44}\le g_{44}+\sum_{r=2}^{42}\binom ar+\binom q{43}.}
\]

## 2. Déficit

\[
\boxed{D_{44}\ge\binom m{44}
-\sum_{r=2}^{42}(43-r)\binom mr.}
\]

## 3. Primeiro limiar de melhoria

\[
D_{44}-D_{43}=\binom m{44}-\sum_{r=2}^{43}\binom mr.
\]

Em m=128:
\[
\frac{\sum_{r=2}^{43}\binom{128}{r}}{\binom{128}{44}}
=\frac{86586655935494437896452937270343}{86161462435595153670075672891000}>1.
\]
Em m=129:
\[
\frac{\sum_{r=2}^{43}\binom{129}{r}}{\binom{129}{44}}
=\frac{8164327350336583502800212091481177}{8303430818131502368099116170430900}<1.
\]
Cada parcela \(\binom mr/\binom m{44}\), r<44, decresce com m; portanto, o primeiro limiar é m=129.

Diferenças exatas:
- m=128: −215.998.297.948.836.386.999.650.304.706.244;
- m=129: +1.112.827.742.359.350.922.391.232.631.597.784.

Para m≥129:
\[
\boxed{\mu(G)\le\max\{2^m-D_{44},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D44 | limite universal |
|---:|---:|---:|
| 129 | 9.287.926.811.799.964.640.984.963.102.379.500 | 680.555.445.915.065.126.962.108.229.900.434.043.412 |
| 130 | 17.463.025.881.240.578.359.578.693.573.155.927 | 1.361.112.004.657.872.615.275.138.851.033.499.689.897 |
| 131 | 31.155.571.939.505.431.177.984.388.642.100.685 | 2.722.227.779.795.568.202.275.818.875.065.503.590.963 |
| 132 | 53.616.005.129.763.933.799.308.014.061.236.451 | 5.444.464.254.729.885.651.480.194.410.894.230.146.845 |
| 133 | 89.841.732.761.034.010.485.294.501.676.548.525 | 10.888.945.899.737.269.796.817.502.143.314.906.218.067 |

São limites superiores; não afirmam atingibilidade.

## 5. Auditoria paramétrica

O vetor (g2,...,g44) tem 43 coordenadas. Para universo de m elementos, g_{m+1},...,g44 são zero. Enumeram-se exatamente as coordenadas viáveis g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178.

A enumeração finita não substitui a demonstração estrutural geral.

## 6. Arquivos e homologação

Script, testes, workflow e certificado \`artifacts/ah7104-44set-obstruction.json\` são associados a esta etapa. A homologação final será registrada após CI verde.


## 7. Homologação

A execução homologatória **49967156727** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- auditoria e upload do certificado aprovados;
- artefato ID \`17075654155\`, nome \`ah7104-44set-obstruction\`;
- SHA-256 \`f48d7e9c038606a13fdbd58f5fba1ea4657ef4a4d6c0074859203fb2795443b5\`.

**Conclusão:** AH.7.104 homologada. A CI valida implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
