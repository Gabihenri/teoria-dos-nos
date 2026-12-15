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

**Status:** execução verificada; resultados e limites abaixo.


## Resultado verificado

- GitHub Actions [run 49532336082](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49532336082), job `verify-stage440`: **success**.
- Os três relatores têm comprimento 10; foram geradas 300 regras válidas de substituição por arcos complementares de comprimento no máximo 4.
- Busca otimizada: conjugadores reduzidos de comprimento até 4. O único êxito foi para a fronteira 2: seu meridiano baseado é exatamente (m_1), com conjugador vazio e palavra de diferença já vazia.
- Para as fronteiras 1 e 3, nenhum conjugador de comprimento até 4 foi certificado pelo redutor. Isso é inconclusivo.
- Para as três longitudes, não foi encontrado conjugador para a longitude preferencial nem para sua inversa dentro deste procedimento limitado.

## Interpretação

O resultado positivo da fronteira 2 é uma igualdade exata, não apenas uma coincidência de abelianização. Para as outras cinco comparações negativas, não se conclui desigualdade no grupo: os relatores não foram provados como apresentação de Dehn e a busca de conjugadores foi limitada. Em particular, não se pode declarar fechada a identificação periférica não abeliana dos três toros.

**Status:** verificador executado com sucesso; conclusão matemática parcial e explícita.
