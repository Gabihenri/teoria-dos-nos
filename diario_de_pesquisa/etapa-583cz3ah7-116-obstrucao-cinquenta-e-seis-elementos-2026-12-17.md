# Etapa 583-CZ.3-AH.7.116 — obstrução no nível dos conjuntos de cinquenta e seis elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 56 elementos, uma subfamília mínima de geradores não unitários possui no máximo 55 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 55 geradores, os 55 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 55 pares.

Com q=g2 e a=g2+...+g55:
\[
\boxed{N_{56}\le g_{56}+\sum_{r=2}^{54}\binom ar+\binom q{55}.}
\]

## 2. Déficit

\[
\boxed{D_{56}\ge\binom m{56}
-\sum_{r=2}^{54}(55-r)\binom mr.}
\]

## 3. Comparação com AH.7.115

\[
\boxed{D_{56}-D_{55}
=\binom m{56}-\binom m{55}
-\sum_{r=2}^{54}\binom mr.}
\]

Em m=164, a razão
\[
\frac{\binom{164}{55}+\sum_{r=2}^{54}\binom{164}{r}}{\binom{164}{56}}
=\frac{2148073509098071595727044079955132367675401}{2141281571776580408677159351211369684899440}>1,
\]
portanto
\[
D_{56}-D_{55}=-1.107.085.783.403.063.489.131.210.785.233.317.292.481.643<0.
\]

Em m=165, a razão
\[
\frac{\binom{165}{55}+\sum_{r=2}^{54}\binom{165}{r}}{\binom{165}{56}}
=\frac{52095436591847935882715297045200267035977641}{52834649424707458799424037386082374014101320}<1,
\]
portanto
\[
D_{56}-D_{55}=7.392.128.328.595.229.167.087.403.408.821.069.781.236.790>0.
\]

Cada parcela \(\binom mr/\binom m{56}\), r<56, decresce com m. Logo, o primeiro limiar é m=165.

Para m≥165:
\[
\boxed{\mu(G)\le\max\{2^m-D_{56},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 165 | 46.767.991.504.870.806.214.026.012.430.327.868.796.538.754.866.827 |
| 166 | 93.535.990.401.869.941.023.281.191.948.059.146.414.147.290.979.189 |
| 167 | 187.072.005.194.296.434.638.376.863.420.750.089.758.138.510.640.831 |
| 168 | 374.144.066.352.795.085.436.171.515.296.488.757.888.392.467.778.377 |
| 169 | 748.288.244.633.994.603.191.178.607.502.954.672.521.015.828.541.219 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g56) possui 55 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g56 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7116-56set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49970607153** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17078831214`, nome `ah7116-56set-obstruction`;
- SHA-256 do ZIP do artefato: `48dcbd7f2bb5e02f5060c16e546f5d9a64c4f0beecf88eefd996a04cbf59bb03`.

**Conclusão:** AH.7.116 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
