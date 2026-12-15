# Etapa 578 — módulo de Alexander sobre o anel de Laurent — 15/12/2026

## Objetivo

Substituir os testes de Fox em caracteres finitos por um teste exato no anel
R = Z[x^±1,y^±1,z^±1].

A apresentação de três meridianos é a apresentação certificada na Etapa 329.
Nela, R1 é redundante: o certificado fornece uma identidade que coloca R1
no fecho normal de R2 e R3. Assim, as linhas de Fox de R2 e R3 geram o
módulo de relações relevante para a condição necessária investigada.

## Condição necessária

Se W pertence ao fecho normal de R2,R3, a linha de derivadas de Fox de W,
após abelianização, deve pertencer ao módulo de linhas sobre R gerado pelas
linhas de Fox abelianizadas de R2 e R3.

A condição é necessária porque derivadas de conjugados de relatores, após
abelianização, são múltiplos monomiais das linhas de derivadas dos relatores;
produtos de conjugados produzem combinações no módulo de linhas.

A pertinência foi verificada exatamente: selecionado um menor 2x2 não nulo,
foram calculados os coeficientes de Cramer. Os coeficientes precisam pertencer
a R (denominadores apenas monômios com coeficiente unitário) e a terceira
coordenada deve ter resíduo exatamente zero.

## Candidatos examinados

Foram testados os três representantes puros dos padrões assinados da Etapa
412, sem conjugadores:
m_i -> m_(i+1)^epsilon_i.

Padrões:
- (1,-1,-1)
- (-1,1,-1)
- (-1,-1,1)

Para cada padrão foram examinadas as imagens dos três relatores R1,R2,R3.

## Resultado

| Medida | Resultado |
|---|---:|
| Mapas puros examinados | 3 |
| Testes de imagem de relator | 9 |
| Imagens pertencentes ao módulo de linhas | 9 |
| Mapas rejeitados pela obstrução | 0 |
| Verificações da regra de cadeia de Fox | 9/9 |

Todos os resíduos das combinações lineares foram exatamente zero. Os
coeficientes de Cramer encontrados foram Laurent-polonomiais, por exemplo,
x/z, 1/(xz), -y/x e -1/(yz), conforme o padrão e o relator.

## Interpretação

A condição exata no módulo de Alexander também não elimina os três
representantes puros. Isso é informação útil: a obstrução de módulo de
relações, mesmo sem especializar em caracteres finitos, é insuficiente para
distinguir esses três mapas.

A verificação da regra de cadeia de Fox foi realizada independentemente em
cada combinação de padrão e relator, comparando a derivada direta da palavra
substituída com o produto da linha de Fox original substituída pelo Jacobiano
abelianizado do mapa.

## Limites

- O teste cobre somente os três mapas puros com conjugadores nulos.
- A pertinência ao módulo de linhas é necessária, não suficiente, para
  pertinência ao fecho normal no grupo livre.
- Não foram examinados os 151.959 mapas conjugados das Etapas 575–577.
- Não se conclui que os três mapas sejam automorfismos do grupo, nem que
  correspondam a homeomorfismos ou isotopias do enlace.

## Próxima etapa

Etapa 579: ampliar o teste exato de Laurent para a família conjugada limitada,
usando a regra de cadeia para calcular as linhas de Fox e testar sua
pertinência ao módulo gerado por R2,R3. Preservar os coeficientes exatos e
emitir testemunhos para cada candidato sobrevivente.

## Homologação

- Verificador: `scripts/borromean_stage578_laurent_alexander_module.py`.
- Certificado: `certificados/borromean_stage578_laurent_alexander_module.json`.
- Workflow: `.github/workflows/borromean-stage578-laurent-alexander-module.yml`.
- CI de recálculo inicial: run 49635053185, success. A atualização do certificado
  e do diário será validada novamente pelo workflow disparado pelo commit
  correspondente.
