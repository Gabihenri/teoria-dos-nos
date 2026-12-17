# Etapa 583-CZ.3-AH.7.81 — obstrução no nível dos conjuntos de vinte e um elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI concluída com sucesso após correção da tabela de limites.

## 1. Lema estrutural

Considere um conjunto A de 21 elementos gerado por uma subfamília mínima de geradores não unitários. Cada gerador selecionado possui um elemento privado, não contido nos demais; os privados são distintos. Portanto, a subfamília tem no máximo vinte membros.

Se há exatamente vinte geradores, há vinte privados e um único elemento restante. Cada gerador contém esse elemento restante e seu privado. Logo, os vinte geradores são pares formando uma estrela.

Com g_r denotando o número de geradores distintos de tamanho r, q=g2 e a=g2+...+g20:
\[
\boxed{N_{21}\le g_{21}+\sum_{r=2}^{19}\binom ar+\binom q{20}.}
\]

## 2. Déficit

Para cada k=3,...,21:
\[
N_k\le g_k+\sum_{r=2}^{k-2}\binom{a_{k-1}}r+\binom q{k-1},
\qquad a_{k-1}=g_2+\cdots+g_{k-1}.
\]
Somando os níveis 1 a 21 e usando \(g_2+\cdots+g_{21}\le m\), obtemos:
\[
\boxed{
D_{21}\ge\binom m{21}
-\binom m{19}-2\binom m{18}-3\binom m{17}
-4\binom m{16}-5\binom m{15}-6\binom m{14}
-7\binom m{13}-8\binom m{12}-9\binom m{11}
-10\binom m{10}-11\binom m9-12\binom m8
-13\binom m7-14\binom m6-15\binom m5
-16\binom m4-17\binom m3-18\binom m2.
\end{aligned}
}
\]
Este é um limite inferior para o déficit, não uma contagem exata.

## 3. Primeiro limiar de melhora sobre AH.7.80

\[
D_{21}-D_{20}=\binom m{21}-\sum_{r=2}^{20}\binom mr.
\]
Em m=59:
\[
\frac{\sum_{r=2}^{20}\binom{59}{r}}{\binom{59}{21}}
=\frac{1544507804821}{1516628498385}>1.
\]
Em m=60:
\[
\frac{\sum_{r=2}^{20}\binom{60}{r}}{\binom{60}{21}}
=\frac{934733551187}{959786720200}<1.
\]
Como cada razão \(\binom mr/\binom m{21}\), r<21, decresce com m, o primeiro limiar é m=60. A diferença D21−D20 é −95.402.986.623.992 em m=59 e +208.417.313.019.147 em m=60.

Para m≥60:
\[
\boxed{\mu(G)\le\max\{2^m-D_{21},3\cdot2^{m-2}\}.}
\]

## 4. Valores do limite universal

| m | déficit D21 | limite sem unitários | limite com unitários | universal |
|---:|---:|---:|---:|---:|
| 60 | 1.908.059.732.482.200 | 1.151.013.444.874.364.776 | 864.691.128.455.135.232 | 1.151.013.444.874.364.776 |
| 61 | 3.607.702.151.944.173 | 2.302.235.307.061.749.779 | 1.729.382.256.910.270.464 | 2.302.235.307.061.749.779 |
| 62 | 6.399.346.391.581.824 | 4.605.286.672.035.806.080 | 3.458.764.513.820.540.928 | 4.605.286.672.035.806.080 |
| 63 | 10.869.593.782.182.250 | 9.212.502.443.072.593.558 | 6.917.529.027.641.081.856 | 9.212.502.443.072.593.558 |
| 64 | 17.880.989.562.402.864 | 18.428.863.084.147.148.752 | 13.835.058.055.282.163.712 | 18.428.863.084.147.148.752 |

São limites superiores, não máximos atingidos.

## 5. Auditoria paramétrica

O script enumera vetores inteiros não negativos (g2,...,g21) com soma ≤m. Para m=6 e m=7, os totais esperados são:
\[
\binom{26}{20}=230.230,\qquad
\binom{27}{20}=888.030,
\]
totalizando 1.118.260 vetores.

A auditoria finita verifica a desigualdade agregada nos parâmetros examinados; não substitui a prova estrutural geral e não implica sharpness.\n\n**Homologação CI:** workflow run `49946908995`, conclusão `success`; seis testes, auditoria e upload aprovados. Foram auditados 1.118.260 vetores (m=6: 230.230; m=7: 888.030). O primeiro ensaio detectou valores incorretos na tabela de limites universais; os testes foram corrigidos e a execução subsequente aprovou os valores recalculados. Artefato `17065634807`, SHA-256 `01e39189d50e11dcff10207a7cc7471aaf1e51ce7b8d1a349504fefa54f11299`.

## 6. Arquivos

- `scripts/analyze_stage583cz3ah7_81_21set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_81_21set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-81.yml`
- Certificado: `artifacts/ah781-21set-obstruction.json`

**Conclusão:** o caso excepcional de vinte geradores é uma estrela de vinte pares; o novo déficit melhora AH.7.80 a partir de m=60. Etapa homologada.
