# Etapa 583-CZ.3-AH.7.121 — obstrução no nível dos conjuntos de sessenta e um elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 61 elementos, uma subfamília mínima de geradores não unitários possui no máximo 60 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 60 geradores, os 60 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 60 pares.

Com q=g2 e a=g2+...+g60:
\[
\boxed{N_{61}\le g_{61}+\sum_{r=2}^{59}\binom ar+\binom q{60}.}
\]

## 2. Déficit

\[
\boxed{D_{61}\ge\binom m{61}
-\sum_{r=2}^{59}(60-r)\binom mr.}
\]

## 3. Comparação com AH.7.120

\[
\boxed{D_{61}-D_{60}
=\binom m{61}-\binom m{60}
-\sum_{r=2}^{59}\binom mr.}
\]

Em m=179, a razão
\[
\frac{\binom{179}{60}+\sum_{r=2}^{59}\binom{179}{r}}{\binom{179}{61}}
=\frac{73858407625527982944850031921753433373492721}{73658957261318230434241537142871464004997800}>1,
\]
e a diferença é
\[
-12.709.775.008.902.268.986.015.721.289.474.616.037.970.345.804<0.
\]

Em m=180, a razão
\[
\frac{\binom{180}{60}+\sum_{r=2}^{59}\binom{180}{r}}{\binom{180}{61}}
=\frac{13048451667812179963140796313926409497301846051}{13221473336989558000633607003123819085266832000}<1,
\]
e a diferença é
\[
92.912.636.348.252.006.133.639.340.099.008.948.737.197.454.613>0.
\]

Cada parcela \(\binom mr/\binom m{61}\), r<61, decresce com m. Logo, o primeiro limiar é m=180.

Para m≥180:
\[
\boxed{\mu(G)\le\max\{2^m-D_{61},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 180 | 1.532.494.778.279.388.324.222.207.866.207.031.815.141.776.843.962.832.456 |
| 181 | 3.064.989.649.471.412.996.696.421.866.053.403.729.292.502.425.123.129.965 |
| 182 | 6.129.979.603.100.285.055.953.400.105.056.270.334.561.087.337.779.325.874 |
| 183 | 12.259.959.903.020.140.023.210.700.076.368.539.415.745.524.202.599.998.215 |
| 184 | 24.519.921.199.679.419.869.029.199.885.249.076.324.737.764.259.282.678.684 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g61) possui 60 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g61 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7121-61set-obstruction.json` associados à etapa. A homologação foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49972037749** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17079565013`, nome `ah7121-61set-obstruction`;
- SHA-256 do ZIP do artefato: `6d0aea2878393e16b7f076679c81c1aa371bf6928cdcb1705a3d826e46a78b9f`.

**Conclusão:** AH.7.121 homologada. A CI confirma implementação, testes e enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
