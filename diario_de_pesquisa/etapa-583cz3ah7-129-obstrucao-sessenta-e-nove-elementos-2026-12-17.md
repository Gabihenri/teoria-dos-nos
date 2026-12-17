# Etapa 583-CZ.3-AH.7.129 — obstrução no nível dos conjuntos de sessenta e nove elementos

**Data:** 17/12/2026  
**Estado:** HOMOLOGADA — CI 49974622612 aprovada em 17/12/2026; artefato `ah7129-69set-obstruction` (ID 17080247022), SHA-256 `8e14b661ae7f71dd954f093e0987421f7f0c75a84e0b60d111440f45ee42bd07`.

## 1. Estrutura extrema

Considere um conjunto-alvo de 69 elementos e uma subfamília mínima de geradores não unitários. Cada gerador contém ao menos um elemento privado, e os elementos privados de geradores distintos são distintos. Assim, a subfamília tem no máximo 69 membros. No caso de 68 geradores, os 68 elementos privados deixam um único elemento comum; cada gerador é um par formado por esse elemento comum e um privado. A configuração extrema é uma estrela de 68 pares.

Escrevendo q=g2 e a=Σ(g2,...,g68), a contagem excepcional de conjuntos de 69 elementos formados por 68 pares da estrela é exatamente C(q,68). A estimativa de nível é
\[
N_{69}\le g_{69}+\sum_{r=2}^{67}\binom ar+\binom q{68}.
\]
O termo excepcional da estrela é a escolha de 68 folhas, não uma soma irrestrita de binomiais.

## 2. Déficit

A recorrência de obstrução conduz a
\[
\boxed{D_{69}\ge\binom m{69}
-\sum_{r=2}^{67}(68-r)\binom mr.}
\]
Este é um limite inferior para o déficit e, portanto, produz um limite superior para a quantidade objeto. Não é uma afirmação de atingibilidade.

## 3. Comparação com AH.7.128

A diferença entre os dois déficits é
\[
\boxed{D_{69}-D_{68}
=\binom m{69}-\binom m{68}
-\sum_{r=2}^{67}\binom mr.}
\]

Em m=203:
\[
\frac{\binom{203}{68}+\sum_{r=2}^{67}\binom{203}{r}}{\binom{203}{69}}
=\frac{94561193480789563256243938657269472574541469998688901}{94358041347146004049232386840928773163764096136911725}>1,
\]
e a diferença é
\[
-41036730995998959816333466900821280977029520078989552<0.
\]

Em m=204:
\[
\frac{\binom{204}{68}+\sum_{r=2}^{67}\binom{204}{r}}{\binom{204}{69}}
=\frac{9486926202828992038413193596490399491009747658696832259}{9600755969958500086075970856644426875388619441011995960}<1,
\]
e
\[
341489301388524142988331780462082153136615346945491103>0.
\]

Para cada r<69, a razão C(m,r)/C(m,69) decresce com m. Logo, a desigualdade que torna a diferença positiva persiste para m≥204; como em m=203 ela ainda é negativa, o primeiro limiar é **m=204**.

Para m≥204, a combinação com o caso de geradores unitários fornece
\[
\boxed{\mu(G)\le\max\{2^m-D_{69},3\cdot2^{m-2}\}.}
\]

## 4. Limites universais de controle

| m | limite universal |
|---:|---:|
| 204 | 25.711.005.917.646.136.680.742.125.966.782.852.384.508.141.625.173.199.935.048.872 |
| 205 | 51.422.012.176.781.574.750.008.394.921.897.485.231.098.436.061.649.986.932.514.311 |
| 206 | 102.844.025.460.104.515.657.587.138.441.457.245.650.085.893.487.205.054.859.494.564 |
| 207 | 205.688.053.450.190.911.415.012.137.718.037.349.792.970.145.737.213.882.497.000.168 |
| 208 | 411.376.111.960.345.583.029.699.997.106.320.416.571.537.009.000.035.310.550.008.680 |

Os valores são limites superiores calculados pela expressão; não são máximos atingidos.

## 5. Auditoria paramétrica

O vetor (g2,...,g69) tem 68 coordenadas inteiras não negativas, com soma ≤m. Para m=6 e m=7, a enumeração das composições viáveis deve conter 462 e 1.716 vetores, respectivamente, totalizando 2.178. A auditoria verifica a implementação nesses parâmetros pequenos, mas não substitui a demonstração estrutural para m geral.

## 6. Arquivos e CI

A etapa inclui analisador, sete testes, workflow dedicado e certificado JSON. A execução CI homologatória terminou com sucesso.

## 7. Escopo e ressalvas

O resultado pretendido é uma obstrução combinatória e um limite superior. A aprovação da CI confirma os testes, a enumeração paramétrica finita e a geração do certificado; não demonstra atingibilidade, optimalidade ou novidade na literatura.


## 8. Homologação

A execução [49974622612](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49974622612) terminou com conclusão `success`:
- sete testes aprovados;
- auditoria exaustiva de 2.178 vetores viáveis (m=6: 462; m=7: 1.716);
- geração e upload do certificado aprovados;
- artefato ID `17080247022`, nome `ah7129-69set-obstruction`;
- SHA-256 `8e14b661ae7f71dd954f093e0987421f7f0c75a84e0b60d111440f45ee42bd07`.

A auditoria local independente também reproduziu os totais e verificou que os mínimos encontrados superam os respectivos valores-alvo D69 nos dois parâmetros. A homologação não demonstra atingibilidade nem optimalidade.
