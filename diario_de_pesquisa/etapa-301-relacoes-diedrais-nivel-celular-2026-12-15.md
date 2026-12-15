# Etapa 301 — Relações diedrais no nível celular — 15/12/2026

## Objetivo
Verificar diretamente as relações da apresentação D8
\[
r^4=1,\qquad s^2=1,\qquad srs=r^{-1}
\]
nas ações simpliciais da cúspide strand, e não apenas na tabela de Cayley ou na representação em homologia.

## Método
O script `scripts/borromean_semisimplicial_d8_cell_relations.py` usa a composição de automorfismos da Etapa 298, com convenção \(f\circ g\) = aplicar primeiro \(g\), depois \(f\). Os geradores são os índices canônicos \(r=6\) e \(s=2\).

Para cada palavra, compara:
1. o automorfismo global do complexo;
2. a permutação dos 12 vértices da cúspide;
3. a permutação orientada das 36 arestas;
4. a ação nos 24 triângulos orientados;
5. a ação integral sobre os representantes celulares \(\mu_s\) e \(\lambda_s\).

Também verifica que cada mapa de arestas é bijetivo, respeita os endpoints transportados e é compatível com a fronteira celular.

## Resultados

As três relações foram verificadas exatamente:

- \(r^4=1\): igualdade com a identidade nos vértices, arestas, triângulos e nos dois ciclos em cadeias.
- \(s^2=1\): igualdade com a identidade nos mesmos níveis.
- \(srs=r^{-1}\): igualdade com a ação do inverso de \(r\), nos vértices, arestas, triângulos e nos ciclos em cadeias.

Contagens da superfície periférica:
- 12 vértices;
- 36 arestas;
- 24 triângulos.

O teste não se limitou às matrizes em \(H_1\). As composições foram comparadas nos mapas celulares e nos representantes integrais dos ciclos. Portanto, a apresentação diedral está verificada para a ação simplicial induzida na superfície periférica.

## Interpretação e limites
A etapa fecha a verificação combinatória da apresentação \(D_8\) no nível celular da cúspide. Não identifica os ciclos combinatórios com os meridianos nomeados de Meilhan, não prova realização por isometrias hiperbólicas e não estabelece isotopia ambiente marcada entre os modelos.

## CI
Workflow [49473475486](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49473475486): success. O log confirma explicitamente:
- r^4=1: vértices/arestas/triângulos e cadeias mu/lambda — PASS;
- s^2=1: mesmos níveis — PASS;
- srs=r^-1: mesmos níveis — PASS.

## Arquivos
- Verificador: `scripts/borromean_semisimplicial_d8_cell_relations.py`
- Certificado: `certificados/borromean_semisimplicial_d8_cell_relations_stage301.json`

## Próxima etapa
Etapa 302: ampliar a verificação da representação celular de \(D_8\) para toda a cadeia simplicial da superfície (grupos \(C_0,C_1,C_2\)), incluindo a comutação explícita dos operadores de fronteira \(\partial_1\) e \(\partial_2\) com cada gerador e com as relações. Isso distinguirá claramente a ação no complexo de cadeias da ação apenas sobre os ciclos escolhidos.
