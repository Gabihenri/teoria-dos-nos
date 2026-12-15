# Etapa 440 — busca limitada de conjugadores por reduções de Dehn — 15/12/2026

## Motivação
A Etapa 439 reduziu os seis laços periféricos à apresentação de Wirtinger, mas os testes no grupo livre não detectaram as conjugações esperadas. Aqui usamos os relatores explícitos da Etapa 329.

Cada relator tem comprimento 10. O verificador constrói substituições exatas: se um arco cíclico de comprimento pelo menos 6 de um relator aparece numa palavra, ele pode ser substituído pelo inverso do arco complementar. Cada substituição preserva o elemento do grupo e diminui estritamente o comprimento.

## Busca
Para cada meridiano e longitude, enumeramos conjugadores reduzidos de comprimento até 6 e testamos a palavra
\[
q\,t\,q^{-1}\,w^{-1}.
\]
Se as substituições a reduzem à palavra vazia, o certificado contém o conjugador e a sequência de reduções, constituindo prova verificável da igualdade no grupo apresentado.

## Limites
Os relatores não foram demonstrados como uma apresentação de Dehn. Portanto, não reduzir uma palavra a vazia não prova que ela seja não trivial. A enumeração de conjugadores é limitada a comprimento 6. Resultados negativos serão classificados apenas como inconclusivos.

**Status:** execução pendente.
