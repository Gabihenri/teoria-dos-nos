# Etapa 583-BA — ideal bilateral de Magnus até grau seis

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Código:** `186a8eca2c0caf76bb1f38bd3ec436892329a7ac`  
**CI:** [execução 49693836261](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49693836261), concluída com sucesso.  
**Artefato:** `borromean-stage583ba-magnus-bilateral-ideal-degree6`, ID `16952845037`, SHA-256 `cb1f42a9ea87c327a96ec2c7a0ffe0d4ddecbce0d874a9b5e09837ee59abf824`.

## Pergunta

Os três alvos distintos usados na Etapa 583-AE — representantes das terceiras imagens de relator dos 45 mapas em estudo — podem ser separados do fecho normal completo por uma obstrução de Magnus de grau seis?

A etapa troca o espaço linear de conjugados usado no teste até grau cinco pelo ideal bilateral completo gerado pelas diferenças dos relatores, no anel não comutativo truncado.

## Critério matemático

Seja (F=F(m_1,m_2,m_3)), (N=langle!langle R_1,R_2,R_3angle!angle) e (k=mathbb F_p). No anel de grupo (k[F]), a identidade
[
win N quadLongrightarrowquad w-1in (R_1-1,R_2-1,R_3-1)_{	ext{bilateral}}
]
é necessária: o núcleo da aplicação (k[F]	o k[F/N]) é o ideal bilateral gerado pelos (R_i-1).

Aplicamos a expansão de Magnus (m_imapsto 1+X_i) e truncamos o álgebra não comutativa módulo os termos de grau (ge 7). Se (win N), então a imagem de (w-1) deve pertencer ao ideal bilateral gerado pelas imagens dos (R_i-1) nessa álgebra truncada.

Os três relatores começam no grau de aumento 3. Portanto, até o grau 6, todos os geradores necessários do ideal são os produtos
[
X^a(R_i-1)X^b,qquad |a|+|b|le 3.
]
Foram incluídos todos esses multiplicadores monomiais à esquerda e à direita, e não apenas conjugados dos relatores. Uma falha de pertinência ao espaço calculado provaria não-pertinência ao fecho normal completo. A pertinência, por outro lado, é apenas inconclusiva.

## Domínio computacional

- Álgebra truncada: (mathbb F_plangle X_1,X_2,X_3angle/J^7).
- Dimensão total, incluindo constante: (1+3+9+27+81+243+729=1.093).
- Multiplicadores bilaterais submetidos: 142 por relator, 426 no total.
- Posto do ideal bilateral calculado: 280 em cada corpo testado.
- Corpos: (mathbb F_2,mathbb F_3,mathbb F_5,mathbb F_7,mathbb F_{11},mathbb F_{13}).
- Alvos: três palavras reduzidas de comprimento 26, provenientes de `stage583ae_targets.txt`, com índices de origem 13, 3779 e 1168 nos três padrões de sinais.

## Resultados

| Corpo | Posto do ideal | Alvo 0 | Alvo 1 | Alvo 2 |
|---|---:|---|---|---|
| (mathbb F_2) | 280 | pertence | pertence | pertence |
| (mathbb F_3) | 280 | pertence | pertence | pertence |
| (mathbb F_5) | 280 | pertence | pertence | pertence |
| (mathbb F_7) | 280 | pertence | pertence | pertence |
| (mathbb F_{11}) | 280 | pertence | pertence | pertence |
| (mathbb F_{13}) | 280 | pertence | pertence | pertence |

Nenhum dos três alvos foi separado por essa obstrução até grau seis.

## Controles e auditoria independente

Para cada corpo, a execução verificou:
- (R_1-1) pertence ao ideal;
- (m_1R_1m_1^{-1}-1) pertence ao ideal;
- (m_1-1) não pertence ao ideal.

Além da CI, uma segunda implementação independente, executada localmente, reconstruiu os 426 multiplicadores, obteve posto 280 nos seis corpos e confirmou a pertinência dos três alvos e os controles positivos/negativo.

A execução GitHub Actions concluiu com sucesso, incluindo geração e publicação do JSON. O ZIP do artefato foi baixado e o JSON interno foi lido; o digest acima coincide com o digest publicado pelo GitHub.

## Conclusão e limites

A obstrução bilateral de Magnus de grau seis **não separa** os três alvos. O resultado não prova que eles pertençam ao fecho normal completo; mostra somente que essa condição necessária, em seis especializações finitas, não os exclui.

A formulação é mais ampla que o espaço linear de conjugados até grau cinco: ela incorpora todos os multiplicadores bilaterais que podem contribuir até grau seis, incluindo os termos de produtos de desvios dos relatores. Ainda assim, permanece uma condição necessária em álgebras truncadas e não é um algoritmo completo de pertinência.

Não se conclui descida dos mapas ao grupo de Borromeu, preservação periférica ou realização geométrica.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583ba_magnus_bilateral_ideal_degree6.py`.
- Workflow: `.github/workflows/borromean-stage583ba-magnus-bilateral-ideal-degree6.yml`.
- Apresentação de origem: `certificados/borromean_stage329_explicit_wirtinger_isomorphism.json`.
- Alvos: `stage583ae_targets.txt`.
- Certificado: `certificados/borromean_stage583ba_magnus_bilateral_ideal_degree6.json`, publicado no artefato da execução 49693836261.

## Próximo passo

A próxima ampliação natural é o truncamento até grau sete, mantendo o ideal bilateral completo. Isso aumenta a dimensão para 3.280 e exige multiplicadores com (|a|+|b|le4). Antes de interpretar qualquer sobrevivência, será necessário conferir o posto e os controles em mais de um corpo e manter a conclusão estritamente necessária.
