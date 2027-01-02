# 41. Órbitas aritméticas e classificação topológica: alcance e limites

**Estado editorial:** síntese de trabalho. O capítulo separa o teorema aritmético de contagem das órbitas de multiplicadores das classificações topológicas de espaços lens e dos cálculos de torção. Não afirma uma classificação geral de autoequivalências.

## 41.1. Três relações distintas

Para espaços lens \(L(p,q)\), uma congruência sobre parâmetros pode fornecer um critério de equivalência homotópica, enquanto a equivalência simples e o homeomorfismo obedecem a condições mais rígidas. Uma terceira questão — o valor da torção de Whitehead de uma equivalência específica — depende do mapa e de seu complexo de cadeias, não apenas dos parâmetros dos espaços.

Devem ser mantidos separados:
1. órbitas aritméticas de multiplicadores;
2. classes de equivalência homotópica ou simples-homotópica dos espaços;
3. torção de Whitehead de um mapa celular particular.

## 41.2. Contagem das órbitas de sinal

Se \(n>1\) é ímpar e
\[
n=\prod_{i=1}^{r}p_i^{e_i},
\]
então
\[
\#\{a\pmod n:a^2\equiv1\pmod n\}=2^r.
\]
Pelo teorema chinês dos restos, cada solução corresponde a uma escolha independente \(a\equiv\pm1\pmod{p_i^{e_i}}\). Como \(n\) é ímpar, \(a\mapsto-a\) não tem ponto fixo entre as unidades: \(a\equiv-a\pmod n\) implicaria \(n\mid2a\), impossível. Logo o número de órbitas é
\[
2^{r-1}=2^{\omega(n)-1}.
\]
Esta é uma afirmação puramente aritmética.

## 41.3. O que os critérios de espaços lens dizem

Na convenção usada no acervo para espaços lens tridimensionais:
- a equivalência homotópica de \(L(p,q)\) e \(L(p,q')\) é caracterizada por \(qq'\equiv\pm m^2\pmod p\), para alguma unidade \(m\) módulo \(p\);
- a equivalência simples-homotópica é caracterizada por \(q'\equiv\pm q^{\pm1}\pmod p\), coincidindo, nesse contexto, com a classificação não orientada por homeomorfismo.

São critérios sobre os parâmetros dos espaços lens. Não identificam automaticamente a torção de um mapa escolhido nem autorizam transportar resultados para outras variedades ou para a colagem C15.

## 41.4. Exemplo: \(L(7,1)\) e \(L(7,2)\)

Como \(1\cdot2\equiv2^2\pmod7\), os espaços são homotopicamente equivalentes. Mas
\[
\{\pm1,\pm1^{-1}\}\pmod7=\{1,6\},
\]
e \(2\notin\{1,6\}\). Portanto não são simples-homotopicamente equivalentes nem homeomorfos.

O exemplo mostra que equivalência homotópica não implica equivalência simples. O cálculo explícito da classe de Whitehead de uma equivalência particular continua sendo uma questão adicional; a congruência, sozinha, não fornece suas coordenadas.

## 41.5. Exemplos de órbitas em ordens compostas

Para \(n=15=3\cdot5\), existem quatro raízes de \(a^2\equiv1\pmod{15}\), agrupadas em \(\{1,14\}\) e \(\{4,11\}\). Para \(n=21=3\cdot7\), as órbitas são \(\{1,20\}\) e \(\{8,13\}\). Em ambos os casos a contagem aritmética fornece duas órbitas.

Os capítulos 39 e 40 estudam representantes algébricos e celulares específicos associados a C15 e C21. Seus cálculos de unidades residuais e torção são resultados adicionais, com hipóteses e convenções próprias. Não decorrem apenas da contagem \(2^{\omega(n)-1}\).

## 41.6. Quadro de níveis e implicações

| Dado ou relação | O que estabelece | O que não estabelece sozinho |
|---|---|---|
| \(a^2\equiv1\pmod n\) | multiplicador aritmeticamente admissível no modelo considerado | existência/classificação de homeomorfismo |
| órbita por \(a\mapsto-a\) | agrupamento aritmético de soluções | igualdade ou distinção de torções |
| critério quadrático lens | equivalência homotópica no contexto citado | equivalência simples |
| critério \(q'\equiv\pm q^{\pm1}\) | equivalência simples/homeomorfismo não orientado lens 3D | classificação fora dessa família |
| complexo celular de uma equivalência | permite definir/calcular \(\tau(f)\) | não é substituído por congruências dos parâmetros |

## 41.7. Classificação epistemológica

- **Demonstrado aritmeticamente:** contagem \(2^{\omega(n)}\) de raízes e \(2^{\omega(n)-1}\) órbitas de sinal para \(n>1\) ímpar, por fatoração prima e teorema chinês dos restos.
- **Teoremas clássicos aplicados:** critérios de equivalência homotópica e simples-homotópica para espaços lens, e o critério de Whitehead que relaciona torção nula a equivalência simples.
- **Deduzido nos exemplos:** \(L(7,1)\simeq L(7,2)\), mas não são simples-homotopicamente equivalentes; as órbitas de sinal de C15 e C21.
- **Verificado computacionalmente:** os testes modulares indicados nos registros técnicos são verificações finitas de congruências; não substituem as demonstrações gerais.
- **Em aberto:** coordenadas da torção de uma equivalência específica em \(\operatorname{Wh}(C_7)\); classificações completas de mapas/autoequivalências fora dos critérios citados; identificação da colagem geométrica original C15 e cálculo de sua torção.

## 41.8. Proveniência e limites

Fonte aritmética: [Capítulo 31 — órbitas aritméticas dos multiplicadores em ordens ímpares](31-orbitas-aritmeticas-multiplicadores-ordem-impar.md), registro AH.7.449. Fonte topológica: [Capítulo 21 — equivalência homotópica, equivalência simples e torção de Whitehead](21-equivalencia-homotopica-simples-whitehead.md). Comparações C15/C21: capítulos 39 e 40.

As referências bibliográficas clássicas e as convenções de orientação devem ser conferidas no acervo bibliográfico antes de submissão. Este capítulo não amplia os resultados para além dos contextos explicitamente citados.

**Ressalva C15:** a torção da colagem geométrica original C15 continua em aberto. Resultados de unidades residuais, modelos auxiliares ou órbitas aritméticas não resolvem essa questão sem identificação do mapa celular original e cálculo de sua torção.

**Estado:** síntese editorial de trabalho; revisão bibliográfica, build e inspeção visual do PDF pendentes.
