# Etapa 583-BD — módulo de Fox em quociente não abeliano (S_5)

**Data:** 16/12/2026  
**CI homologada:** [run 49695379462](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49695379462), sucesso.  
**Artefato:** `borromean-stage583bd-nonabelian-s5-fox-module`, ID `16952069783`.  
**SHA-256 do ZIP:** `cadf661728fd92df31ede52bff46b64e2810655cbb683e95595c0db860a4642e`.

## Objetivo

As etapas 583-P, Q, S e T haviam testado condições de Fox em caracteres e em coberturas abelianas finitas. A Etapa 583-BD passa a um quociente não abeliano: uma epimorfia explícita do grupo de Borromeu para (S_5). A pergunta é se o módulo de relações detecta alguma das 1.836 imagens de relatores associadas aos 612 candidatos que sobreviveram aos testes de quocientes finitos anteriores.

## Epimorfia verificada

Fixando a convenção de composição de permutações usada pelo verificador, foram atribuídas as imagens:

[
ho(m_1)=(),
qquad
ho(m_2)=(4 5),
qquad
ho(m_3)=(1 2 3 4).
]

Em notação de arrays de imagens de (0,ldots,4), as três permutações são:

- (m_1=(0,1,2,3,4)), identidade;
- (m_2=(0,1,2,4,3)), transposição;
- (m_3=(1,2,3,0,4)), ciclo de comprimento quatro.

O verificador avaliou os três relatores da apresentação de Wirtinger e obteve identidade nos três casos. Também calculou o subgrupo gerado pelas imagens e obteve ordem 120. Portanto, a representação é sobrejetiva em (S_5), não apenas uma representação com imagem não abeliana própria.

## Critério de obstrução

Seja (F=F(m_1,m_2,m_3)), (N=langle!langle R_1,R_2,R_3angle!angle) e (ho:F	o S_5) a epimorfia acima. Para a derivada de Fox à esquerda,

[
rac{partial(uv)}{partial m_j}
=
rac{partial u}{partial m_j}
+
urac{partial v}{partial m_j}.
]

Como (ho(R_i)=1), a derivada de um conjugado satisfaz

[
ho!left(rac{partial(fR_i f^{-1})}{partial m_j}ight)
=
ho(f),
ho!left(rac{partial R_i}{partial m_j}ight).
]

Logo, se (win N), o vetor das três derivadas de Fox de (w), após aplicação de (ho), pertence ao espaço vetorial sobre (mathbb F_p) gerado por todas as translações à esquerda dos três vetores de derivadas dos relatores no anel de grupo (mathbb F_p[S_5]).

O espaço ambiente tem dimensão (3|S_5|=360). São geradas 360 linhas (120 translações para cada um dos três relatores). Se algum vetor-alvo não pertencer ao espaço, isso seria uma obstrução rigorosa à pertinência ao fecho normal completo. A pertença é apenas uma condição necessária satisfeita.

## Resultados

Foram testados todos os 612 candidatos, com as três imagens de relatores por candidato, sobre cinco corpos:

| Corpo | Dimensão | Linhas geradas | Posto | Separados | Não separados |
|---|---:|---:|---:|---:|---:|
| (mathbb F_2) | 360 | 360 | 99 | 0 | 612 |
| (mathbb F_3) | 360 | 360 | 100 | 0 | 612 |
| (mathbb F_5) | 360 | 360 | 100 | 0 | 612 |
| (mathbb F_7) | 360 | 360 | 100 | 0 | 612 |
| (mathbb F_{11}) | 360 | 360 | 100 | 0 | 612 |

Em cada corpo, os 612 candidatos passaram no teste. Não foi encontrada obstrução de Fox no módulo sobre (mathbb F_p[S_5]), para os cinco primos.

## Auditoria interna e controles

O certificado registra:

- 1.839 verificações da identidade fundamental de Fox: três relatores da apresentação e 1.836 imagens de relatores dos candidatos;
- confirmação de que os três relatores originais e todas as imagens de relatores candidatas pertencem ao núcleo da epimorfia (ho);
- concordância entre eliminação esparsa com ordem crescente de pivôs, eliminação esparsa com ordem decrescente e uma eliminação densa independente por linhas;
- concordância de todas as decisões de pertinência para os 612 candidatos nos cinco corpos;
- reconstrução dos 612 candidatos a partir dos artefatos das Etapas 582 e 583-F, sem copiar manualmente as palavras.

O ZIP do artefato foi baixado e validado localmente: o JSON interno foi lido por parser estrito e o SHA-256 do ZIP coincide com o digest publicado pela CI.

## Conclusão

A passagem de coberturas abelianas para a álgebra de grupo de uma cobertura não abeliana (S_5) não separou nenhum candidato. A dimensão 360 do módulo e os postos 99/100 mostram que o espaço de relações é próprio, mas ainda contém todos os vetores-alvo examinados.

A conclusão é negativa apenas quanto ao poder discriminatório deste teste específico: **0 dos 612 candidatos foram excluídos**. Não se conclui que os candidatos pertençam ao fecho normal completo, nem que induzam endomorfismos ou automorfismos do grupo de Borromeu. A etapa também não estabelece transporte periférico nem realização geométrica.

## Reprodutibilidade

- Preparação: `scripts/borromean_stage583bd_prepare_candidates.py`.
- Verificador: `scripts/borromean_stage583bd_nonabelian_s5_fox_module.py`.
- Workflow: `.github/workflows/borromean-stage583bd-nonabelian-s5-fox-module.yml`.
- CI: run `49695379462`, sucesso.
- Artefato: ID `16952069783`; digest ZIP registrado no cabeçalho.

## Próxima direção

Não há justificativa para repetir o mesmo módulo em mais primos sem alterar a representação ou a estrutura. A próxima etapa deve estudar módulos de Fox em coberturas não abelianas diferentes ou módulos de maior dimensão associados a extensões finitas, procurando uma representação em que os vetores-alvo deixem de pertencer ao espaço de relações. Qualquer novo teste deverá primeiro certificar a epimorfia, a convenção de Fox e o cálculo do módulo.
