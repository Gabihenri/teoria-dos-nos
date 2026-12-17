# Etapa 583-CZ.3-AH.7.138 — obstrução no nível dos conjuntos de setenta e oito elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49976577430 concluída com sucesso em 17/12/2026; artefato `ah7138-78set-obstruction` (ID 17081057358), SHA-256 `91e0bb094da6d5af4e3d73020a7c743e7ff1ca5b99ac22a242ac5bb36d101b7f`.

## 1. Estrutura extrema

Para um conjunto-alvo de 78 elementos, uma subfamília mínima de geradores não unitários possui no máximo 77 membros. Se houver exatamente 77 geradores, os 77 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 77 pares.

Com q=g2 e a=Σ(g2,...,g77), a contribuição excepcional da estrela é C(q,77), escolhendo 77 folhas. A estimativa:
\[
N_{78}\le g_{78}+\sum_{r=2}^{76}\binom ar+\binom q{77}.
\]

## 2. Déficit

\[
\boxed{D_{78}\ge\binom m{78}
-\sum_{r=2}^{76}(77-r)\binom mr.}
\]

## 3. Comparação com AH.7.137

\[
D_{78}-D_{77}=\binom m{78}-\binom m{77}
-\sum_{r=2}^{76}\binom mr.
\]

Em m=230:
\[
\frac{\binom{230}{77}+\sum_{r=2}^{76}\binom{230}{r}}{\binom{230}{78}}
=\frac{26887243658419715703344618797145163211912146422812672432861}{26841306607489160112738956631396314427873685009044677957796}>1,
\]
e
\[
D_{78}-D_{77}=-894164696363264571139214056301341581308651418994012457140225<0.
\]

Em m=231:
\[
\frac{\binom{231}{77}+\sum_{r=2}^{76}\binom{231}{r}}{\binom{231}{78}}
=\frac{39018258152698105007289654840031922183356999633350532510504166}{39441063284154696688993835190117601025558057313707067202484739}<1,
\]
e
\[
D_{78}-D_{77}=8456102629131833634083607001713576844021153607130693839611460>0.
\]

Como C(m,r)/C(m,78) decresce com m para r<78, o primeiro limiar de melhoria é **m=231**.

Para m≥231:
\[
\boxed{\mu(G)\le\max\{2^m-D_{78},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 231 | 3450873104544600273746005953419030391022252725319034015042302912066903 |
| 232 | 6901746217545303176623845540921667783758082294659221637215299663762591 |
| 233 | 13803492462247243633369721126372584685259578283999206933810705760657411 |
| 234 | 27606984986474562565922664161532674530268475317166786009825310680797131 |
| 235 | 55213970096909275730211772140640359380035588132670316304058419680541247 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g78) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49976577430](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49976577430) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17081057358`, nome `ah7138-78set-obstruction`;
- SHA-256 `91e0bb094da6d5af4e3d73020a7c743e7ff1ca5b99ac22a242ac5bb36d101b7f`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
