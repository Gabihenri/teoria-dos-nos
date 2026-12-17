# Etapa 583-CZ.3-AH.7.111 — obstrução no nível dos conjuntos de cinquenta e um elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 51 elementos, uma subfamília mínima de geradores não unitários possui no máximo 50 membros: cada gerador possui um elemento privado, e esses elementos são distintos.

Se existem exatamente 50 geradores, os 50 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 50 pares.

Com q=g2 e a=g2+...+g50:
\\[
\\boxed{N_{51}\\le g_{51}+\\sum_{r=2}^{49}\\binom ar+\\binom q{50}.}
\\]

## 2. Déficit

\\[
\\boxed{D_{51}\\ge\\binom m{51}
-\\sum_{r=2}^{49}(50-r)\\binom mr.}
\\]

## 3. Comparação com AH.7.110

\\[
\\boxed{D_{51}-D_{50}
=\\binom m{51}-\\binom m{50}
-\\sum_{r=2}^{49}\\binom mr.}
\\]

Em m=149:
\\[
\\frac{\\binom{149}{50}+\\sum_{r=2}^{49}\\binom{149}{r}}
{\\binom{149}{51}}
=\\frac{29247204998286716165057842355041545499}{29137422030142289148130356387711866460}>1.
\\]
Diferença: −98.145.973.521.117.753.133.172.454.792.733.060.866.

Em m=150:
\\[
\\frac{\\binom{150}{50}+\\sum_{r=2}^{49}\\binom{150}{r}}
{\\binom{150}{51}}
=\\frac{2583221161790286861162198986213573849}{2622630245737379761307862861180186000}<1.
\\]
Diferença: +593.067.304.319.801.054.292.095.654.372.546.260.399.

Cada parcela \\(\\binom mr/\\binom m{51}\\), r<51, decresce com m. Logo, o primeiro limiar é m=150.

Para m≥150:
\\[
\\boxed{\\mu(G)\\le\\max\\{2^m-D_{51},3\\cdot2^{m-2}\\}.}
\\]

## 4. Limites universais iniciais

| m | déficit D51 | limite universal |
|---:|---:|---:|
| 150 | 4.907.298.676.055.887.656.658.622.739.636.653.058.200 | 1.427.242.785.407.283.825.170.629.310.826.755.499.729.688.424 |
| 151 | 9.221.530.047.791.974.259.025.149.824.900.759.848.801 | 2.854.486.163.881.871.970.142.312.913.749.165.372.005.644.447 |
| 152 | 16.467.566.235.582.309.848.907.667.777.098.414.787.426 | 5.708.974.303.257.603.940.132.907.971.301.203.447.116.199.070 |
| 153 | 28.394.079.172.172.889.287.033.415.743.653.689.713.711 | 11.417.953.147.568.506.875.577.000.722.180.217.437.372.259.281 |
| 154 | 47.706.051.746.362.317.525.002.991.866.221.099.712.540 | 22.835.915.377.243.611.734.614.823.008.200.055.961.024.233.444 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g51) possui 50 coordenadas não negativas e soma ≤m. Para universo de m elementos, g_{m+1},...,g51 são necessariamente zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7111-51set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49969226569** terminou com conclusão `success`:
- seis testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17077777640`, nome `ah7111-51set-obstruction`;
- SHA-256 do ZIP do artefato: `e69a499f9ca858be8480e0aa1fa3221b12890ac33714b57ea3903f9e8739bb36`.

**Conclusão:** AH.7.111 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
