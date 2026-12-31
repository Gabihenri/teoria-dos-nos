# Do fecho da trança à superfície de Seifert do trevo: certificado diagramático

## 1. Objetivo

Os capítulos 09–11 verificaram uma superfície ribbon abstrata com
\[
\chi=-1,\qquad b=1,\qquad g=1,
\]
mas não converteram suas bandas em dados espaciais que identifiquem a fronteira com o trevo. Aqui avançamos um nível: fixamos uma apresentação por trança cujo fecho é o trevo, registramos os três cruzamentos positivos e aplicamos a construção diagramática de Seifert.

O resultado é um **certificado diagramático combinatório** reproduzível. Não é uma malha PL coordenada em \(\mathbb R^3\), nem uma prova computacional de isotopia entre curvas amostradas.

## 2. Apresentação por trança

Seja \(B_2\) o grupo de tranças em duas cordas, gerado por \(\sigma_1\). Considere
\[
\beta=\sigma_1^3.
\]
Seu fecho é o nó toroidal \(T(2,3)\), isto é, o trevo (com a convenção de orientação positiva adotada). Os três fatores \(\sigma_1\) registram três cruzamentos positivos.

A permutação de extremidades induzida por \(\beta\) é
\[
\pi_\beta=(1\ 2)^3=(1\ 2).
\]
Os componentes do fecho correspondem aos ciclos da permutação de extremidades; como \(\pi_\beta\) tem um único ciclo, o fecho tem uma componente.

Este argumento identifica o tipo de nó pela apresentação padrão de trança toroidal, não por uma inferência baseada apenas em gênero ou em uma projeção numérica.

## 3. Suavização de Seifert e bandas

A suavização orientada de cada cruzamento da trança positiva \(\sigma_1^3\) produz dois círculos de Seifert. Cada um dos três cruzamentos é então restaurado por uma banda orientada. Assim, o dado diagramático tem:

| Dado | Valor | Origem |
|---|---:|---|
| Cordas da trança | 2 | \(B_2\) |
| Cruzamentos | 3 | Palavra \(\sigma_1^3\) |
| Sinais | \(+,+,+\) | Expoentes positivos |
| Círculos de Seifert | 2 | Suavização orientada |
| Bandas | 3 | Uma por cruzamento |
| Componentes da fronteira | 1 | Ciclos da permutação de fecho |

A superfície construída pelo algoritmo de Seifert é orientável. Sua retração celular tem dois vértices (discos) e três arestas (bandas), portanto
\[
\chi=2-3=-1.
\]
A fronteira tem uma componente. Pela fórmula de classificação,
\[
-1=2-2g-1\quad\Longrightarrow\quad g=1.
\]

A identificação da fronteira com o trevo decorre da construção de Seifert aplicada ao diagrama do fecho de \(\sigma_1^3\): a fronteira da superfície reconstruída é precisamente o diagrama orientado inicial, salvo a isotopia local usada na suavização e restauração das bandas.

## 4. O que o certificado computacional verifica

O programa [simulacoes/certificado_trevo_tranca.py](../simulacoes/certificado_trevo_tranca.py) não tenta reconhecer nós por amostragem geométrica. Ele verifica somente os dados discretos usados acima:

1. aplica a transposição \((1\ 2)\) três vezes;
2. calcula os ciclos da permutação de fecho;
3. confirma uma componente;
4. confirma três cruzamentos positivos;
5. calcula \(\chi=2-3=-1\) e deduz \(g=1\) usando \(b=1\).

A execução esperada é:
\[
\pi_\beta=(1\ 2),\quad c(\pi_\beta)=1,\quad
n_+=3,\quad n_-=0,\quad \chi=-1,\quad g=1.
\]

O verificador certifica a aritmética e a combinatória codificadas. A identificação topológica do fecho como \(T(2,3)\) usa o teorema clássico de que o fecho da trança de duas cordas \(\sigma_1^q\), para \(q\) ímpar, é o nó toroidal \(T(2,q)\).

## 5. Relação com a triangulação ribbon anterior

A triangulação do capítulo 11 tem 17 vértices, 42 arestas e 24 faces. Ela triangula o espessamento ribbon abstrato. O capítulo atual acrescenta a decoração diagramática que faltava para identificar a fronteira: palavra de trança, sinal dos cruzamentos, suavização e bandas.

Não se afirma que os 17 vértices da triangulação anterior já estejam posicionados em \(\mathbb R^3\), nem que exista uma aplicação PL explícita dessa malha para uma superfície espacial cuja fronteira seja o trevo. A construção clássica de Seifert fornece a superfície embutida a partir do diagrama; uma **triangulação espacial coordenada e certificada** dessa realização continua sendo um problema técnico separado.

## 6. Estado epistemológico

| Afirmação | Estado | Justificativa |
|---|---|---|
| O fecho de \(\sigma_1^3\) tem uma componente | Demonstrado combinatoriamente | Permutação de extremidades |
| O fecho é \(T(2,3)\), o trevo | Resultado clássico aplicado | Identificação de fechos de tranças toroidais |
| A suavização tem dois círculos e três bandas | Construção diagramática | Algoritmo de Seifert no diagrama de \(\sigma_1^3\) |
| A superfície de Seifert tem \(\chi=-1\), \(b=1\), \(g=1\) | Demonstrado pela construção | Contagem celular e fórmula de classificação |
| A malha do capítulo 11 está embutida em \(\mathbb R^3\) como essa superfície | Não estabelecido | Falta mapa PL espacial explícito |
| A fronteira de uma malha coordenada é isotópica ao trevo | Não estabelecido | Exige certificado espacial adicional |

## 7. Próximo problema técnico

O próximo passo é construir uma triangulação PL da superfície diagramática com coordenadas em \(\mathbb R^3\), respeitando as três bandas e suas alturas relativas nos cruzamentos. O certificado deverá verificar:

- que cada triângulo é não degenerado;
- que interseções entre simplices são exatamente as faces comuns;
- que a superfície é orientável e tem uma única componente de fronteira;
- que a projeção genérica da fronteira tem exatamente os três cruzamentos previstos, com sinais corretos;
- que os dados de sobre/subpassagem coincidem com o diagrama de \(\sigma_1^3\).

Até que essas verificações existam, a realização espacial coordenada permanece **em investigação**.

## Referências

- Birman, J. S. *Braids, Links, and Mapping Class Groups*. Princeton University Press, 1974.
- Lickorish, W. B. R. *An Introduction to Knot Theory*. Springer, 1997.
- Rolfsen, D. *Knots and Links*. Publish or Perish, 1976.
