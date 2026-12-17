# Etapa 583-CZ.3-AH.7.105 — obstrução no nível dos conjuntos de quarenta e cinco elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 45 elementos, uma subfamília mínima de geradores não unitários possui no máximo 44 membros: cada gerador tem um elemento privado, e esses elementos são distintos.

Se existem exatamente 44 geradores, os 44 elementos privados deixam um único elemento x. Todos os geradores são pares {x,p_i}; a família é uma estrela de 44 pares.

Com q=g2 e a=g2+...+g44:
\[
\boxed{N_{45}\le g_{45}+\sum_{r=2}^{43}\binom ar+\binom q{44}.}
\]

## 2. Déficit

\[
\boxed{D_{45}\ge\binom m{45}
-\sum_{r=2}^{43}(44-r)\binom mr.}
\]

## 3. Primeiro limiar de melhoria sobre AH.7.104

\[
D_{45}-D_{44}=\binom m{45}-\sum_{r=2}^{44}\binom mr.
\]

Em m=131:
\[
\frac{\sum_{r=2}^{44}\binom{131}{r}}{\binom{131}{45}}
=\frac{10575391988843733606287195196191}{10525532703009071306644094409400}>1.
\]
Em m=132:
\[
\frac{\sum_{r=2}^{44}\binom{132}{r}}{\binom{132}{45}}
=\frac{21482497419188810159683900313787}{21842529266667100589182672447360}<1.
\]
Cada parcela \(\binom mr/\binom m{45}\), r<45, decresce com m. Logo, o primeiro limiar é m=132.

Diferenças exatas:
- m=131: −1.384.692.086.200.241.385.688.195.050.759.652;
- m=132: +7.310.446.663.046.687.170.972.568.172.199.765.

Para m≥132:
\[
\boxed{\mu(G)\le\max\{2^m-D_{45},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | déficit D45 | limite universal |
|---:|---:|---:|
| 132 | 60.926.451.792.810.620.970.280.582.233.436.216 | 5.444.456.944.283.222.604.793.023.438.326.057.947.080 |
| 133 | 114.542.456.922.574.554.769.588.596.294.667.123 | 10.888.921.199.013.108.256.273.217.849.220.288.099.469 |
| 134 | 204.384.189.683.608.565.254.883.097.971.210.062 | 21.777.867.098.750.378.053.090.719.992.535.194.323.122 |
| 135 | 351.835.372.049.110.909.343.804.908.670.196.233 | 43.555.791.130.508.074.212.402.605.946.357.660.870.135 |
| 136 | 589.804.729.462.009.376.355.687.242.795.950.404 | 87.111.696.127.030.784.637.247.543.815.289.866.182.332 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g45) possui 44 coordenadas não negativas e soma ≤m. Para universo de m elementos, g_{m+1},...,g45 são necessariamente zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, testes, workflow e certificado \`artifacts/ah7105-45set-obstruction.json\` são associados a esta etapa. A homologação final será registrada após CI verde.


## 7. Homologação

A execução homologatória **49967430441** terminou com conclusão \`success\`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- auditoria e upload do certificado aprovados;
- artefato ID \`17077255416\`, nome \`ah7105-45set-obstruction\`;
- SHA-256 \`91b13de19d87a281aedcced3ced68c94735cf60cca6f3d0e5192ddf31a72279d\`.

**Conclusão:** AH.7.105 homologada. A CI valida implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
