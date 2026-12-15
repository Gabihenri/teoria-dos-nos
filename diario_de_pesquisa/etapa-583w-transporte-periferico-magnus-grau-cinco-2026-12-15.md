# Etapa 583-W — transporte periférico no módulo de Magnus de grau cinco

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** [execução 49657456189](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49657456189), concluída com sucesso.  
**Artefato:** `borromean-stage583w-peripheral-magnus-degree5` (ID 16934148367).

## Objetivo

Retomar a estrutura periférica dos três toros de bordo e testar os 612 candidatos sobreviventes da Etapa 583-F. A pergunta é se cada mapa candidato transporta, simultaneamente, o meridiano e a longitude preferencial de cada toro para o par correspondente do toro seguinte, ao menos no quociente nilpotente detectado pelo módulo de Magnus até grau cinco.

## Marcação periférica usada

A síntese da Etapa 451 confirma a bijeção entre os toros geométricos e os geradores de Wirtinger:

| Toro de bordo | Componente de Wirtinger |
|---|---|
| 1 | (m_2) |
| 2 | (m_1) |
| 3 | (m_3) |

As Etapas 448–450 fornecem pares baseados sob uma marcação global comum. Para os componentes 2 e 3, o meridiano foi normalizado pela correção de cisalhamento, ficando exatamente (q m_i q^{-1}) no grupo livre; para o componente 1, o meridiano baseado é (m_1). As longitudes baseadas e os alvos preferenciais mantêm a convenção de orientação inversa documentada nas Etapas 327 e 451.

Isso evita tratar os meridianos brutos com cisalhamento como se já fossem meridianos normalizados.

## Método

A família candidata é
[
phi(m_i)=w_i,m_{i+1}^{arepsilon_i},w_i^{-1},
qquad arepsilon_iin{+1,-1},
]
com índices cíclicos e os três padrões de sinais já fixados nas etapas anteriores.

Para cada toro de origem, o conjugador comum não é procurado em uma bola arbitrária: ele é determinado pelas palavras baseadas dos meridianos:
[
z=phi(q_{m origem}),w_i,q_{m destino}^{-1}.
]
O verificador confirma igualdade exata no grupo livre para o transporte do meridiano normalizado, usando o mesmo (z) que será aplicado à longitude.

Para cada par, testam-se os dois sinais possíveis (delta=pm1) para a longitude-alvo. O defeito é
[
D=phi(lambda_{m origem}),
igl(z,lambda_{m destino}^{delta},z^{-1}igr)^{-1}.
]
A condição necessária é que a expansão de Magnus de (D), truncada nos graus 3, 4 e 5, pertença ao módulo completo do fecho normal dos relatores, calculado por saturação sob conjugação pelos três geradores e seus inversos.

O espaço ambiente tem dimensão (3^3+3^4+3^5=351). Em cada corpo, o módulo teve posto 26 e sua projeção nos graus 3 e 4 teve posto 8.

## Resultados

Foram testados os 612 sobreviventes (S_5): 594 automorfismos de (F_3) e 18 endomorfismos não sobrejetivos.

| Corpo | Pares periféricos aprovados | Candidatos aprovados nos três toros |
|---|---:|---:|
| (mathbb F_5) | 1.836/1.836 | 612/612 |
| (mathbb F_7) | 1.836/1.836 | 612/612 |
| (mathbb F_{11}) | 1.836/1.836 | 612/612 |
| (mathbb F_{101}) | 1.836/1.836 | 612/612 |

Cada par foi testado com os dois sinais de longitude; são 3.672 defeitos por corpo e 14.688 no total. O conjunto de candidatos aprovados foi idêntico nos quatro corpos.

### Coerência de orientação

Um resultado adicional: para cada candidato e cada toro, somente um sinal de longitude passou. Esse sinal é exatamente (arepsilon_i), o mesmo sinal da imagem do meridiano:
[
phi(mu_i)sim mu_{i+1}^{arepsilon_i},
qquad
phi(lambda_i)sim lambda_{i+1}^{arepsilon_i}
]
no módulo de Magnus testado.

Por componente de origem, em cada corpo, 204 candidatos exigem sinal (+1) e 408 exigem sinal (-1), acompanhando os três padrões de sinais da família. Não houve caso em que ambos os sinais fossem aceitos.

## Interpretação

A Etapa 583-W não elimina nenhum dos 612 candidatos. Ela mostra que todos passam por uma condição periférica mais específica do que a simples ação em (H_1): os três pares baseados são transportados simultaneamente, com um conjugador comum forçado pelo meridiano, e com sinais coerentes entre meridiano e longitude no quociente nilpotente de grau cinco.

Esse resultado **não** prova que os defeitos pertençam ao fecho normal completo dos relatores. Também não prova que os 612 mapas induzam automorfismos do grupo de Borromeu. A condição verificada é necessária no quociente truncado e continua sendo um teste finito.

## Limites

- Só foi testada a permutação cíclica (m_imapsto m_{i+1}^{arepsilon_i}) da família candidata.
- Os 18 endomorfismos não sobrejetivos de (F_3) permanecem na lista; não são automaticamente automorfismos do grupo quociente.
- Não foi produzida uma prova de pertencimento ao fecho normal completo para os defeitos de longitude.
- Não foi construída uma homeomorfia ambiente ou isotopia do complemento do enlace.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583w_peripheral_magnus_degree5.py`.
- Workflow: `.github/workflows/borromean-stage583w-peripheral-magnus-degree5.yml`.
- Entradas: certificados das Etapas 329, 448, 449, 450 e 451; artefatos das Etapas 582 e 583-F.
- CI: run `49657456189`, job `verify`, success.
- Certificado: `certificados/borromean_stage583w_peripheral_magnus_degree5.json`.

## Próximo passo

O próximo avanço deve buscar uma condição mais forte do que a truncação de Magnus: construir preenchimentos explícitos de Van Kampen para os defeitos periféricos, ampliando de forma controlada o orçamento de células e mantendo o conjugador comum já determinado. Em paralelo, deve-se tentar reduzir os 612 candidatos por simetrias certificadas, sem confundir equivalência de palavras com equivalência geométrica.
