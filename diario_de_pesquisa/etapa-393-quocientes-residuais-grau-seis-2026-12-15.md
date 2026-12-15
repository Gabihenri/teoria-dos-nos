# Etapa 393 — Quocientes residuais e extensão ao grau seis — 15/12/2026

## Pergunta

As sete dimensões residuais observadas em cada direção no truncamento até grau 5 são estáveis? O que acontece quando incluímos o grau 6 e todos os multiplicadores bilaterais necessários?

## Método

A expansão exponencial de Magnus foi recalculada até grau 6. Para cada um dos seis relatores \(R_1,R_2,R_3,r_1^{-1},r_2^{-1},r_3^{-1}\), foram incluídos todos os monômios multiplicadores \(u,v\) com \(|u|+|v|\leq3\). Isso produz 142 colunas por relator e 426 por apresentação, totalizando 852 colunas no espaço de 1080 coordenadas dos graus 3 a 6.

Os postos foram calculados sobre \(\mathbb Q\) por aritmética exata (SymPy DomainMatrix). As bases dos quocientes foram extraídas por colunas-pivô e registradas explicitamente no certificado.

## Resultados

| Truncamento | Posto Wirtinger | Posto candidato | Posto da soma | Interseção |
|---|---:|---:|---:|---:|
| Até grau 3 | 2 | 2 | 2 | 2 |
| Até grau 4 | 14 | 14 | 15 | 13 |
| Até grau 5 | 68 | 68 | 75 | 61 |
| Até grau 6 | 280 | 280 | 314 | 246 |

No grau 6, portanto:
[
\dim I_W=280,\quad \dim I_C=280,\quad
\dim(I_W+I_C)=314,
\]
e
[
\boxed{\dim(I_W\cap I_C)=246.}
]

Os dois quocientes residuais têm dimensão 34:
[
\dim I_W/(I_W\cap I_C)=
\dim I_C/(I_W\cap I_C)=34.
]

Comparando com o truncamento até grau 5, a dimensão residual passa de 7 para 34 em cada direção: surgem 27 dimensões adicionais de separação no novo nível de truncamento.

## Representantes explícitos

A base de complemento escolhida para o ideal candidato é formada pelas 34 colunas associadas a \(r_1^{-1}\), com multiplicadores \((u,v)\) de graus totais 0, 1 e 2. A base complementar de Wirtinger é formada pelas 34 colunas correspondentes de \(R_1\), igualmente com graus totais 0, 1 e 2.

Assim, as 34 classes residuais são representadas por:
- multiplicador grau 0: 1 coluna;
- multiplicador grau 1: 6 colunas;
- multiplicador grau 2: 27 colunas.

As colunas com multiplicadores de grau 3 foram incluídas no cálculo completo, mas não foram necessárias na escolha dessas bases complementares. Os vetores completos, com coeficientes racionais em cada palavra de grau 3 a 6, estão no certificado JSON.

A leitura mais informativa é que as 27 correspondências de grau 2 que apareciam na interseção do truncamento anterior deixam de fornecer identificações no espaço ampliado até grau 6. A discrepância no novo grau separa essas classes. As sete direções residuais anteriores permanecem dentro do novo quociente, e outras 27 aparecem.

## O que isso demonstra — e o que não demonstra

Demonstra exatamente as dimensões e os representantes dos quocientes dos dois espaços lineares truncados de Magnus, com os multiplicadores especificados.

Não demonstra que os ideais bilaterais completos sejam distintos em todos os graus, nem que os fechos normais discretos sejam diferentes. Tampouco prova que os grupos apresentados não sejam isomorfos. O resultado é uma obstrução finita e racional no truncamento até grau 6.

## Reprodutibilidade

- Script: `scripts/borromean_stage393_residual_quotients_degree6.py`.
- Certificado: `certificados/borromean_stage393_residual_quotients_degree6.json`.
- Workflow: `.github/workflows/borromean-stage393.yml`.
- CI: execução de validação exata em GitHub Actions.
