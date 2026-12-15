# Etapa 451 — síntese e auditoria cruzada dos três pares periféricos — 15/12/2026

## Objetivo
Consolidar os certificados das Etapas 422–450 em uma verificação cruzada: topologia dos três toros de fronteira, homologia integral do núcleo e das fronteiras, correspondência com meridianos de Wirtinger, bases periféricas, orientação ambiente e normalizações não abelianas baseadas.

Esta etapa não substitui os verificadores especializados anteriores. Seu script verifica a coerência dos resultados e das convenções entre certificados já aprovados.

## Síntese dos resultados anteriores

1. **Topologia:** os três links de cúspide são superfícies fechadas, conexas e orientáveis de gênero um; portanto são toros (Etapa 422).
2. **Homologia do núcleo:** (H_1(M;\mathbb Z)\cong\mathbb Z^3), sem torsão (Etapa 430).
3. **Homologia das fronteiras:** cada (H_1(T_i;\mathbb Z)\cong\mathbb Z^2), sem torsão; as inclusões têm imagem de posto um (Etapa 431).
4. **Correspondência:** (T_1\leftrightarrow m_2), (T_2\leftrightarrow m_1), (T_3\leftrightarrow m_3) (Etapa 433).
5. **Bases e orientação:** os pares meridiano/longitude formam bases integrais; a orientação ambiente outward-normal-first fornece (langle\mu,\lambda\rangle=+1) e matriz (egin{pmatrix}0&1\\-1&0\end{pmatrix}) nos três toros (Etapas 434–437).
6. **Palavras baseadas:** os seis elementos periféricos foram transportados ao mesmo ponto-base global e reduzidos à apresentação de Wirtinger (Etapas 438–445).
7. **Normalização não abeliana:** todos os três pares foram identificados sob a marcação global comum. As longitudes baseadas correspondem às inversas das longitudes preferenciais na convenção de orientação adotada (Etapas 448–450).

## Tabela consolidada

| Toro | Meridiano Wirtinger | Longitude baseada | Evidência |
|---|---|---|---|
| (T_1) | (m_2) | (lambda_2^{-1}) | conjugação simultânea, 1 célula |
| (T_2) | (m_1) | (lambda_1^{-1}) | igualdade no grupo apresentado, testemunha de 3 células |
| (T_3) | (m_3) | (lambda_3^{-1}) | conjugação simultânea, 1 célula |

Os certificados individuais preservam os conjugadores, as palavras e as identidades exatas de relator.

## Resultado da Etapa 451
- Auditoria cruzada aprovada: [GitHub Actions run 49537146412](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49537146412), job `verify-stage451` (ID `152516330509`).
- Os três links de cúspide, os grupos de homologia, as correspondências de meridianos, as bases integrais e os sinais de interseção são consistentes entre os certificados-fonte.
- Os três pares periféricos foram verificados sob a mesma marcação global; a convenção de longitude inversa é coerente nos três componentes.
- Todas as dez verificações do certificado agregado passaram.
- O script é deliberadamente uma auditoria cruzada: não substitui os verificadores especializados das etapas anteriores.

## Limites matemáticos
- A etapa é uma auditoria cruzada de certificados, não uma nova recomputação independente de todos os complexos de cadeias, formas de Smith ou transformações Tietze/Nielsen.
- A identificação periférica é algébrica na apresentação de Wirtinger. Ainda não foi construída uma isotopia ambiente ou homeomorfismo explícito entre o núcleo compacto semissimplicial e o exterior do diagrama.
- O sinal inverso das longitudes é coerente com a convenção de orientação de fronteira atual. Reverter a orientação ambiente global reverte os sinais de interseção simultaneamente.
- Não foram calculados nesta etapa os polinômios de Alexander ou Jones.

**Status:** verificado.
