# Etapa 583-CZ.3-AH.7.142 — obstrução no nível dos conjuntos de oitenta e dois elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49977383384 concluída com sucesso em 17/12/2026; artefato `ah7142-82set-obstruction` (ID 17081024105), SHA-256 `cc8555877d41770351fb00b25dff748ccd01ac08b14ae7d6b81a3092ad70046e`.

## 1. Estrutura extrema

Para um conjunto-alvo de 82 elementos, uma subfamília mínima de geradores não unitários possui no máximo 81 membros. Se houver exatamente 81 geradores, os 81 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração é uma estrela de 81 pares.

Com q=g2 e a=Σ(g2,...,g81), a contribuição excepcional da estrela é C(q,81), escolhendo 81 folhas. A estimativa:
\[
N_{82}\le g_{82}+\sum_{r=2}^{80}\binom ar+\binom q{81}.
\]

## 2. Déficit

\[
\boxed{D_{82}\ge\binom m{82}
-\sum_{r=2}^{80}(81-r)\binom mr.}
\]

## 3. Comparação com AH.7.141

\[
D_{82}-D_{81}=\binom m{82}-\binom m{81}
-\sum_{r=2}^{80}\binom mr.
\]

Em m=242:
\[
D_{82}-D_{81}=-1649092284411449773943045770520749855955990014454071421643573719<0.
\]
A razão de comparação é
\[
\frac{\binom{242}{81}+\sum_{r=2}^{80}\binom{242}{r}}{\binom{242}{82}}
=\frac{36357323769917247114845063306173189764103575956833986533589486}{36300772475914591178013574476211228588013730272033942933519407}>1.
\]

Em m=243:
\[
D_{82}-D_{81}=16426663123788505296996899365184505943772524103938723179402779541>0.
\]
A razão é
\[
\frac{\binom{243}{81}+\sum_{r=2}^{80}\binom{243}{r}}{\binom{243}{82}}
=\frac{26724906623024477127186962159899980600765135639552086813339440}{27002529417457178462294820994174423399253744946857241931381029}<1.
\]

Como C(m,r)/C(m,82) decresce com m para r<82, o primeiro limiar de melhoria é **m=243**.

Para m≥243:
\[
\boxed{\mu(G)\le\max\{2^m-D_{82},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 243 | 14134776384650599599338948316556640714439132842569760494193064457211447765 |
| 244 | 28269552785727862322466401930110180794062771628912045092324852093825694268 |
| 245 | 56539105624033898585121219299097151224720560801053642525374016569146893872 |
| 246 | 113078211367987527986193449789295887186186817363373196506474680323175399349 |
| 247 | 226156422975814517604288921960794943845865026249278215924402655016114002387 |

São limites superiores, sem afirmação de atingibilidade.

## 5. Auditoria paramétrica

A auditoria percorre as composições viáveis de (g2,...,g82) para m=6 e m=7. Esperam-se 462 e 1.716 vetores, totalizando 2.178; a execução de CI verificará os valores e as desigualdades implementadas.

## 6. Homologação computacional

A execução [49977383384](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49977383384) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria paramétrica m=6 e m=7 concluída, totalizando 2.178 vetores;
- certificado JSON gerado e enviado;
- artefato ID `17081024105`, nome `ah7142-82set-obstruction`;
- SHA-256 `cc8555877d41770351fb00b25dff748ccd01ac08b14ae7d6b81a3092ad70046e`.

A homologação certifica a implementação e a auditoria finita, não a atingibilidade nem a optimalidade do limite.

## 7. Escopo

O resultado é uma obstrução combinatória e um limite superior. Não se afirma atingibilidade, optimalidade ou originalidade na literatura.
