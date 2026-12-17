# Etapa 583-CZ.3-AH.7.144 — obstrução no nível dos conjuntos de oitenta e quatro elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49977811148 concluída com sucesso em 17/12/2026; artefato `ah7144-84set-obstruction` (ID 17080934917), SHA-256 `79f978433688d858820548cf570b167fe8f99ec2b3071ad7b52691e759db9371`.

## 1. Estrutura extrema

Para um conjunto-alvo de 84 elementos, uma subfamília mínima de geradores não unitários possui no máximo 83 membros. Se houver exatamente 83 geradores, os 83 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 83 pares.

Com q=g2 e a=Σ(g2,...,g83), a contribuição excepcional da estrela é C(q,83), escolhendo 83 folhas. A estimativa:
\[
N_{84}\le g_{84}+\sum_{r=2}^{82}\binom ar+\binom q{83}.
\]

## 2. Déficit

\[
\boxed{D_{84}\ge\binom m{84}
-\sum_{r=2}^{82}(83-r)\binom mr.}
\]

## 3. Comparação com AH.7.143

\[
D_{84}-D_{83}=\binom m{84}-\binom m{83}
-\sum_{r=2}^{82}\binom mr.
\]

Em m=248:
\[
D_{84}-D_{83}=-70966197500264675110564691354783403293227265462686158410120980784<0.
\]
A razão de comparação é
\[
\frac{\binom{248}{83}+\sum_{r=2}^{82}\binom{248}{r}}{\binom{248}{84}}
=\frac{23869897615733279645240214419205098223001132798229166084955523183947}{23834414516983147307684932073527706521354519165497823005750462693555}>1.
\]

Em m=249:
\[
D_{84}-D_{83}=724773587435221460967413601782349794190073438729093974297956681586>0.
\]
A razão é
\[
\frac{\binom{249}{83}+\sum_{r=2}^{82}\binom{249}{r}}{\binom{249}{84}}
=\frac{28737620240004881302534969374917969358459139645920745838786332010}{29030103527912557436904385679107779606316312139354601357066379097}<1.
\]

Como C(m,r)/C(m,84) decresce com m para r<84, o primeiro limiar de melhoria é **m=249**.

Para m≥249:
\[
\boxed{\mu(G)\le\max\{2^m-D_{84},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 249 | 904625691276338384224680286203504897656649281862453873155311227021779879072 |
| 250 | 1809251383277450355884582033374423397095648357914981185039716428341516459899 |
| 251 | 3618502768871153869075357799872216982247912904986637217192087096397144946373 |
| 252 | 7237005543023546075544353673168227472713786182879833686734083189526554826227 |
| 253 | 14474011096609568825875983493184041961863493111572785878167984372517639498915 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g84) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49977811148](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49977811148) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17080934917`, nome `ah7144-84set-obstruction`;
- SHA-256 `79f978433688d858820548cf570b167fe8f99ec2b3071ad7b52691e759db9371`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
