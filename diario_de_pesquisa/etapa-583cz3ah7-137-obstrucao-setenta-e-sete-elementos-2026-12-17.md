# Etapa 583-CZ.3-AH.7.137 — obstrução no nível dos conjuntos de setenta e sete elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49976279997 aprovada em 17/12/2026; artefato `ah7137-77set-obstruction` (ID 17079923283), SHA-256 `52e785374da8ba0b17d1e72354d0fc6ade59fecd94e608d9fddc5a3a304ade60`.

## 1. Estrutura extrema

Para um conjunto-alvo de 77 elementos, uma subfamília mínima de geradores não unitários possui no máximo 76 membros. Se houver exatamente 76 geradores, os 76 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 76 pares.

Com q=g2 e a=Σ(g2,...,g76), a contribuição excepcional da estrela é C(q,76), escolhendo 76 folhas. A estimativa:
\[
N_{77}\le g_{77}+\sum_{r=2}^{75}\binom ar+\binom q{76}.
\]

## 2. Déficit

\[
\boxed{D_{77}\ge\binom m{77}
-\sum_{r=2}^{75}(76-r)\binom mr.}
\]

## 3. Comparação com AH.7.136

\[
D_{77}-D_{76}=\binom m{77}-\binom m{76}
-\sum_{r=2}^{75}\binom mr.
\]

Em m=227:
\[
\frac{\binom{227}{76}+\sum_{r=2}^{75}\binom{227}{r}}{\binom{227}{77}}
=\frac{760451574421412104680571986655718289766226663554819407617}{759120538396266237711057727850534184422484369993906456846}>1,
\]
e
\[
D_{77}-D_{76}=-136569620324066534540041010447109944689334288523912400907684<0.
\]

Em m=228:
\[
\frac{\binom{228}{76}+\sum_{r=2}^{75}\binom{228}{r}}{\binom{228}{77}}
=\frac{170826160036372600000046678380446308325847369687900989168395}{172697408840983694025498377927957286776696576675699831824992}<1,
\]
e
\[
D_{77}-D_{76}=1274320435940155031332607391854976325028309958691011849142557>0.
\]

Como C(m,r)/C(m,77) decresce com m para r<77, o primeiro limiar de melhoria é **m=228**.

Para m≥228:
\[
\boxed{\mu(G)\le\max\{2^m-D_{77},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 228 | 431359136295119092085615616349197296797838514371243231880315294968968 |
| 229 | 862718273864558620111386264031001985450653353770796422451642439097365 |
| 230 | 1725436551825217788691370691139908167360455572005191298024145227454714 |
| 231 | 3450873113000702902877839587502637392735829569340187622172996751678363 |
| 232 | 6901746244701940456745875585450916901501495989339985296595406096877420 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g77) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49976182123](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49976182123) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica de m=6 e m=7 concluída sem falhas;
- certificado JSON gerado e enviado;
- artefato ID `17080309520`, nome `ah7137-77set-obstruction`;
- SHA-256 `20727354df8a7f3da92be3e2cd6bcbfd3f92bdfc6bba51cd14774ba85389e79d`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
