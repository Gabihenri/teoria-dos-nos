# Etapa 583-CZ.3-AH.7.147 — obstrução no nível dos conjuntos de oitenta e sete elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49978548190 concluída com sucesso em 17/12/2026; artefato `ah7147-87set-obstruction` (ID 17081841481), SHA-256 `5f877acbaecd923b8399acf059584ffba7469900f16172fda7c02e86d82cc598`.

## 1. Estrutura extrema

Para um conjunto-alvo de 87 elementos, uma subfamília mínima de geradores não unitários possui no máximo 86 membros. Se houver exatamente 86 geradores, os 86 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 86 pares.

Com q=g2 e a=Σ(g2,...,g86), a contribuição excepcional da estrela é C(q,86), escolhendo 86 folhas. A estimativa:
\[
N_{87}\le g_{87}+\sum_{r=2}^{85}\binom ar+\binom q{86}.
\]

## 2. Déficit

\[
\boxed{D_{87}\ge\binom m{87}
-\sum_{r=2}^{85}(86-r)\binom mr.}
\]

## 3. Comparação com AH.7.146

\[
D_{87}-D_{86}=\binom m{87}-\binom m{86}
-\sum_{r=2}^{85}\binom mr.
\]

Em m=257:
\[
D_{87}-D_{86}=-20081765027669431003903786972995145145505901269429977679507858302920<0.
\]
A razão de comparação é
\[
\frac{\binom{257}{86}+\sum_{r=2}^{85}\binom{257}{r}}{\binom{257}{87}}
=\frac{200557606836781144147670527209829704858294595160957083330055945987}{200278538395596188185970919275241111957439871685839935224448554960}>1.
\]

Em m=258:
\[
D_{87}-D_{86}=212679340522680466095042730458331646839819305645579373391007406462703>0.
\]
A razão é
\[
\frac{\binom{258}{86}+\sum_{r=2}^{85}\binom{258}{r}}{\binom{258}{87}}
=\frac{2295190867973751291349549911553920033480714500009242127118061207}{2317861499759431554300598093666805552600652438658022166985900800}<1.
\]

Como C(m,r)/C(m,87) decresce com m para r<87, o primeiro limiar de melhoria é **m=258**.

Para m≥258:
\[
\boxed{\mu(G)\le\max\{2^m-D_{87},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 258 | 463168355222232989314712873699025951735497456149054746986852255593976704464420 |
| 259 | 926336710657145319152106213493094633929326559137928799619283884578960815413215 |
| 260 | 1852673421992492189927592687279125033179638349086327318714165844689959566842134 |
| 261 | 3705346845530654256164682906643076015616043060709447420367301788843578788568945 |
| 262 | 7410693694152648264948360877455803929745618846492480406612543776614476886885228 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g87) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49978548190](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49978548190) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17081841481`, nome `ah7147-87set-obstruction`;
- SHA-256 `5f877acbaecd923b8399acf059584ffba7469900f16172fda7c02e86d82cc598`.

A homologação confirma a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
