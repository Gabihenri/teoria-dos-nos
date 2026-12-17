# Etapa 583-CZ.3-AH.7.135 — obstrução no nível dos conjuntos de setenta e cinco elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49975764645 aprovada em 17/12/2026; artefato `ah7135-75set-obstruction` (ID 17080368699), SHA-256 `ea7439a260d72050809c0992dcf6ff8b39a5789a2606082b646d9ff6d467b557`.

## 1. Estrutura extrema

Para um conjunto-alvo de 75 elementos, uma subfamília mínima de geradores não unitários possui no máximo 75 membros, pois cada gerador contém ao menos um elemento privado e os elementos privados são distintos. Se houver exatamente 74 geradores, os 74 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 74 pares.

Com q=g2 e a=Σ(g2,...,g74), a contribuição excepcional da estrela é exatamente C(q,74), escolhendo 74 folhas. A estimativa:
\[
N_{75}\le g_{75}+\sum_{r=2}^{73}\binom ar+\binom q{74}.
\]

## 2. Déficit

\[
\boxed{D_{75}\ge\binom m{75}
-\sum_{r=2}^{73}(74-r)\binom mr.}
\]

## 3. Comparação com AH.7.134

\[
D_{75}-D_{74}=\binom m{75}-\binom m{74}
-\sum_{r=2}^{73}\binom mr.
\]

Em m=221:
\[
\frac{\binom{221}{74}+\sum_{r=2}^{73}\binom{221}{r}}{\binom{221}{75}}
=\frac{1734652705922324369129412288529823113665104547844870382026382}{1731463171335886724244308499920300099877322425310959353751006}>1,
\]
e
\[
D_{75}-D_{74}=-3189534586437644885103788609523013787782122533911028275376<0.
\]

Em m=222:
\[
\frac{\binom{222}{74}+\sum_{r=2}^{73}\binom{222}{r}}{\binom{222}{75}}
=\frac{2585905834632461634052544730161533931474432348082108440710635}{2614862748548073828450588346818412395733099172918591677093356}<1,
\]
e
\[
D_{75}-D_{74}=28956913915612194398043616656878464258666824836483236382721>0.
\]

Como C(m,r)/C(m,75) decresce com m para r<75, o primeiro limiar de melhoria é **m=222**.

Para m≥222:
\[
\boxed{\mu(G)\le\max\{2^m-D_{75},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 222 | 6739986430762100552281032274074550563706265809758075610859810151772 |
| 223 | 13479972890481115020174258946192717784290995878182976058202856702249 |
| 224 | 26959945874212040960060390856723862758263412107930671693677479119468 |
| 225 | 53919891961366402513681134922393090749349939009707321430019564566138 |
| 226 | 107839784348617446214482976262676911964346107607106598945368341770400 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g75) para m=6 e m=7: 462 e 1.716 vetores, totalizando 2.178. Ela verifica a implementação em parâmetros pequenos, sem substituir a prova estrutural geral.

## 6. Arquivos e CI

Inclui analisador Python, sete testes, workflow dedicado e certificado JSON. A homologação será registrada após a conclusão da CI.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.


## 8. Homologação

A execução [49975764645](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49975764645) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17080368699`, nome `ah7135-75set-obstruction`;
- SHA-256 `ea7439a260d72050809c0992dcf6ff8b39a5789a2606082b646d9ff6d467b557`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.
