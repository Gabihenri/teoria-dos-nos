# Etapa 583-CZ.3-AH.7.119 — obstrução no nível dos conjuntos de cinquenta e nove elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso.

## 1. Estrutura geradora

Em um conjunto de 59 elementos, uma subfamília mínima de geradores não unitários possui no máximo 58 membros, pois cada gerador possui um elemento privado e esses elementos são distintos.

Se existem exatamente 58 geradores, os 58 elementos privados deixam um único elemento x. Cada gerador é um par {x,p_i}; a família é uma estrela de 58 pares.

Com q=g2 e a=g2+...+g58:
\[
\boxed{N_{59}\le g_{59}+\sum_{r=2}^{57}\binom ar+\binom q{58}.}
\]

## 2. Déficit

\[
\boxed{D_{59}\ge\binom m{59}
-\sum_{r=2}^{57}(58-r)\binom mr.}
\]

## 3. Comparação com AH.7.118

\[
\boxed{D_{59}-D_{58}
=\binom m{59}-\binom m{58}
-\sum_{r=2}^{57}\binom mr.}
\]

Em m=173, a razão
\[
\frac{\binom{173}{58}+\sum_{r=2}^{57}\binom{173}{r}}{\binom{173}{59}}
=\frac{303431104301253757724994855107197954690734557}{302559655015955980382133037147849102617030600}>1,
\]
portanto
\[
D_{59}-D_{58}=-301.521.452.713.030.960.630.189.013.934.702.817.501.569.122<0.
\]

Em m=174, a razão
\[
\frac{\binom{174}{58}+\sum_{r=2}^{57}\binom{174}{r}}{\binom{174}{59}}
=\frac{23160817990344241442230977695845008929526931}{23476200656756450651724034989398325019114080}<1,
\]
portanto
\[
D_{59}-D_{58}=2.127.886.850.283.175.536.449.657.559.604.223.656.444.494.303>0.
\]

Cada parcela \(\binom mr/\binom m{59}\), r<59, decresce com m. Logo, o primeiro limiar é m=174.

Para m≥174:
\[
\boxed{\mu(G)\le\max\{2^m-D_{59},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais iniciais

| m | limite universal |
|---:|---:|
| 174 | 23.945.225.337.785.256.056.053.455.748.260.772.781.279.383.693.089.640 |
| 175 | 47.890.452.803.457.362.395.282.447.946.179.105.166.782.423.830.683.327 |
| 176 | 95.780.912.593.618.181.066.153.426.501.708.917.015.641.451.997.997.606 |
| 177 | 191.561.841.203.005.271.474.580.303.535.180.049.993.235.796.444.186.197 |
| 178 | 383.123.714.437.548.361.633.707.508.133.884.531.910.377.377.784.744.388 |

São limites superiores, não valores máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g59) possui 58 coordenadas não negativas e soma ≤m. Para universo de m elementos, coordenadas g_{m+1},...,g59 são zero. A enumeração reduz-se exatamente às coordenadas g2,...,gm:
- m=6: 462 vetores;
- m=7: 1.716 vetores;
- total: 2.178 vetores.

A enumeração é exaustiva nesses dois universos, não amostragem, e não substitui a demonstração estrutural geral.

## 6. Arquivos

Script, seis testes, workflow e certificado `artifacts/ah7119-59set-obstruction.json` associados à etapa. A homologação final foi registrada após CI verde.

## 7. Escopo e ressalvas

A estimativa combinatória é um limite superior. A CI verifica a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra que o limite seja atingível.


## 8. Homologação

A execução homologatória **49971468121** terminou com conclusão `success`:
- seis testes concluídos com sucesso;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17077229523`, nome `ah7119-59set-obstruction`;
- SHA-256 do ZIP do artefato: `cb6b9de3b7d8c491f918a9099a0f483de5fb4d9e94410984f1c74cb418f6bc88`.

**Conclusão:** AH.7.119 homologada. A CI confirma a implementação, os testes e a enumeração finita; não substitui a prova estrutural geral nem demonstra sharpness do limite.
