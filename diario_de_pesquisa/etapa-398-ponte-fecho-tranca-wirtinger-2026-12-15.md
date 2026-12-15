# Etapa 398 — Teste de ponte entre a apresentação de fecho e a de Wirtinger — 15/12/2026

## Pergunta

A identificação provisória \(x_i\mapsto m_i\) leva os relatores do fecho da trança aos relatores de Wirtinger? Se não, podemos concluir algo sobre os fechos normais?

## Dados de entrada verificados

- Etapa 329: apresentação de Wirtinger \(\langle m_1,m_2,m_3\mid R_1,R_2,R_3\rangle\), com certificado explícito de que \(R_1\) pertence ao fecho normal de \(R_2,R_3\).
- Etapa 373: apresentação candidata \(\langle x_1,x_2,x_3\mid r_1,r_2,r_3\rangle\), com \(r_i=x_i^{-1}\beta(x_i)\) e \(\beta=\gamma^3\).

## Teste executado

Aplicamos a identificação de rótulos \(x_1\mapsto m_1\), \(x_2\mapsto m_2\), \(x_3\mapsto m_3\) e comparamos cada relator candidato com cada \(R_j\) e \(R_j^{-1}\), por igualdade literal e conjugação em \(F_3\). A conjugação foi decidida por redução cíclica exata.

| Relator | Comprimento reduzido | Conjugado a algum \(R_j^{\pm1}\)? |
|---|---:|---|
| \(r_1\) | 16 | Não |
| \(r_2\) | 10 | Não |
| \(r_3\) | 26 | Não |

Nenhum dos nove pares positivos foi encontrado; os testes cobrem todos os três relatores-alvo e seus inversos.

## Interpretação correta

O resultado elimina apenas a possibilidade simples de identificar, termo a termo ou por conjugação individual, os relatores candidatos com os relatores de Wirtinger sob o mapa de geradores identidade.

**Não** decide se \(r_i\) pertence ao fecho normal \(\langle\!\langle R_1,R_2,R_3\rangle\!\rangle\), nem a inclusão inversa. Um elemento pode pertencer a um fecho normal sem ser conjugado a um único relator: pode ser produto de vários conjugados de relatores e inversos.

O certificado da Etapa 329 continua válido para outra ponte já construída: a apresentação semissimplicial reduzida por Tietze, com dois relatores, é isomorfa à apresentação de Wirtinger via automorfismo de Nielsen explícito. Ainda falta derivar uma transformação de Nielsen/Tietze que ligue a apresentação do fecho da trança àquela apresentação semissimplicial, ou construir produtos explícitos de conjugados nas duas direções.

## Próximo passo

A Etapa 399 deve recuperar a apresentação semissimplicial reduzida da Etapa 318 e a sequência de eliminações de Tietze. Em seguida, comparar seus dois relatores com \(r_1,r_2,r_3\), procurando uma transformação de geradores e relatores verificável. Não usar apenas abelianização ou igualdade de grupos conhecidos como substituto de um certificado marcado.

## Reprodutibilidade

- Script: `scripts/borromean_stage398_candidate_wirtinger_normal_closure.py`.
- Certificado: `certificados/borromean_stage398_candidate_wirtinger_normal_closure.json`.
- Workflow: `.github/workflows/borromean-stage398.yml`.

**Classificação:** obstrução à conjugação individual sob a marcação identidade; nenhuma inclusão de fechos normais ou isomorfismo marcado foi provado nesta etapa.
