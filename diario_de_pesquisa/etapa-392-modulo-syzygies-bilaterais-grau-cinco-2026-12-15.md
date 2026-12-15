# Etapa 392 — Módulo de syzygies bilateral e interseção dos ideais truncados — 15/12/2026

## Objetivo

Determinar exatamente as dependências lineares entre as colunas bilaterais que geram os componentes de graus 3, 4 e 5 dos dois ideais de Magnus examinados na etapa 391. Separar as dependências internas de cada apresentação das relações que identificam elementos comuns aos dois ideais.

## Construção

Para cada um dos seis relatores (R_1,R_2,R_3,r_1^{-1},r_2^{-1},r_3^{-1}), foram usados todos os multiplicadores monomiais (u,v) em três letras com (|u|+|v|\leq2). Cada relator fornece 34 colunas (u(g-1)v), totalizando 204 colunas em um espaço de 351 coordenadas (graus 3 a 5).

O cálculo é feito sobre \(\mathbb Q\), por redução de Gauss exata. O núcleo completo da aplicação linear combinada foi calculado, e em seguida mapeado para o espaço comum dos dois ideais para extrair uma base do quociente das syzygies pelas dependências internas.

## Resultados

| Quantidade | Dimensão |
|---|---:|
| Ideal bilateral de Wirtinger | 68 |
| Ideal bilateral candidato | 68 |
| Soma dos dois ideais | 75 |
| Interseção dos dois ideais | 61 |
| Núcleo da matriz combinada (204 colunas) | 129 |
| Syzygies internas de Wirtinger | 34 |
| Syzygies internas candidatas | 34 |
| Syzygies cruzadas independentes | 61 |

A identidade dimensional é
[
129=34+34+61.
]
E a fórmula da dimensão da interseção é
[
68+68-75=61.
]

Cada bloco de 34 colunas associado a um relator individual tem posto 34. Por grau total do multiplicador, os blocos combinados têm postos: grau 0, 6; grau 1, 36; grau 2, 54 (162 colunas). As 108 dependências do bloco de grau 2 refletem o colapso de muitas colunas de multiplicadores quadráticos no componente homogêneo de grau 5.

## Estrutura da base cruzada

A base de 61 syzygies cruzadas se decompõe, na base de representantes escolhida, em:
- 27 identificações entre colunas de (R_1) e (r_1^{-1}), com multiplicadores de grau 2;
- 27 identificações entre colunas de (R_2) e (r_2^{-1}), também com multiplicadores de grau 2;
- 7 relações adicionais que envolvem simultaneamente (R_1,R_2,r_1^{-1},r_2^{-1}), com multiplicadores de graus 0, 1 e 2.

Não aparece (R_3) nem (r_3^{-1}) na base cruzada escolhida. Isso é compatível com a assimetria de pertinência da etapa 391, mas não prova uma afirmação geral sobre os fechos normais. A base é dependente da escolha de pivôs; as dimensões da interseção e do quociente, por outro lado, são invariantes do espaço linear calculado.

## Interpretação

No corte de Magnus até grau 5, os dois ideais bilaterais são bastante próximos: ambos têm dimensão 68 e compartilham um subespaço de dimensão 61. A diferença entre eles é, portanto, de dimensão 7 nesse espaço ambiente.

A base cruzada explicita que 54 dimensões comuns vêm de correspondências quadráticas entre os primeiros dois relatores, enquanto as 7 restantes exigem combinações entre os dois primeiros pares de relatores e coeficientes de graus inferiores.

## Limitações

O resultado é um cálculo de syzygies como espaços vetoriais finitos no truncamento de graus 3–5 sobre \(\mathbb Q\). Não é uma apresentação do módulo não comutativo completo de syzygies sobre a álgebra livre. Também não estabelece identidades integrais no anel de grupo, igualdade ou desigualdade dos fechos normais, nem não-isomorfismo dos grupos apresentados.

## Reprodutibilidade

- Script: `scripts/borromean_stage392_two_sided_syzygies.py`.
- Certificado: `certificados/borromean_stage392_two_sided_syzygy_module_degree5.json`.
- Workflow: `.github/workflows/borromean-stage392.yml`.
