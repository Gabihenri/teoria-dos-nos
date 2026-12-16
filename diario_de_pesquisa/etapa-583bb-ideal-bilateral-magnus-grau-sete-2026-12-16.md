# Etapa 583-BB — ideal bilateral de Magnus até grau sete

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**Código:** `064073b03bfb1da384745cfeb251dfb3d9f0c813`  
**CI:** [execução 49694206778](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49694206778), concluída com sucesso.  
**Artefato:** `borromean-stage583bb-magnus-bilateral-ideal-degree7`, ID `16952855403`, SHA-256 `1be30596d85ed81b7c46ab4679257211f77182c27f4410cd39096daabfe8709e`.

## Objetivo

Dar continuidade à Etapa 583-BA, elevando o truncamento de Magnus do grau seis para o grau sete e preservando o ideal bilateral completo gerado pelos três relatores da apresentação de Wirtinger.

São testados os mesmos três alvos distintos de `stage583ae_targets.txt`, cada um com comprimento reduzido 26.

## Critério matemático

Seja (F=F(m_1,m_2,m_3)), (N=\langle\!\langle R_1,R_2,R_3\rangle\!\rangle) e (k=\mathbb F_p). A condição necessária usada é
[
w\in N\quad\Longrightarrow\quad
w-1\in (R_1-1,R_2-1,R_3-1)_{\text{ideal bilateral em }k[F]}.
]

Aplicando a expansão de Magnus (m_i\mapsto 1+X_i) e truncando todos os termos de grau de aumento maior ou igual a oito, a imagem de (w-1) deve pertencer ao espaço gerado pelos produtos
[
X^a(R_i-1)X^b,\qquad |a|+|b|\le4.
]
A restrição decorre do fato de que os três desvios (R_i-1) começam no grau de aumento três. Todos os multiplicadores monomiais à esquerda e à direita com esse limite foram incluídos.

Uma falha de pertinência ao espaço calculado é uma obstrução rigorosa à pertinência no fecho normal completo. A pertinência ao espaço truncado é inconclusiva.

## Implementação e domínio

- Álgebra não comutativa truncada em grau sete: dimensão total (1+3+9+27+81+243+729+2187=3280), incluindo a constante.
- Multiplicadores monomiais (X^a,X^b) com (|a|+|b|\le4): 547 pares por relator.
- Três relatores: 1.641 produtos bilaterais submetidos ao algoritmo.
- Eliminação modular esparsa, com pivôs normalizados.
- Corpos testados: (mathbb F_2,mathbb F_3,mathbb F_5,mathbb F_7,mathbb F_{11},mathbb F_{13}).

## Resultados

| Corpo | Dimensão | Produtos submetidos | Posto do ideal | Alvo 0 | Alvo 1 | Alvo 2 |
|---|---:|---:|---:|---|---|---|
| (mathbb F_2) | 3.280 | 1.641 | 1.054 | pertence | pertence | pertence |
| (mathbb F_3) | 3.280 | 1.641 | 1.054 | pertence | pertence | pertence |
| (mathbb F_5) | 3.280 | 1.641 | 1.054 | pertence | pertence | pertence |
| (mathbb F_7) | 3.280 | 1.641 | 1.054 | pertence | pertence | pertence |
| (mathbb F_{11}) | 3.280 | 1.641 | 1.054 | pertence | pertence | pertence |
| (mathbb F_{13}) | 3.280 | 1.641 | 1.054 | pertence | pertence | pertence |

Os três alvos possuem 720 termos Magnus não constantes em (mathbb F_2), e 768 termos em (mathbb F_3), ou 785 termos nos quatro corpos restantes. Todos pertencem ao ideal bilateral truncado em cada especialização.

## Controles

Em cada corpo, o certificado verifica:
- (R_1-1) pertence ao ideal;
- (m_1R_1m_1^{-1}-1) pertence ao ideal;
- (m_1-1) não pertence ao ideal.

A CI terminou com sucesso, gerou o JSON de certificado e publicou o artefato. O arquivo ZIP foi baixado, seu JSON interno foi lido e o SHA-256 conferido com o digest informado pelo GitHub.

## Conclusão e limites

**A obstrução bilateral de Magnus até grau sete não separa nenhum dos três alvos.**

O posto 1.054, constante nos seis corpos, é uma observação computacional sobre essas especializações; não é, por si só, uma afirmação de posto sobre os inteiros ou sobre uma álgebra completa não truncada.

A sobrevivência dos alvos significa apenas que esta condição necessária truncada não os exclui. Não demonstra que pertençam ao fecho normal completo, nem que os mapas associados descendam a endomorfismos ou automorfismos do grupo de Borromeu. Também não estabelece preservação periférica ou realização geométrica.

## Reprodutibilidade

- Verificador: `scripts/borromean_stage583bb_magnus_bilateral_ideal_degree7.py`.
- Workflow: `.github/workflows/borromean-stage583bb-magnus-bilateral-ideal-degree7.yml`.
- Apresentação: `certificados/borromean_stage329_explicit_wirtinger_isomorphism.json`.
- Alvos: `stage583ae_targets.txt`.
- Certificado: `certificados/borromean_stage583bb_magnus_bilateral_ideal_degree7.json`, no artefato da execução 49694206778.

## Próxima direção

Antes de simplesmente elevar novamente o grau, convém comparar a estrutura dos espaços de relações em graus seis e sete e identificar se a sobrevivência dos alvos decorre de relações graduadas comuns ou de coincidências específicas das especializações. Uma alternativa é buscar uma obstrução independente da filtração de Magnus, preservando a distinção entre condições necessárias e testes finitos inconclusivos.
