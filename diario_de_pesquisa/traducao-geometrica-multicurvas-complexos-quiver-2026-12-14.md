# Tradução geométrica de multicurvas em complexos sobre a álgebra do quiver — procedimento geral

**Data:** 14/12/2026  
**Fonte principal:** Lukas Lewark e Claudius Zibrowius, “Rasmussen invariants of Whitehead doubles and other satellites”, *Journal für die reine und angewandte Mathematik* 816 (2024), pp. 241–296, DOI: 10.1515/crelle-2024-0061, §5.1, pp. 270–272, especialmente Figura 12 e Exemplos 5.1–5.3.  
**Status:** formalização fiel do procedimento explicitamente descrito pelos autores; não é uma generalização nova nem uma prova independente da classificação de [16].

## 1. Dados geométricos fixados

Considere a esfera quatro-puncturada especial \(S^2_{4,*}\), com um puncture distinguido. Fixe:

1. a parametrização \(\mathcal A=A_{\mathrm{sup}}\cup A_{\mathrm{esq}}\), formada pelos dois arcos tracejados que começam e terminam no puncture especial e separam os três punctures restantes;
2. o embedding do quiver da equação (5.1) do artigo na superfície;
3. a identificação dos vértices prescrita por esse embedding:
   \[
   A_{\mathrm{sup}}\longleftrightarrow \circ,\qquad
   A_{\mathrm{esq}}\longleftrightarrow \bullet.
   \]

A álgebra \(\mathcal B\) é a álgebra do quiver com loops \(D_\circ,D_\bullet\), setas \(S_\circ,S_\bullet\) e as relações de anulação indicadas na equação (5.1). Os elementos agregados são \(D=D_\circ+D_\bullet\) e \(S=S_\circ+S_\bullet\). A convenção de produto é da direita para a esquerda.

## 2. Entrada: uma curva em posição mínima

Seja \(\gamma\) uma curva imersa admissível do tipo considerado pelos autores. Homotope \(\gamma\), relativamente à condição de fronteira pertinente, para que o número de interseções com \(\mathcal A\) seja mínimo. Ponha
\[
X=\gamma\cap\mathcal A.
\]
Cada ponto \(x\in X\) torna-se um gerador \(g_x\) do complexo.

A tipagem é local e vem do arco que contém \(x\):
\[
x\in A_{\mathrm{sup}}\Rightarrow g_x\text{ é do tipo }\circ,
\qquad
x\in A_{\mathrm{esq}}\Rightarrow g_x\text{ é do tipo }\bullet.
\]
Assim, a sequência de tipos depende da ordem dos pontos de interseção ao longo de \(\gamma\), não de uma ordem arbitrária dos vértices no desenho.

## 3. Diferenciais: subarcos elementares

Percorra \(\gamma\) e considere dois pontos consecutivos \(x,y\in X\). O trecho \(\alpha\subset\gamma\) entre eles não encontra a parametrização em seu interior. Em notação parametrizada, se \(\alpha:[a_0,a_1]\to S^2_{4,*}\), então
\[
\alpha^{-1}(\mathcal A)=\{a_0,a_1\}.
\]
Esse trecho produz uma aresta do diferencial entre \(g_x\) e \(g_y\).

O embedding do quiver determina o rótulo algébrico \(b_\alpha\in\mathcal B\) e a direção da seta: escolhe-se o caminho do quiver que é homotópico a \(\alpha\) relativamente à parametrização. O artigo descreve esse caminho como único. Portanto, a seta é
\[
g_x\xrightarrow{\,b_\alpha\,}g_y
\quad\text{ou}\quad
g_y\xrightarrow{\,b_\alpha\,}g_x,
\]
conforme a orientação determinada pelo caminho no quiver.

**Cuidado lógico:** a unicidade é a do caminho no quiver embutido, na classe de homotopia relativa à parametrização. Não é uma afirmação de que toda classe do grupo fundamental seja representada por uma palavra única sem escolhas adicionais.

## 4. Esquema operacional

Dada a curva e o embedding fixado:

1. colocar a curva em posição de interseção mínima com os dois arcos;
2. listar as interseções em ordem ao longo da curva;
3. criar um gerador para cada interseção;
4. atribuir \(\circ\) ou \(\bullet\) segundo o arco;
5. para cada par consecutivo, tomar o subarco elementar;
6. encontrar o caminho homotópico correspondente no quiver embutido;
7. usar esse caminho para determinar rótulo e direção da seta;
8. verificar as relações da álgebra e, quando houver graduação, conferir a compatibilidade das graduações.

O resultado é um complexo sobre \(\mathcal B\), definido segundo as convenções fixadas. A classificação mais ampla que garante a correspondência entre classes de homotopia de complexos bigraduados e multicurvas é atribuída pelos autores a [16, Theorem 1.5]; o presente roteiro apenas explicita a tradução local que eles descrevem nas pp. 271–272.

## 5. Verificações de consistência

Para uma reconstrução concreta, devem ser checados separadamente:

- **contagem:** número de geradores = número de interseções mínimas;
- **tipagem:** cada gerador recebe o vértice correspondente ao arco;
- **adjacência:** cada subarco entre interseções consecutivas gera a seta pertinente;
- **rótulo:** o caminho do quiver fornece um elemento admissível de \(\mathcal B\);
- **direção:** a orientação da seta é a prescrita pelo caminho;
- **graduação:** se indicada, \(q(y)+q(b_\alpha)-q(x)=0\) e \(h(y)-h(x)=1\);
- **independência de apresentação:** mudanças por homotopia admissível não devem ser confundidas com mudanças arbitrárias do embedding ou da parametrização.

## 6. Teste de referência: \(T_a\)

O caso do pretzel \((2,-3)\)-tangle \(T_a\) fornece o teste já auditado:

- sequência de tipos na cadeia: \(\circ,\bullet,\bullet,\bullet,\bullet,\circ,\circ,\bullet,\bullet\);
- contagens: três \(\circ\) e seis \(\bullet\);
- rótulos espaciais dos oito diferenciais, na cadeia apresentada: \(S,D,S^2,D,S,D,S,D\);
- a saída do atlas kht++ para \(T_a\) tem nove idempotentes na mesma sequência de tipos, sob a correspondência \(\text{⬯}\leftrightarrow\circ\) e \(\text{⬮}\leftrightarrow\bullet\).

A Figura 12(c), lida diretamente no PDF, mostra seis pontos no arco esquerdo e três no arco superior. Isso concorda com a regra da p. 271 e com a cadeia. A frase do Exemplo 5.3 na p. 272, que diz “três vezes” para o arco esquerdo e “seis” para o outro, está invertida quanto à contagem dos arcos. A conclusão subsequente sobre três geradores \(\circ\) e seis \(\bullet\) está de acordo com a cadeia.

## 7. Limites e questões ainda abertas

Este procedimento não resolve, por si só:

- como calcular eficientemente a posição mínima de uma curva arbitrária;
- como implementar de modo robusto o teste de homotopia entre subarcos e caminhos do quiver;
- como tratar em geral componentes compactas e seus sistemas locais;
- como transportar a graduação absoluta entre escolhas de orientação e parametrização;
- como provar invariância do algoritmo sob todas as mudanças admissíveis de representantes.

Esses pontos exigem consulta detalhada a Kotelskiy–Watson–Zibrowius [16] e aos algoritmos computacionais suplementares. Não se deve anunciar um algoritmo completo implementável apenas com a descrição local das pp. 271–272.

## Referências

- Lewark, L.; Zibrowius, C. *Rasmussen invariants of Whitehead doubles and other satellites*. J. reine angew. Math. 816 (2024), 241–296. DOI: [10.1515/crelle-2024-0061](https://doi.org/10.1515/crelle-2024-0061). Especialmente §5.1, pp. 270–272.
- Kotelskiy, A.; Watson, L.; Zibrowius, C. *Immersed curves in Khovanov homology*. Preprint (2019), arXiv:1910.14584. É a referência [16] de Lewark–Zibrowius; os resultados citados no contexto são Theorems 1.1 e 1.5 e Proposition 6.15. Versão disponível em [arXiv:1910.14584](https://arxiv.org/abs/1910.14584).


## 8. Levantamento ao recobrimento duplo e forma normal (*peg-board*)

A seção 6.3 do mesmo artigo fornece uma ferramenta geométrica para tornar a análise de curvas menos dependente de desenhos planos. A esfera \(S^2_{4,*}\) é vista como quociente do toro duplamente ramificado nos quatro punctures; o recobrimento universal do toro é
\[
\mathbb R^2\setminus\mathbb Z^2.
\]
A escolha de recobrimento adotada pelos autores faz o arco esquerdo da parametrização levantar em retas verticais e o arco superior em retas horizontais.

Para uma curva não compacta, os autores definem um representante \(\varepsilon\)-peg-board: representante de comprimento mínimo na classe de homotopia, sujeito a permanecer à distância \(\varepsilon\) dos quatro punctures (fora das extremidades), com \(0<\varepsilon<1/2\). Ao levantar esses representantes e fazer \(\varepsilon\to0\), obtém-se o representante singular peg-board, único a menos de transformação de deck. A inclinação próxima a uma extremidade define a inclinação da curva nesse puncture.

Para as curvas racionais \(a_{p/q}\), o levantamento de um representante \(\varepsilon\)-peg-board suficientemente pequeno é um segmento reto de inclinação \(p/q\) que conecta dois punctures não especiais. Isso fornece uma descrição linear exata para essa subclasse de curvas.

**O que isso acrescenta ao procedimento anterior:** as interseções com os dois arcos podem ser estudadas no levantamento como encontros com as famílias de retas horizontais e verticais. A escolha de um levantamento fixa a ambiguidade por transformações de deck; trocar o levantamento desloca a figura por uma transformação inteira, sem alterar a classe geométrica projetada.

**Limite:** a forma normal não transforma automaticamente toda curva em um segmento reto. A afirmação de segmento reto é específica às curvas racionais \(a_{p/q}\); para curvas gerais, o representante singular pode ser piecewise linear e deve ser reconstruído a partir da classe de homotopia. Também não basta contar cruzamentos na cobertura para obter os rótulos do quiver: ainda é necessário identificar, para cada subarco elementar, o caminho homotópico no embedding do quiver.

**Próximo problema técnico:** construir, para uma curva geral em forma normal, uma codificação finita dos subarcos elementares no recobrimento e provar que a codificação determina o caminho correspondente no quiver embutido. Só depois disso teremos uma implementação algorítmica fiel à construção matemática.

Fonte: Lewark–Zibrowius, §6.3, pp. 280–282, Definitions 6.3–6.5; PDF oficial, DOI 10.1515/crelle-2024-0061.


## 9. Lema combinatório para curvas racionais: palavra de cruzamentos

Esta é uma dedução elementar a partir da forma normal da Definição 6.5, não uma fórmula enunciada literalmente pelos autores.

Considere uma curva racional de inclinação \(p/q\), com \(p,q\in\mathbb Z\), \(\gcd(|p|,|q|)=1\) e \(pq\ne0\). Escolha um levantamento por transformação de deck de modo que o segmento tenha extremos \((0,0)\) e \((q,p)\):
\[
\lambda(t)=(qt,pt),\qquad 0\le t\le1.
\]
Pela convenção da p. 281, as retas verticais inteiras \(x=k\) correspondem ao arco esquerdo e a objetos \(\bullet\); as retas horizontais inteiras \(y=\ell\) correspondem ao arco superior e a objetos \(\circ\).

**Lema.** O segmento encontra exatamente \(|q|-1\) retas verticais inteiras interiores e \(|p|-1\) retas horizontais inteiras interiores. Todos os encontros são distintos. Logo
\[
\boxed{N(p,q)=|p|+|q|-2.}
\]
A palavra ordenada de tipos é obtida ordenando os tempos
\[
V:\ t=k/q,\quad k\in\mathbb Z,\quad 0<k/q<1,
\qquad
H:\ t=\ell/p,\quad \ell\in\mathbb Z,\quad 0<\ell/p<1,
\]
e substituindo \(V\mapsto\bullet\), \(H\mapsto\circ\).

**Prova.** A coordenada \(x(t)=qt\) atravessa \(|q|-1\) valores inteiros estritamente interiores; \(y(t)=pt\) atravessa \(|p|-1\). Se um encontro vertical e um horizontal coincidissem em \(t\in(0,1)\), então \(qt,pt\in\mathbb Z\). Como \(\gcd(p,q)=1\), isso implicaria \(t\in\mathbb Z\), impossível. Portanto, os encontros são distintos e a contagem soma. Uma transformação de deck inteira translada o segmento e as famílias de retas simultaneamente; os tempos relativos e a palavra não mudam.

**Exemplos:**

| Inclinação \(p/q\) | Palavra de tipos | \(N(p,q)\) |
|---|---|---:|
| \(1/2\) | \(\bullet\) | 1 |
| \(2/3\) | \(\bullet\,\circ\,\bullet\) | 3 |
| \(3/5\) | \(\bullet\,\circ\,\bullet\,\bullet\,\circ\,\bullet\) | 6 |
| \(2/5\) | \(\bullet\,\bullet\,\circ\,\bullet\,\bullet\) | 5 |
| \(-2/3\) | \(\bullet\,\circ\,\bullet\) | 3 |

A palavra depende da orientação escolhida para percorrer o segmento; inverter a orientação inverte a palavra, mas não a contagem.

**Limites.** (i) O lema vale apenas para as curvas racionais da Definição 6.5 cujo levantamento é um segmento reto. (ii) As inclinações \(0\) e \(\infty\) foram excluídas porque o segmento coincide com uma família de retas da parametrização e exige as convenções especiais dos autores. (iii) A palavra \(V/H\) determina a sequência de tipos dos geradores, mas **não determina por si só os rótulos \(D,S\), suas potências nem as direções das setas**; para isso é necessário reconstruir os subarcos e seus caminhos no quiver embutido. (iv) Para curvas gerais, a forma peg-board é piecewise linear e a fórmula não se aplica sem decomposição e análise adicionais.

**Resultado desta etapa:** para a subclasse racional não axial, obtivemos uma codificação finita e explícita da sequência de geradores, invariante por transformação de deck. A determinação dos diferenciais continua sendo um problema separado.

Fonte: Lewark–Zibrowius, §6.3, Definition 6.5, p. 281. A fórmula de contagem e a palavra \(V/H\) são deduções próprias a partir da definição e da identificação das retas de levantamento.


## 9. Lema de contagem e palavra de tipos para uma curva racional

Fixe a normalização do recobrimento em que o segmento levantado liga dois pontos da rede cuja diferença é o vetor primitivo \((q,p)\), com \(\gcd(|p|,|q|)=1\). Parametrize-o por
\[
\lambda(t)=(qt,pt),\qquad 0\le t\le1.
\]
As retas verticais inteiras representam o arco esquerdo (tipo \(\bullet\)); as horizontais inteiras representam o arco superior (tipo \(\circ\)). Os extremos são punctures e não são contados como interseções interiores.

Defina
\[
V(q)=
\begin{cases}|q|-1,&q\ne0,\\0,&q=0,\end{cases}
\qquad
H(p)=
\begin{cases}|p|-1,&p\ne0,\\0,&p=0.\end{cases}
\]

**Lema.** O número de interseções interiores com a família vertical é \(V(q)\), e com a família horizontal é \(H(p)\). Como \(\gcd(|p|,|q|)=1\), não há interseção interior simultânea com uma vertical e uma horizontal. Logo
\[
N(p,q)=V(q)+H(p).
\]
Em particular, se \(pq\ne0\),
\[
N(p,q)=|p|+|q|-2.
\]
Nos casos axiais primitivos \((p,q)=(0,\pm1)\) ou \((\pm1,0)\), \(N=0\).

**Demonstração.** Uma interseção vertical interior satisfaz \(qt=j\), com \(j\) inteiro estritamente entre \(0\) e \(q\), ou entre \(q\) e \(0\) se \(q<0\). Há \(|q|-1\) tais inteiros quando \(q\ne0\). Analogamente, as interseções horizontais satisfazem \(pt=k\), e há \(|p|-1\) quando \(p\ne0\). Se um encontro fosse simultaneamente vertical e horizontal, teríamos \(t=j/q=k/p\), isto é, \(pj=qk\). Como \(p,q\) são coprimos, um encontro interior implicaria que \(q\mid j\) e \(p\mid k\), impossível para \(0<|j|<|q|\), \(0<|k|<|p|\). Portanto, os conjuntos são disjuntos e as contagens somam. \(\square\)

### Palavra ordenada de tipos

Para \(p,q\ne0\), os tempos de encontro são:
\[
t_j^{(V)}=\frac{j}{|q|},\quad j=1,\ldots,|q|-1
\qquad(\text{tipo }\bullet),
\]
\[
t_k^{(H)}=\frac{k}{|p|},\quad k=1,\ldots,|p|-1
\qquad(\text{tipo }\circ).
\]
Ordenando a união desses tempos, obtemos a palavra de tipos ao longo do segmento. A coprimalidade garante que não há empates. Para segmentos orientados no sentido contrário, a palavra é lida na ordem inversa.

Exemplos:
- \((p,q)=(2,3)\): tempos \(1/3,1/2,2/3\), palavra \(\bullet\circ\bullet\);
- \((p,q)=(3,5)\): tempos \(1/5,1/3,2/5,3/5,2/3,4/5\), palavra \(\bullet\circ\bullet\bullet\circ\bullet\);
- \((p,q)=(-2,3)\): a mesma palavra de tipos para a orientação parametrizada \(\lambda(t)=(3t,-2t)\), embora a inclinação assinada seja diferente.

**Observação importante.** A palavra de tipos e a contagem dependem de \((|p|,|q|)\), não dos sinais de \(p,q\). Portanto, não podem, sozinhas, determinar todos os rótulos e direções dos diferenciais: a inclinação assinada, a orientação do segmento, o posicionamento do quiver e a classe de homotopia relativa continuam necessários. Isso impede inferir \(D\), \(S\), \(S^2\) ou a orientação das setas apenas da palavra \(\circ/\bullet\).

### Algoritmo exato para a palavra

1. Gere os pares \((j/|q|,\bullet)\), \(j=1,\ldots,|q|-1\), quando \(q\ne0\).
2. Gere os pares \((k/|p|,\circ)\), \(k=1,\ldots,|p|-1\), quando \(p\ne0\).
3. Ordene por primeiro componente crescente.
4. Leia o segundo componente nessa ordem; inverta a lista se a orientação do segmento for invertida.

O algoritmo é finito, determinístico e exato (comparação de racionais). Ele calcula somente o conjunto de geradores tipados; ainda não calcula os diferenciais do complexo.

## 10. O que falta para obter os rótulos das setas

Entre dois encontros consecutivos, o segmento levantado atravessa uma região do plano sem cruzar as linhas inteiras verticais ou horizontais. A sequência de regiões atravessadas registra informação geométrica adicional, mas ainda não é, por si só, um caminho no quiver: é preciso explicitar o embedding do quiver na superfície e a regra que associa ao subarco o caminho homotópico único referido pelos autores.

Em particular, não se deve identificar automaticamente:
- cruzamento vertical com uma letra \(D\) ou \(S\);
- cruzamento horizontal com uma letra \(D\) ou \(S\);
- inclinação positiva/negativa com orientação direta/inversa de uma seta.

A tradução precisa depende do caminho no quiver embutido, não apenas da palavra de tipos. O próximo trabalho será reconstruir o embedding e calcular essa associação em exemplos racionais pequenos, confrontando cada resultado com o atlas kht++ ou com os complexos explicitamente publicados.


## 11. Auditoria do quiver embutido e teste de graduação das setas

A leitura conjunta da Figura 1 e da Figura 2 de Kotelskiy–Watson–Zibrowius (KWZ) torna explícita a estrutura que a descrição resumida de Lewark–Zibrowius pressupõe:

1. A esfera \(S^2_{4,*}\), com o puncture especial, os dois arcos parametrizadores e o quiver embutido, é um espaço parametrizado cuja retração por deformação recupera o quiver.
2. Os rótulos \(D\) e \(S\) também aparecem nos cordões de bordo do puncture especial; esses cordões registram como a superfície se retrai no quiver.
3. Um segmento da curva, após retração, fornece um caminho no quiver. Esse caminho determina a palavra algébrica em \(D,S\), enquanto os pontos de interseção com os arcos parametrizadores são os geradores.

A Figura 2 de KWZ fornece exemplos explícitos:
\[
[\circ\xrightarrow{S}\bullet\xrightarrow{D}\bullet
\xrightarrow{S^2}\bullet]
\]
e um exemplo de laço/segmento com expressão \(D-S^2\). Esses exemplos são referências de calibração para qualquer reconstrução computacional.

### 11.1. Regra de graduação como teste independente

Para uma seta rotulada por \(a\), de \(x\) para \(y\), as convenções de graduação do artigo implicam
\[
q(y)+q(a)-q(x)=0,\qquad h(y)-h(x)=1.
\]
Como
\[
q(D)=-2,\quad q(S)=-1,\quad q(S^n)=-n,
\]
uma seta \(x\xrightarrow{S^n}y\) deve satisfazer
\[
h(y)=h(x)+1,\qquad q(y)-q(x)=n.
\]
Para \(D^n\), a condição correspondente é
\[
h(y)=h(x)+1,\qquad q(y)-q(x)=2n.
\]
Em particular:
- \(S^{2r+1}\) troca o tipo de vértice;
- \(S^{2r}\) preserva o tipo;
- \(D^r\) preserva o tipo.

Essas condições restringem os rótulos possíveis, mas não identificam sempre o rótulo de forma única. Por exemplo, \(D\) e \(S^2\) têm ambos grau quântico \(-2\) e preservam o tipo de vértice. A distinção entre eles precisa vir do caminho no quiver embutido, não da bigraduação isolada.

### 11.2. Consequência operacional para uma curva parametrizada

Dado um subarco \(\alpha\) entre dois encontros consecutivos com a parametrização:

1. Identificar os geradores \(x,y\) nos extremos e seus tipos \(\circ,\bullet\).
2. Determinar o caminho de \(\alpha\) no quiver pela retração da superfície, relativamente aos arcos parametrizadores.
3. Ler a palavra \(b_\alpha\) no caminho; ela fornece o rótulo algébrico.
4. Orientar a seta do extremo com menor \(h\) para o extremo com maior \(h\), exigindo diferença homológica \(+1\).
5. Conferir a diferença quântica com o grau do rótulo.
6. Rejeitar qualquer interpretação que viole tipo de vértice, relações da álgebra ou graduação.

O passo 2 continua sendo o núcleo geométrico delicado. A figura publicada fixa o embedding, mas uma implementação rigorosa precisa codificar a retração por deformação (ou uma apresentação combinatória equivalente da superfície cortada), e não inferir a palavra apenas da posição visual ou do cruzamento horizontal/vertical.

### 11.3. Fontes primárias e distinção entre os dois algoritmos

- Kotelskiy, Watson e Zibrowius, *Immersed curves in Khovanov homology*, arXiv:1910.14584, especialmente Teoremas 1.1 e 1.5, Figuras 1 e 2 e a discussão da retração da superfície no quiver: https://arxiv.org/abs/1910.14584.
- Lewark e Zibrowius, *Rasmussen invariants of Whitehead doubles and other satellites*, seção 5.1, especialmente a tradução de subarcos em setas e a observação sobre o algoritmo de *arrow pushing*: https://doi.org/10.1515/crelle-2024-0061.
- A referência [8] citada por Lewark–Zibrowius para *arrow pushing* é Hanselman, Rasmussen e Watson, *Bordered Floer homology for manifolds with torus boundary via immersed curves*, JAMS 37 (2024), 391–498. Ela não deve ser confundida com KWZ, referência [16] no artigo de Lewark–Zibrowius, que estabelece a álgebra e a classificação de multicurvas para Khovanov/Bar–Natan.

**Estado:** as regras de graduação e a função da retração estão identificadas; ainda não foi derivada uma fórmula fechada que leve diretamente de \((p,q)\) aos rótulos \(D,S\) e às direções de todas as setas. O próximo teste controlado deve usar uma curva racional simples e reconstruir explicitamente cada subarco no quiver, cotejando com o complexo conhecido.


## 12. Calibração explícita: tangles racionais de \(n\) torções

A página impressa 56 de Kotelskiy–Watson–Zibrowius, Exemplo 6.2, fornece uma família explícita de complexos para os tangles racionais \(T_n\) e \(T_{-n}\). A leitura deve ser feita diretamente na fórmula tipográfica da página, não apenas no OCR.

Para \(n>0\), a cadeia de \(T_n\) começa com
\[
{}_0^{\,n}\circ
\xrightarrow{S}
{}_1^{\,n+1}\bullet
\xrightarrow{D}
{}_2^{\,n+3}\bullet
\xrightarrow{S^2}
{}_3^{\,n+5}\bullet
\xrightarrow{D}\cdots
\xrightarrow{\phantom{D}}
{}_n^{\,3n-1}\bullet .
\]
A notação usa o índice inferior para a graduação homológica \(h\) e o superior para a graduação quântica \(q\). A fórmula publicada é uma cadeia linear; os termos intermediários e o padrão final devem ser lidos com a restrição de índices da figura, sem extrapolar um último rótulo quando \(n\) é pequeno.

Para a família negativa, a fórmula impressa é apresentada da esquerda para a direita como
\[
{}_{-n}^{\,-3n+1}\circ
\xrightarrow{\ \cdots\ }
{}_{-3}^{\,-n-5}\circ
\xrightarrow{S^2}
{}_{-2}^{\,-n-3}\bullet
\xrightarrow{D}
{}_{-1}^{\,-n-1}\bullet
\xrightarrow{S}
{}_{0}^{\,-n}\circ .
\]
O primeiro trecho, indicado por reticências na fonte, não deve ser completado por simetria sem consulta à expressão integral. A fórmula é registrada aqui como referência de comparação, mas não será usada para inferir uma regra geral de inclinação antes de verificar os índices e os tipos em cada caso particular.

### 12.1. O que este exemplo realmente demonstra

- A correspondência segmento \(\mapsto\) caminho no quiver \(\mapsto\) potência de \(S\) ou \(D\) é explicitamente afirmada em KWZ, seção 1.2.
- A família racional \(T_n\) tem uma descrição algébrica explícita; geometricamente, sua curva é obtida da curva do tangle trivial por torções de Dehn.
- Assim, \(T_n\) fornece uma família de calibração independente para qualquer algoritmo que reconstrua rótulos a partir do levantamento geométrico.
- Não é correto identificar *arrow pushing* com a leitura de um subarco da curva. Em KWZ, *arrow pushing* é parte do procedimento de simplificação de precurvas/estruturas algébricas para obter a curva; a leitura da curva de volta para o complexo usa a retração por deformação ao quiver.

### 12.2. Testes de graduação na família positiva

A sequência inicial permite verificar as regras de graduação sem ambiguidade:
\[
q(S)=-1,\quad q(D)=-2,\quad q(S^2)=-2.
\]
Para cada seta \(x\xrightarrow a y\), verificar:
\[
h(y)-h(x)=1,\qquad q(y)-q(x)=-q(a).
\]
No padrão impresso:
- \(S\) aumenta \(q\) em 1;
- \(D\) aumenta \(q\) em 2;
- \(S^2\) aumenta \(q\) em 2.

A graduação não distingue \(D\) de \(S^2\); o caminho no quiver é que o faz. Esta família fornece, portanto, um teste concreto para a distinção geométrica entre os dois caminhos.

### 12.3. Plano de verificação computacional

Para cada \(n=1,2,3,4\):
1. Obter a curva \(BN(\widetilde T_n)\) pela curva trivial e pela torção de Dehn correspondente.
2. Colocá-la em posição transversal em relação aos dois arcos parametrizadores.
3. Enumerar os geradores e seus tipos.
4. Para cada subarco entre geradores consecutivos, retrair explicitamente ao quiver e registrar a palavra.
5. Comparar as palavras com a cadeia publicada no Exemplo 6.2.
6. Aplicar os testes de graduação e as relações \(DS=SD=0\) (na notação da álgebra do artigo).

**Limite atual:** a fórmula publicada é um benchmark para os complexos de tangles racionais de torção; ainda não foi demonstrado que a palavra de cruzamentos obtida do segmento de inclinação \(p/q\), por si só, reproduz a cadeia. A reconstrução do caminho retraído continua necessária.
