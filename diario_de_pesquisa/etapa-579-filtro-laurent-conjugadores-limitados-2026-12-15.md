# Etapa 579 — filtro exaustivo de Laurent para conjugadores limitados — 15/12/2026

## Objetivo

Estender o teste da Etapa 578 dos três representantes assinados puros para toda a família conjugada com conjugadores de geradores de comprimento reduzido até 2. O teste ocorre sobre o anel de Laurent
\[
R=\mathbb Z[x^{\pm1},y^{\pm1},z^{\pm1}].
\]

A apresentação utilizada é a da Etapa 329. O relator R1 não foi testado separadamente porque a Etapa 329 certifica sua redundância no fecho normal de R2 e R3.

## Família examinada

Foram considerados mapas da forma
\[
\phi(m_i)=w_i m_{i+1}^{\varepsilon_i}w_i^{-1},
\]
com índices cíclicos, os três padrões de sinais
\[
(1,-1,-1),\quad(-1,1,-1),\quad(-1,-1,1),
\]
e cada conjugador \(w_i\) uma palavra livre reduzida de comprimento no máximo 2.

Há 37 palavras reduzidas disponíveis para cada conjugador, portanto
\[
3\cdot 37^3=151,959
\]
mapas na busca.

## Método exato

O verificador calcula o Jacobiano de Fox abelianizado das imagens conjugadas. As linhas são pré-computadas por gerador, sinal e conjugador. A regra da cadeia é então aplicada às linhas dos relatores R2 e R3.

A pertinência ao módulo de linhas é decidida por aritmética esparsa exata de polinômios de Laurent com coeficientes inteiros. O teste verifica as divisibilidades necessárias pelos fatores \((x-1)(y-1)\) e \((x-1)(z-1)\), seguidas da identidade residual cruzada exata equivalente ao teste de Cramer para as duas linhas-base da apresentação.

## Resultado certificado

| Medida | Resultado |
|---|---:|
| Padrões de sinais | 3 |
| Conjugadores reduzidos por gerador | 37 |
| Mapas testados | 151.959 |
| Mapas que passaram os testes de R2 e R3 | 151.959 |
| Mapas rejeitados pelo filtro de Laurent | 0 |

Cada padrão de sinais contribuiu com 50.653 mapas aprovados e nenhum rejeitado.

**Conclusão:** a condição de pertinência ao módulo de Alexander não discrimina nenhum dos 151.959 mapas desta família limitada. O resultado estende a observação da Etapa 578, mas não certifica que os mapas preservem o fecho normal dos relatores.

## Interpretação e limites

- A busca é exaustiva apenas nos três padrões de sinais e no raio 2 dos conjugadores dos geradores.
- A pertinência ao módulo de linhas é condição necessária, não suficiente, para pertencer ao fecho normal no grupo livre.
- Um mapa sobrevivente não é automaticamente um endomorfismo ou automorfismo do grupo apresentado.
- Não foi demonstrada a existência de inversas, nem a realização por homeomorfismos ou isotopias do enlace.
- O resultado nulo do filtro indica que aumentar novamente o número de candidatos sem fortalecer a obstrução seria pouco informativo.

## Próxima etapa

A Etapa 580 deve reavaliar a estratégia de van Kampen para os sobreviventes. Como todos os 151.959 mapas passaram pelo filtro necessário, não é adequado tratar esse filtro como redução de candidatos. A próxima busca deverá priorizar certificados exatos de preservação do fecho normal e de inversibilidade, com orçamento explícito e limites declarados.

## Homologação

- Verificador: `scripts/borromean_stage579_conjugated_laurent_module.py`.
- Certificado: `certificados/borromean_stage579_conjugated_laurent_module.json`.
- Workflow: `.github/workflows/borromean-stage579-conjugated-laurent-module.yml`.
- Execução CI: run 49636724283, job `verify`, success.
- O log do job confirma checkout do commit `d69b9ae82599e974d112a8f39bfe077d5dd83f4e`, correspondente ao HEAD atual da branch `main`.
- Certificado JSON publicado como artefato `borromean-stage579-certificate` (artifact ID 16926580609; SHA-256 do ZIP: `b5d6020e142c5f6133d4c12985d55e423ed8668caed1ad173d1b20bc05ae6002`).
