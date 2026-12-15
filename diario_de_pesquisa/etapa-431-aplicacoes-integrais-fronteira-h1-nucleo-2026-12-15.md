# Etapa 431 — aplicações integrais da fronteira em H1 do núcleo — 15/12/2026

## Objetivo

Construir as aplicações induzidas (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)) em nível de apresentações integrais, usando (H_1(M;\mathbb Z)\cong\mathbb Z^3) certificado na Etapa 430.

## Método

A matriz integral de relações do núcleo tem 673 coordenadas de ciclos fundamentais e 1248 relações. O núcleo racional à esquerda da matriz de relações tem dimensão três. O verificador limpa denominadores, calcula a rede imagem em (mathbb Z^3) por forma normal de Hermite e obtém coordenadas integrais para o quociente. A primitividade da rede de relações, necessária para identificar esse quociente com (mathbb Z^3), foi estabelecida pela forma de Smith da Etapa 430.

Para cada componente da fronteira, o programa constrói uma árvore geradora, os ciclos fundamentais associados às cordas e todas as relações provenientes das faces triangulares. Inclui cada ciclo no complexo do núcleo e aplica as coordenadas integrais globais. Verifica que todas as relações da fonte são anuladas exatamente.

## Resultado verificado

GitHub Actions [run 49528117192](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49528117192), job `verify-stage431`: **success**.

A base integral algorítmica do alvo H_1(M;Z) = Z^3 obtida pela forma de Hermite coincide com a base coordenada padrão (denominador comum 1). As formas de Smith integrais das três apresentações de fonte têm, respectivamente, 23, 143 e 23 fatores não nulos, todos iguais a 1. Portanto, cada componente tem homologia integral livre de posto dois: H_1(T_i;Z) = Z^2. As três aplicações integrais têm imagem de posto um.\n\n| Componente combinatório | Células V/E/F | Geradores de ciclos | Posto das relações | Gerador da imagem no alvo |
|---|---:|---:|---:|---|
| 1 | 12/36/24 | 25 | 23 | ((-1,1,0)) |
| 2 | 72/216/144 | 145 | 143 | ((1,0,0)) |
| 3 | 12/36/24 | 25 | 23 | ((0,0,1)) |

Os três geradores de imagem são primitivos em (mathbb Z^3). Como colunas, formam uma matriz de determinante \\(-1\\); portanto constituem uma base unimodular do alvo e as três imagens somadas geram todo (H_1(M;\\mathbb Z)). O certificado conserva, para cada gerador fundamental da fonte, seu multiplicador inteiro em relação ao gerador de imagem, além das formas de Smith integrais das fontes. Assim, as aplicações estão especificadas em apresentações integrais completas, e não apenas por posto ou por redução modular. Todas as relações de faces da fonte são enviadas exatamente a zero.

## Interpretação e cautelas

Cada inclusão (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)) tem imagem cíclica infinita e núcleo de posto um. Isso coincide com o padrão esperado para toros periféricos de um exterior de enlace.

**Ainda não identificamos os geradores primitivos dos núcleos com longitudes preferenciais.** Tampouco as três componentes combinatórias foram associadas aos rótulos geométricos dos componentes do enlace. A base do alvo é algorítmica e ainda não foi convertida para a base dos meridianos de Wirtinger.

## Arquivos

- Verificador: `scripts/borromean_stage431_integral_boundary_h1_maps.py`.
- Certificado: `certificados/borromean_stage431_integral_boundary_h1_maps.json`.
- Workflow: `.github/workflows/borromean-stage431.yml`.

**Classificação:** aplicações integrais induzidas calculadas em apresentações completas; identificação periférica geométrica permanece aberta.

## Errata de transcrição do certificado

Na auditoria subsequente da Etapa 432, detectou-se que a lista de multiplicadores do componente combinatório 2 no JSON arquivado tinha 147 entradas, embora a apresentação da fonte tivesse 145 geradores. A lista foi substituída pela saída exata de 145 entradas recuperada do log da execução aprovada 49528293731 (job 152485535107). O verificador original da Etapa 431 e seu resultado CI não foram alterados; corrigiu-se somente a transcrição manual do certificado. Agora os comprimentos das três listas coincidem com 25, 145 e 25 geradores.
