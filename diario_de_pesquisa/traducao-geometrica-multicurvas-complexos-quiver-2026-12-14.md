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

Considere uma curva racional de inclinação \(p/q\), com \(p,q\in\mathbb Z\), \(\gcd(|p|,|q|)=1\) e \(pq\ne0\). Em coordenadas duplicadas do recobrimento, escolha um representante afim
\[
\lambda(t)=(a+qt,b+pt),\qquad 0\le t\le1,
\]
com a classe de paridade de \((a,b)\) escolhida de modo que ambos os extremos sejam punctures não especiais. Na convenção usada neste diário, o puncture especial tem classe \((0,0)\pmod2\). Como \((q,p)\not\equiv(0,0)\pmod2\) para um vetor primitivo não nulo, há classes iniciais não especiais para as quais também o extremo final é não especial. A translação afim não altera os tempos dos encontros com as famílias de retas inteiras.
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


## 12. Calibração explícita: tangles racionais de \(n\) torções — transcrição corrigida

A fonte primária foi conferida diretamente no PDF de Kotelskiy–Watson–Zibrowius, *Immersed Curves in Khovanov Homology*, página impressa 56, Exemplo 6.2 (PDF arXiv v2, página 55, Figura/fórmulas imediatamente antes da Figura 28). A transcrição abaixo substitui a tentativa anterior e deve prevalecer sobre qualquer OCR.

O artigo afirma que o invariante de arco do tangle trivial é um único arco da Figura 2a. Os invariantes dos tangles de \(n\) torções são obtidos aplicando a esse arco as torções de Dehn correspondentes. A cadeia algébrica é apresentada explicitamente:

Para \(n>0\), os termos exibidos seguem o padrão
\[
n_0\,\circ
\xrightarrow{S}
(n+1)_1\,\bullet
\xrightarrow{D}
(n+3)_2\,\bullet
\xrightarrow{S^2}
(n+5)_3\,\bullet
\xrightarrow{D}\cdots
\xrightarrow{}
(3n-1)_n\,\bullet .
\]
Aqui o número superior é a graduação quântica \(q\), o inferior é a graduação homológica \(h\); os rótulos das setas são os que aparecem sobre as setas na fórmula impressa. O padrão visível é \(S,D,S^2,D,\ldots\); a fórmula tipográfica completa deve ser consultada para instâncias pequenas, nas quais a sequência truncada não deve ser completada artificialmente.

Para \(T_{-n}\), a fórmula impressa é orientada da esquerda para a direita e começa em
\[
(-3n+1)_{-n}\,\bullet
\longrightarrow\cdots
\xrightarrow{D}
(-n-5)_{-3}\,\circ
\xrightarrow{S^2}
(-n-3)_{-2}\,\bullet
\xrightarrow{D}
(-n-1)_{-1}\,\bullet
\xrightarrow{S}
(-n)_0\,\circ .
\]
O trecho omitido não será reconstruído por simetria: a fonte mostra reticências. Em particular, a transcrição anterior que começava com \((-n)_0\circ\) e terminava em \((-3n+1)_{-n}\circ\) estava invertida quanto aos extremos e incorreta quanto ao tipo do primeiro gerador. Esta versão corrigida é a referência documental.

### 12.1. Verificação das graduações

Para cada seta \(x\xrightarrow a y\), as convenções são
\[
h(y)-h(x)=1,\qquad q(y)-q(x)=-q(a).
\]
Como \(q(S)=-1\), \(q(D)=-2\) e \(q(S^2)=-2\):
- \(S\) aumenta \(q\) em 1;
- \(D\) aumenta \(q\) em 2;
- \(S^2\) aumenta \(q\) em 2.

A graduação não distingue \(D\) de \(S^2\). A distinção é geométrica: os caminhos no quiver embutido são diferentes, embora tenham o mesmo grau quântico e preservem o tipo de vértice.

### 12.2. O que o Exemplo 6.2 fornece — e o que não fornece

O resultado explícito é mais forte do que uma simples lista de complexos: para os tangles de \(n\) torções, o invariante de arco é obtido aplicando torções de Dehn à curva do tangle trivial. O artigo afirma ainda que, sobre \(\mathbb F_2\), o invariante de arco de qualquer tangle racional é obtido empurrando o componente do tangle que não contém o ponto de redução para a fronteira da bola. Os autores dizem esperar a mesma afirmação sobre um corpo geral, mas não a demonstram nesse exemplo.

Portanto:
- para a família de \(n\)-twist tangles, temos uma construção geométrica por torções de Dehn;
- para tangles racionais gerais, o texto fornece a afirmação sobre \(\mathbb F_2\);
- não se deve afirmar que a fórmula linear acima, sozinha, descreve todos os tangles racionais;
- também não se deve confundir a construção por torção de Dehn com uma fórmula universal que extraia \(D,S\) de \((p,q)\) sem registrar a palavra de torções e a parametrização.

### 12.3. Novo caminho de investigação

A família \(T_n\) permite testar a tradução em um caso controlado. O procedimento correto é:
1. partir do arco trivial da Figura 2a;
2. aplicar a torção de Dehn indicada para obter a curva de \(T_n\);
3. colocar a curva em posição transversal aos arcos parametrizadores;
4. identificar os geradores como interseções;
5. retrair cada subarco ao quiver embutido e ler o caminho;
6. comparar os rótulos obtidos com o padrão \(S,D,S^2,D,\ldots\) da cadeia publicada;
7. conferir as graduações e as relações \(DS=SD=0\).

**Estado:** a cadeia do Exemplo 6.2 foi agora transcrita diretamente da fonte visual e corrigida. Ainda não construímos a retração de cada subarco da curva torcida; essa continua sendo a etapa necessária para demonstrar, geometricamente, por que os rótulos alternam entre \(D\) e \(S^2\) após o primeiro \(S\).

Fonte: Kotelskiy–Watson–Zibrowius, *Immersed Curves in Khovanov Homology*, Exemplo 6.2, p. 56, https://arxiv.org/abs/1910.14584.


## 13. Ação do grupo de classes de mapeamento: caminho construtivo para tangles racionais

A seção 8.1 de KWZ fornece uma ferramenta construtiva que complementa o Exemplo 6.2. O Teorema 8.1 afirma, em característica 2, que para um tangle apontado \(T\) e uma classe \(\rho\) do grupo de classes de mapeamento da esfera quatro-puncturada que fixa o puncture de redução,
\[
\widetilde{\mathrm{BN}}(\rho(T))
=\rho\bigl(\widetilde{\mathrm{BN}}(T)\bigr),
\qquad
L_n(\rho(T))=\rho\bigl(L_n(T)\bigr).
\]
O texto declara que a seção trabalha em característica 2; não devemos ampliar a afirmação para um corpo arbitrário sem prova adicional.

Na demonstração, os autores reduzem a verificação a uma meia torção \(\tau\), e depois obtêm o caso geral por composição. Ao final, identificam dois twists de Dehn, em torno dos arcos \(b^\perp\) e \(c^\perp\), que geram o subgrupo do grupo de classes de mapeamento que fixa o puncture de redução.

### 13.1. Consequência para a construção geométrica

Para um tangle racional apresentado por uma palavra de twists
\[
\rho=\tau_{i_m}^{\varepsilon_m}\cdots\tau_{i_1}^{\varepsilon_1},
\qquad
i_j\in\{b^\perp,c^\perp\},\quad
\varepsilon_j\in\{+1,-1\},
\]
a curva de arco é obtida aplicando essa palavra à curva do tangle trivial:
\[
\widetilde{\mathrm{BN}}(T_\rho)
=\rho(\gamma_0)
\quad\text{(sobre }\mathbb F_2\text{)}.
\]
A ordem de composição deve ser mantida explicitamente: a transformação mais à direita é aplicada primeiro. Esta fórmula é uma consequência direta da naturalidade do Teorema 8.1, desde que a palavra \(\rho\) represente a ação topológica do tangle considerado e preserve o puncture de redução.

### 13.2. Algoritmo em duas camadas

A construção pode agora ser separada em duas tarefas independentes:

**Camada geométrica**
1. Obter uma apresentação do tangle racional por uma palavra de twists nos dois geradores.
2. Aplicar sucessivamente os twists à curva inicial \(\gamma_0\), mantendo a classe de homotopia e a parametrização.
3. Representar a curva resultante no recobrimento toroidal e colocá-la em posição transversal com os arcos parametrizadores.

**Camada algébrica**
4. Marcar os geradores nos encontros com os arcos parametrizadores.
5. Para cada subarco, retrair a superfície ao quiver embutido.
6. Ler o caminho e seu rótulo \(D^r\) ou \(S^r\).
7. Verificar direção e bigraduação; comparar com o complexo algébrico do tangle.

A primeira camada é sustentada pela naturalidade do Teorema 8.1. A segunda é a regra de leitura de curvas estabelecida em KWZ, seção 1.2, e exige a implementação explícita da retração.

### 13.3. Cuidado com inclinações e coordenadas

Não foi fixada aqui uma matriz \(SL(2,\mathbb Z)\) para cada twist. Para fazê-lo corretamente, precisamos identificar:
- a base ordenada de \(H_1(T^2;\mathbb Z)\);
- quais classes levantadas correspondem a \(b^\perp\) e \(c^\perp\);
- a orientação positiva dos twists;
- a convenção de composição de mapas.

Sem esses dados, escrever matrizes como \(\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) ou \(\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\) seria uma escolha não justificada e poderia trocar sinais ou eixos. A palavra de twists é, por enquanto, a representação segura.

### 13.4. Escopo e pendências

- **Comprovado na fonte:** naturalidade sob a ação do grupo de classes de mapeamento que fixa o puncture de redução, na característica 2; geração do subgrupo relevante pelos dois twists indicados.
- **Construção deduzida:** aplicar a palavra de twists à curva trivial fornece a curva do tangle racional correspondente, sobre \(\mathbb F_2\).
- **Ainda pendente:** fixar matrizes e convenções de inclinação; implementar a ação geométrica; implementar a retração de cada subarco ao quiver; comparar todos os rótulos e graus com o complexo.
- **Não afirmado:** que a fórmula de contagem \(N(p,q)=|p|+|q|-2\) por si só recupere a palavra de twists ou os rótulos do complexo.

Fonte primária: KWZ, seção 8.1, Teorema 8.1 e demonstração, pp. 71–77; https://arxiv.org/abs/1910.14584.


## 14. Primeira matriz de monodromia no pillowcase: cálculo sem ambiguidade

A seção 8.2 de KWZ fixa coordenadas explícitas para o pillowcase \(P=T^2/\iota\), com \(T^2=\mathbb R^2/\mathbb Z^2\). No recobrimento, os quatro pontos ramificados são
\[
p_0=(0,0),\quad p_1=(0,1),\quad p_2=(1,1),\quad p_3=(1,0),
\]
e \(p_0\) corresponde ao puncture especial. As coordenadas \((x,y)\) são as coordenadas do quadrado fundamental da fonte, não as coordenadas complexas usadas anteriormente na representação radial dos quatro punctures.

Os autores identificam o twist de Dehn \(\tau_{12}\), que troca os punctures 1 e 2, com a transformação linear no toro
\[
(x,y)\longmapsto(x+y,y).
\]
Na base ordenada \((e_x,e_y)\) de \(H_1(T^2;\mathbb Z)\), com vetores escritos em coluna, sua matriz é
\[
M_{12}=
\begin{pmatrix}
1&1\\
0&1
\end{pmatrix},
\qquad
\binom{x'}{y'}=M_{12}\binom{x}{y}.
\]
Logo, para um vetor primitivo de levantamento \(v=(q,p)^T\), a ação é
\[
(q,p)\longmapsto(q+p,p).
\]
Se a inclinação é definida por \(r=p/q\), então, quando \(q+p\ne0\),
\[
r\longmapsto r'=\frac{p}{q+p}=\frac{r}{1+r}.
\]
A fórmula vale para a ação linear no recobrimento e para a convenção de inclinação \(y/x\) explicitamente adotada aqui. Se outro texto usar inclinação \(x/y\), ou escrever vetores como linhas, a fórmula fracionária muda; a matriz e a convenção devem sempre ser declaradas juntas.

### 14.1. Testes elementares

- Vetor horizontal \((1,0)\) permanece \((1,0)\).
- Vetor vertical \((0,1)\) vai para \((1,1)\).
- Vetor diagonal \((1,1)\) vai para \((2,1)\).
- O determinante é \(1\), portanto a transformação preserva a orientação e a primitividade dos vetores inteiros.

A matriz inversa é
\[
M_{12}^{-1}=
\begin{pmatrix}
1&-1\\
0&1
\end{pmatrix},
\qquad
(q,p)\longmapsto(q-p,p),
\]
correspondendo ao twist inverso.

### 14.2. O que ainda não podemos identificar

A matriz acima está rigorosamente associada ao twist \(\tau_{12}\) na identificação do pillowcase da seção 8.2. Não se deve, sem uma identificação explícita de arcos e orientação, chamá-la automaticamente de matriz do twist em torno de \(b^\perp\) ou \(c^\perp\) na parametrização da seção 8.1. KWZ afirma que os twists em torno de \(b^\perp,c^\perp\) geram o subgrupo que fixa o puncture especial; a seção 8.2 descreve a ação de \(\tau_{12}\) e diz que o mesmo argumento vale para \(\tau_{23}\). A correspondência exata entre esses nomes e a base usada no nosso modelo precisa ser conferida nas figuras antes de atribuir a segunda matriz.

A matriz de \(\tau_{23}\) foi derivada na seção 15 por conjugação orientada, usando a rotação de 90 graus no toro e a mesma convenção de positividade de \(\tau_{12}\).

### 14.3. Consequência para o programa de tangles racionais

Temos agora um gerador explicitamente calculado da ação no toro. Para uma palavra que use apenas \(\tau_{12}^{\pm1}\), a matriz total é uma potência \(M_{12}^k\), e a ação sobre vetores primitivos é exata:
\[
M_{12}^k=
\begin{pmatrix}
1&k\\
0&1
\end{pmatrix},
\qquad
(q,p)\longmapsto(q+kp,p).
\]
Para palavras que envolvam também \(\tau_{23}^{\pm1}\), a matriz total é obtida multiplicando as matrizes dos dois geradores na ordem da palavra, conforme a seção 15. Isso descreve a ação matricial, mas não fornece por si só uma palavra canônica para cada tangle racional.

**Classificação do resultado:** a matriz de \(\tau_{12}\) é explícita em KWZ; a matriz de \(\tau_{23}\) é deduzida na seção 15 por conjugação orientada. As ações matriciais dos dois geradores estão estabelecidas. A tradução dos vetores transformados para os rótulos \(D,S\) permanece em aberto.

Fonte primária: KWZ, seção 8.2, Proposição 8.3 e demonstração, pp. 77–78; especialmente a ação de \(\tau_{12}\) e a matriz no recobrimento toroidal. https://arxiv.org/abs/1910.14584.


## 15. Segundo twist e representação matricial dos geradores

A Figura 49 da fonte fixa os pontos ramificados no quadrado fundamental \([-1,1]^2\) (com a identificação hiperlíptica): \(p_1=(0,1)\), \(p_2=(1,1)\) e \(p_3=(1,0)\). O arco que une \(p_1\) a \(p_2\) é horizontal; o que une \(p_2\) a \(p_3\) é vertical. A demonstração da Proposição 8.3 identifica \(\tau_{12}\) com
\[
M_{12}=\begin{pmatrix}1&1\\0&1\end{pmatrix}
\]
e declara que o mesmo argumento vale para \(\tau_{23}\) (KWZ, pp. 77–78).

### 15.1. Derivação de \(M_{23}\) por conjugação orientada

Considere a rotação positiva de \(90^\circ\) do toro,
\[
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
Ela preserva a orientação, leva a direção horizontal à vertical e leva o par de pontos \((p_1,p_2)\) ao par \((p_3,p_2)\), considerando as identificações do quadrado fundamental. Um twist de Dehn positivo é transportado por um homeomorfismo orientado para o twist positivo em torno da curva imagem. Portanto, com a mesma convenção de positividade adotada para \(M_{12}\), o twist no eixo vertical é conjugado por \(R\):
\[
M_{23}=R M_{12}R^{-1}
=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]
Em coordenadas:
\[
(x,y)\longmapsto(x,y-x).
\]
Para o vetor coluna \((q,p)^T\), isso dá
\[
(q,p)\longmapsto(q,p-q).
\]
Quando \(q\ne0\), a inclinação \(r=p/q\) transforma-se em
\[
r\longmapsto r'=r-1.
\]
A matriz inversa é
\[
M_{23}^{-1}=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad(q,p)\longmapsto(q,p+q).
\]

**Nota de convenção:** o sinal negativo não foi escolhido por analogia visual informal. Ele resulta da conjugação por uma rotação que preserva a orientação, mantendo a mesma convenção de twist positivo usada na matriz publicada de \(\tau_{12}\). Se invertermos a orientação do twist, ambas as matrizes devem ser invertidas de forma consistente.

### 15.2. Verificações algébricas

As duas matrizes pertencem a \(SL(2,\mathbb Z)\):
\[
\det M_{12}=\det M_{23}=1.
\]
Ambas preservam vetores primitivos. Por exemplo:
\[
(2,3)\xrightarrow{M_{12}}(5,3),
\qquad
(2,3)\xrightarrow{M_{23}}(2,1).
\]
As inclinações \(3/2\) passam, respectivamente, a \(3/5\) e \(1/2\), em acordo com as fórmulas \(r/(1+r)\) e \(r-1\).

As matrizes não comutam:
\[
M_{12}M_{23}=
\begin{pmatrix}0&1\\-1&1\end{pmatrix},
\qquad
M_{23}M_{12}=
\begin{pmatrix}1&1\\-1&0\end{pmatrix}.
\]
Assim, a ordem da palavra de twists é essencial.

### 15.3. Consequência: ação de palavras

Para uma palavra
\[
\rho=\tau_{i_m}^{\epsilon_m}\cdots\tau_{i_1}^{\epsilon_1},
\qquad i_j\in\{12,23\},\quad \epsilon_j\in\{\pm1\},
\]
a matriz correspondente, com vetores-coluna e composição da direita para a esquerda, é
\[
M(\rho)=M_{i_m}^{\epsilon_m}\cdots M_{i_1}^{\epsilon_1}.
\]
A ação sobre uma inclinação racional pode ser lida do vetor primitivo transformado. Essa é uma representação matricial explícita dos dois geradores usados na Proposição 8.3.

### 15.4. Limite da conclusão

O cálculo estabelece a ação linear dos dois twists no recobrimento toroidal, sob a convenção de orientação declarada. Não estabelece ainda:
- uma palavra canônica de twists para cada racional \(p/q\);
- uma correspondência automática entre cada palavra matricial e um diagrama específico de tangle;
- a reconstrução dos rótulos \(D,S,S^2\), das direções e das graduações do complexo.

A fonte sustenta que \(\tau_{12}\) e \(\tau_{23}\) geram o grupo de classes de mapeamento do quatro-punctured sphere que fixa o puncture especial (p. 78). As matrizes acima fornecem a ação desses geradores no recobrimento, mas a tradução algébrica completa para o quiver continua sendo uma etapa separada.

**Classificação:** \(M_{12}\) é explícita na fonte; \(M_{23}\) é uma dedução geométrica por conjugação orientada, compatível com a afirmação da fonte de que o mesmo argumento se aplica a \(\tau_{23}\). As fórmulas de inclinação e os produtos matriciais são consequências algébricas verificáveis. A obtenção de palavras canônicas e dos complexos quiver permanece em aberto.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Immersed Curves in Khovanov Homology*, seção 8.2, Proposição 8.3 e prova, especialmente Figura 49 e pp. 77–78. https://arxiv.org/pdf/1910.14584.


## 16. Algoritmo euclidiano para obter uma palavra de twists a partir de uma inclinação

Com as matrizes da seção 15, podemos resolver uma parte precisa do problema inverso: dado um vetor primitivo \((q,p)\in\mathbb Z^2\), construir uma palavra nos geradores \(\tau_{12}^{\pm1},\tau_{23}^{\pm1}\) cuja ação leve o vetor horizontal \(e_x=(1,0)\) a \((q,p)\).

Usaremos
\[
U=M_{12}=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
L=M_{23}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]
Suas potências atuam por
\[
U^k(q,p)=(q+kp,p),\qquad
L^k(q,p)=(q,p-kq).
\]

### 16.1. Redução euclidiana

Como \(\gcd(q,p)=1\), o algoritmo de Euclides reduz \((q,p)\) a um dos vetores \((\pm1,0)\) ou \((0,\pm1)\). Em cada etapa:
- se \(|q|\ge |p|>0\), escolha \(k=-\operatorname{trunc}(q/p)\), onde \(\operatorname{trunc}\) é o quociente inteiro truncado em direção a zero, e aplique \(U^k\);
- se \(|p|>|q|>0\), escolha \(k=\operatorname{trunc}(p/q)\) e aplique \(L^k\).

Cada operação preserva o máximo divisor comum e reduz estritamente o valor absoluto da coordenada maior, salvo a convenção de empate que pode ser fixada pelo resto euclidiano usual. O processo termina porque os valores absolutos são inteiros não negativos e o algoritmo de Euclides termina.

Se o resultado for \((0,1)\), aplique \(U\) e depois \(L\): \((0,1)\mapsto(1,1)\mapsto(1,0)\). Se for \((0,-1)\), aplique \(U^{-1}\) e depois \(L^{-1}\): \((0,-1)\mapsto(1,-1)\mapsto(1,0)\). Se o resultado for \((-1,0)\), a curva não orientada já coincide com a classe de \((1,0)\); para uma igualdade vetorial exata, aplique \(-I=(ULU)^2\). A troca de sinal global não altera a curva não orientada. Para uma palavra em \(SL(2,\mathbb Z)\) exata, e não apenas em \(PSL(2,\mathbb Z)\), usa-se \(-I=(ULU)^2\) quando necessário.

Invertendo a sequência de operações obtém-se uma palavra que leva \(e_x\) ao vetor original. A escolha do resto e a regra de empate tornam o algoritmo determinístico.

### 16.2. Exemplo completo: inclinação \(3/5\)

O vetor primitivo correspondente à inclinação \(p/q=3/5\) é \((5,3)\). A redução é:
\[
(5,3)\xrightarrow{U^{-1}}(2,3)
\xrightarrow{L}(2,1)
\xrightarrow{U^{-1}}(1,1)
\xrightarrow{L}(1,0).
\]
Invertendo as operações, obtemos
\[
(1,0)\xrightarrow{L^{-1}}(1,1)
\xrightarrow{U}(2,1)
\xrightarrow{L^{-1}}(2,3)
\xrightarrow{U}(5,3).
\]
Portanto, com composição de mapas da direita para a esquerda, uma palavra que produz a inclinação \(3/5\) a partir da direção horizontal é
\[
\boxed{\rho=\tau_{12}\tau_{23}^{-1}\tau_{12}\tau_{23}^{-1}}.
\]
A matriz total é
\[
M(\rho)=U L^{-1}U L^{-1}
=\begin{pmatrix}5&3\\3&2\end{pmatrix},
\]
e, de fato,
\[
M(\rho)\binom10=\binom53.
\]
A segunda coluna depende da escolha do elemento que completa a primeira coluna a uma matriz unimodular; a inclinação só determina a primeira coluna até sinal e não determina a matriz inteira.

### 16.3. Não unicidade e estabilizador

Uma inclinação racional determina uma classe de vetores primitivos \(\pm(q,p)\), não uma matriz única de \(SL(2,\mathbb Z)\). Se \(A e_x=(q,p)\), então \(A U^n e_x=Ae_x\) para todo \(n\in\mathbb Z\), pois \(U^n e_x=e_x\). Logo, infinitas matrizes e palavras podem produzir a mesma curva não orientada. O algoritmo acima escolhe um representante por convenção; não prova unicidade topológica da palavra.

### 16.4. Limite topológico e algébrico

O resultado dá um procedimento efetivo para produzir uma palavra de twists que leva a curva horizontal de referência a uma curva de inclinação \(p/q\) no toro, dentro da ação matricial estabelecida. Para interpretar essa palavra como um tangle específico, ainda é necessário:
1. fixar a identificação entre a curva de referência e o tangle trivial escolhido;
2. conferir a convenção de empurrar a curva para a fronteira e a orientação dos twists;
3. aplicar geometricamente cada twist ao arco no pillowcase, mantendo a posição transversal;
4. intersectar a curva resultante com os dois arcos de parametrização;
5. retrair os subarcos ao quiver e calcular rótulos, direções e graduações.

Assim, o algoritmo euclidiano não substitui a construção geométrica dos complexos. Ele resolve a etapa aritmética de encontrar uma palavra matricial, não a etapa de retração ao quiver.

**Classificação:** algoritmo de redução e reconstrução de uma palavra matricial — dedução própria elementar a partir das matrizes \(U,L\); exemplo \(3/5\) — cálculo verificado; unicidade da palavra — falsa sem normalização, devido ao estabilizador; correspondência completa palavra–tangle–complexo — pendente.

Fonte de contexto para a ação dos geradores: KWZ, seção 8.2, pp. 77–78, em particular a identificação da ação de \(\tau_{12}\) com a matriz \(U\) e a afirmação de que o mesmo argumento vale para \(\tau_{23}\): https://arxiv.org/pdf/1910.14584.


## 17. Bateria de testes: inclinações racionais e palavras de twists

Aplicamos a redução euclidiana da seção 16 a cinco vetores primitivos. Para tornar o procedimento reprodutível, usamos sempre o quociente truncado em direção a zero: quando \(|q|\ge|p|>0\), aplicar \(U^{-\operatorname{trunc}(q/p)}\); quando \(|p|>|q|>0\), aplicar \(L^{\operatorname{trunc}(p/q)}\). A sequência é encerrada no vetor horizontal unitário; se aparecer o vetor vertical unitário, usa-se a conversão explicitada na seção 16.

Na tabela, a palavra \(\rho\) é escrita com a convenção de composição da direita para a esquerda: o fator mais à direita atua primeiro. \(U=\tau_{12}\) e \(L=\tau_{23}\).

| Inclinação \(p/q\) | Vetor alvo \((q,p)\) | Palavra produzida \(\rho\) | Palavra de tipos | \(N=|p|+|q|-2\) |
|---|---:|---|---:|
| \(1/2\) | \((2,1)\) | \(U L^{-1}\) | \(\bullet\) | 1 |
| \(2/3\) | \((3,2)\) | \(U L^{-2}\) | \(\bullet\circ\bullet\) | 3 |
| \(3/5\) | \((5,3)\) | \(U L^{-1} U L^{-1}\) | \(\bullet\circ\bullet\bullet\circ\bullet\) | 6 |
| \(2/5\) | \((5,2)\) | \(U^2 L^{-2}\) | \(\bullet\bullet\circ\bullet\bullet\) | 5 |
| \(5/8\) | \((8,5)\) | \(U L^{-1} U L^{-2}\) | \(\bullet\circ\bullet\bullet\circ\bullet\circ\bullet\bullet\circ\bullet\) | 11 |

As matrizes totais e suas primeiras colunas são:
\[
\begin{array}{c|c}
p/q & M(\rho)\\ \hline
1/2 & \begin{pmatrix}2&1\\1&1\end{pmatrix}\\[2mm]
2/3 & \begin{pmatrix}3&1\\2&1\end{pmatrix}\\[2mm]
3/5 & \begin{pmatrix}5&3\\3&2\end{pmatrix}\\[2mm]
2/5 & \begin{pmatrix}5&2\\2&1\end{pmatrix}\\[2mm]
5/8 & \begin{pmatrix}8&3\\5&2\end{pmatrix}
\end{array}
\]
Em cada linha, \(M(\rho)(1,0)^T=(q,p)^T\), e cada matriz tem determinante 1. Isso verifica aritmeticamente a palavra produzida e a inclinação pretendida.

### 17.1. Comparação com a contagem geométrica

A fórmula já deduzida a partir da Definition 6.5,
\[
N(p,q)=|p|+|q|-2 \quad (pq\ne0),
\]
fornece, respectivamente, \(1,3,6,5,11\) interseções interiores. A bateria confirma a consistência entre os vetores primitivos gerados pelas palavras e a contagem aritmética esperada.

A contagem, porém, não determina sozinha a ordem dos tipos. Para isso é necessário ordenar os parâmetros de cruzamento com as retas verticais e horizontais inteiras, como na seção 9. Por exemplo, para \(p/q=3/5\), a palavra de tipos é \(\bullet\circ\bullet\bullet\circ\bullet\), com seis símbolos.

### 17.2. O que a bateria efetivamente testa

**Verificado por cálculo exato:**
- os cinco vetores são primitivos;
- as palavras apresentadas produzem exatamente os vetores-alvo;
- as matrizes têm determinante 1;
- os valores de \(N(p,q)\) coincidem com a contagem de interseções interiores da curva racional no recobrimento.

**Ainda não testado por esta bateria:**
- se a palavra de twists escolhida reproduz o mesmo representante geométrico da curva \(a_{p/q}\) da Definition 6.5, e não apenas sua classe de inclinação;
- se a ação no pillowcase preserva a convenção de puncture especial e de parametrização usada na construção do complexo;
- os rótulos \(D,S,S^2\), as direções das setas e as graduações do complexo;
- equivalência entre o complexo reconstruído e os exemplos publicados.

A distinção é essencial: a primeira coluna da matriz fixa a classe de homologia da curva levantada, mas não registra, por si só, toda a posição da curva no pillowcase nem os dados algébricos do complexo.

**Classificação:** bateria aritmética e matricial verificada; correspondência geométrica completa e reconstrução do quiver ainda abertas.


## 18. Decomposição geométrica explícita do caso \(3/5\)

**Correção de coordenadas:** a versão inicial desta seção usou o segmento de \((0,0)\) a \((5,3)\). Na convenção de paridade adotada neste diário, \((0,0)\) é o puncture especial. Esse segmento, portanto, não representa a curva não compacta com os dois extremos não especiais exigida pela Definition 6.5. A contagem de interseções e a palavra de tipos estavam corretas, mas o representante afim precisava ser transladado para outra classe de paridade.

Escolhemos agora
\[
\lambda(t)=(1+5t,3t),\qquad 0\le t\le1.
\]
Os extremos são \((1,0)\) e \((6,3)\), com classes de paridade \((1,0)\) e \((0,1)\), ambas não especiais. O vetor diretor continua sendo \((5,3)\), logo a inclinação é \(3/5\).

As interseções com retas verticais inteiras interiores, do tipo \(\bullet\), ocorrem em \(t=k/5\), \(k=1,2,3,4\). As interseções com retas horizontais inteiras interiores, do tipo \(\circ\), ocorrem em \(t=\ell/3\), \(\ell=1,2\). A ordem dos seis eventos permanece
\[
\frac15<\frac13<\frac25<\frac35<\frac23<\frac45,
\]
e a sequência dos geradores é
\[
\bullet,\circ,\bullet,\bullet,\circ,\bullet.
\]
As posições corrigidas no recobrimento são:
\[
\begin{array}{c|c|c}
t&\lambda(t)&\text{tipo}\\\hline
0&(1,0)&\text{extremo não especial}\\
1/5&(2,3/5)&\bullet\\
1/3&(8/3,1)&\circ\\
2/5&(3,6/5)&\bullet\\
3/5&(4,9/5)&\bullet\\
2/3&(13/3,2)&\circ\\
4/5&(5,12/5)&\bullet\\
1&(6,3)&\text{extremo não especial}
\end{array}
\]

### 18.1. Os sete subarcos

Os seis geradores dividem a curva em sete subarcos consecutivos:
\[
\begin{array}{c|c|c|c}
\text{subarco}&\text{intervalo de }t&\text{inicial}&\text{final}\\\hline
\alpha_0 &[0,1/5]&P_0&\bullet_1\\
\alpha_1 &[1/5,1/3]&\bullet_1&\circ_2\\
\alpha_2 &[1/3,2/5]&\circ_2&\bullet_3\\
\alpha_3 &[2/5,3/5]&\bullet_3&\bullet_4\\
\alpha_4 &[3/5,2/3]&\bullet_4&\circ_5\\
\alpha_5 &[2/3,4/5]&\circ_5&\bullet_6\\
\alpha_6 &[4/5,1]&\bullet_6&P_7
\end{array}
\]
Aqui \(P_0=(1,0)\) e \(P_7=(6,3)\). Cada subarco é um trecho reto e não encontra as retas da parametrização no seu interior.

### 18.2. Limite da leitura combinatória

A tabela determina seis geradores, sua ordem, os tipos e os sete subarcos orientados. Ela **não** determina, sem a identificação explícita do quiver embutido no mesmo modelo de recobrimento, qual caminho no quiver é homotópico a cada \(\alpha_i\). Portanto, não atribuímos ainda rótulos \(D,S,S^2\) nem direções algébricas às sete setas.

Os autores explicam que os pontos de interseção fornecem os geradores e que cada segmento da curva é retraído ao quiver; o caminho resultante determina a potência de \(S\) ou \(D\) que compõe o diferencial. A Figura 2(b) ilustra esse mecanismo em outro exemplo, com quatro geradores e três setas rotuladas \(S,D,S^2\). Não a usamos como se fosse a figura do caso \(3/5\).

### 18.3. Próximo obstáculo técnico

Para avançar dos subarcos aos diferenciais, precisamos construir um modelo combinatório comum para:
1. o recobrimento \(\mathbb R^2\to T^2\to S^2_{4,*}\);
2. as cópias levantadas do quiver embutido e dos dois arcos de parametrização;
3. a ação da involução hiperlíptica;
4. os caminhos no quiver homotópicos aos segmentos \(\alpha_i\), com extremos fixos.

Até que isso seja feito, qualquer sequência proposta de rótulos seria conjectural. As Figuras 1 e 2 de KWZ, pp. 2–3, fornecem a retração abstrata e exemplos locais, mas não uma tabela de coordenadas do quiver levantado para esta curva.

**Classificação:** representante com extremos não especiais — corrigido; decomposição em seis interseções e sete subarcos — cálculo geométrico exato; identificação dos caminhos no quiver — pendente; rótulos dos diferenciais — não atribuídos.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Immersed Curves in Khovanov Homology*, Definition 1.4, Figuras 1–2 e explicação subsequente, pp. 2–3. https://arxiv.org/pdf/1910.14584.


## 19. Estrutura do recobrimento: classes de paridade e limite da Figura 1

Na convenção coordenada deste diário, o toro original é \(\mathbb R^2/\mathbb Z^2\), e os quatro pontos de ramificação são os quatro pontos de 2-torção. Para representar esses pontos por uma rede inteira, usamos coordenadas duplicadas \(X=2x,\ Y=2y\). Nessa escala, o toro é \(\mathbb R^2/(2\mathbb Z)^2\), a pré-imagem dos pontos de ramificação é \(\mathbb Z^2\), e as quatro classes de punctures são determinadas por
\[
(X,Y)\pmod2\in\{(0,0),(1,0),(0,1),(1,1)\}.
\]
A classe \((0,0)\) é o puncture especial na convenção adotada. A involução hiperlíptica é \((X,Y)\mapsto(-X,-Y)\).

Para o representante corrigido do caso \(3/5\), os extremos são
\[
(1,0)\equiv(1,0)\pmod2,\qquad
(6,3)\equiv(0,1)\pmod2.
\]
Ambos são não especiais e distintos. Como \(\gcd(5,3)=1\), o segmento não contém ponto inteiro em seu interior: se \((1+5t,3t)\in\mathbb Z^2\), então \(5t,3t\in\mathbb Z\), e a coprimalidade força \(t\in\mathbb Z\); não há tal valor em \(0<t<1\). Portanto, não há puncture intermediário sobre o segmento.

Os seis encontros com retas inteiras verticais e horizontais são encontros com os arcos levantados da parametrização em pontos que não são punctures. A palavra de tipos \(\bullet\circ\bullet\bullet\circ\bullet\) permanece consistente.

### 19.1. O dado que a figura não fornece

A Figura 1 de KWZ mostra simultaneamente o puncture especial, os dois arcos cinzentos de parametrização e o quiver embutido. O texto afirma que a superfície se retrai por deformação nesse quiver. A Figura 2 mostra como uma curva atravessa a parametrização e como seus segmentos são interpretados após a retração.

A Figura 1 fixa topologicamente o embedding do quiver e a retração, mas não fornece uma parametrização coordenada do grafo no recobrimento \(\mathbb R^2\), nem uma lista de suas cópias por transformações de deck. Não é legítimo desenhar uma malha periódica para o quiver a partir apenas da posição esquemática dos elementos na figura e usá-la para declarar os caminhos dos sete subarcos.

A construção correta precisa de uma das seguintes entradas equivalentes:
- um modelo explícito do embedding celular do quiver na esfera, com os dois arcos de parametrização e a identificação dos punctures;
- ou uma descrição combinatória do grafo e das regiões complementares, suficiente para reconstruir seu levantamento e a retração.

Com essa entrada, cada segmento \(\alpha_i\) poderá ser comparado com os caminhos do grafo levantado, mantendo os extremos fixos e a classe de homotopia relativa à parametrização. Só então os rótulos \(D,S,S^2\) e as direções das setas estarão determinados.

**Classificação:** classes de paridade dos extremos corrigidos e ausência de punctures interiores — verificação aritmética exata; embedding topológico do quiver — publicado na Figura 1; levantamento coordenado do quiver e retração dos sete subarcos — ainda não construídos.

Fontes: Kotelskiy–Watson–Zibrowius, *Immersed Curves in Khovanov Homology*, Definition 1.4, Figura 1 e texto associado, p. 2; Figura 2 e explicação da retração, pp. 3–4. https://arxiv.org/pdf/1910.14584.


## 20. Leitura topológica da Figura 1 de KWZ e reformulação do próximo passo

A inspeção visual da página impressa 2 do artigo KWZ (PDF, página de índice 1) permite precisar uma afirmação da seção 19. A Figura 1 não é apenas uma indicação abstrata de que existe um embedding: ela desenha a esfera \(S^2_{4,*}\), o puncture especial, os três punctures restantes, os dois arcos cinzentos de parametrização e o quiver embutido, com os rótulos \(S\) e \(D\). O texto imediatamente associado afirma que a superfície se retrai por deformação sobre esse quiver e que os acordes de fronteira no puncture especial são rotulados conforme essa retração.

A descrição textual é explícita: os dois arcos cinzentos separam os três punctures não especiais; o quiver é o da álgebra do Teorema 1.1; os acordes no puncture especial recebem rótulos \(S\) e \(D\) de acordo com a retração. Mais adiante, os autores afirmam que cada segmento da curva, sob a retração, é enviado a um caminho no quiver, e esse caminho determina uma potência de \(S\) ou \(D\) que define a componente correspondente do diferencial.

### 20.1. O que a Figura 1 efetivamente fixa

A figura e o texto fixam topologicamente:
- a superfície de trabalho \(S^2_{4,*}\) e a distinção do puncture especial;
- a posição relativa dos três punctures não especiais;
- os dois arcos de parametrização que os separam;
- o embedding do quiver na superfície;
- a retração por deformação que converte segmentos de curvas em caminhos no quiver;
- a convenção de rótulos \(S,D\) para os acordes no puncture especial.

Portanto, seria impreciso dizer que os autores não fornecem o embedding topológico ou a regra de retração. Eles fornecem ambos por meio da figura e da descrição textual.

### 20.2. O que ainda precisa ser construído para o caso \(3/5\)

A figura é esquemática e não fornece uma parametrização coordenada do embedding no toro duplo ou no plano. Para aplicar a retração à curva racional escolhida, ainda precisamos de uma identificação explícita entre:
1. o modelo do pillowcase em que a curva de inclinação \(3/5\) foi representada;
2. a esfera desenhada na Figura 1, preservando o puncture especial e os três punctures restantes;
3. os dois arcos de parametrização e o embedding do quiver;
4. a retração, ou uma descrição combinatória equivalente por palavras de arestas e regiões.

O problema não é mais a inexistência de um embedding na fonte: é construir uma equivalência concreta entre o modelo geométrico da curva e o modelo topológico da Figura 1. Uma vez escolhida essa equivalência, os sete subarcos da seção 18 podem ser retraídos e seus caminhos comparados com os geradores do quiver.

### 20.3. Estratégia de reconstrução revisada

O próximo cálculo deve ser feito em duas etapas, sem misturar dados geométricos e convenções algébricas:

**Etapa A — modelo topológico.** Transcrever a Figura 1 como um grafo embutido com vértices, arestas orientadas, rótulos e regiões complementares; registrar também os dois arcos de parametrização e os punctures. A transcrição deve ser conferida visualmente com a figura original.

**Etapa B — transporte da curva.** Construir uma homeomorfia (ou isotopia explicitada) entre o pillowcase escolhido e a esfera da Figura 1, levando punctures e arcos de parametrização aos correspondentes. Só então calcular, para cada subarco \(\alpha_i\), o caminho no grafo e a palavra em \(D,S\).

Não se deve substituir a Etapa B pela matriz \(SL(2,\mathbb Z)\): a matriz registra a ação na homologia do toro, mas não codifica sozinha a posição isotópica da curva em relação ao quiver embutido.

**Classificação:** embedding topológico e regra de retração — dados publicados e confirmados na Figura 1 e no texto de KWZ; transcrição combinatória completa da figura — pendente; identificação entre o pillowcase da inclinação \(3/5\) e a parametrização de KWZ — pendente; caminhos e rótulos dos sete subarcos — ainda não calculados.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Immersed Curves in Khovanov Homology*, p. 2, Figura 1 e texto associado; pp. 3–4, explicação da retração e leitura do diferencial. https://arxiv.org/pdf/1910.14584.


## 21. Correção do modelo de recobrimento: puncture especial como quadrados marcados

Uma fonte posterior dos próprios autores fornece uma descrição mais precisa do modelo de recobrimento para a parametrização de \(\widetilde{\mathrm{Kh}}\) e \(\widetilde{\mathrm{BN}}\): Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, seção 5.3 e seção 6.1, especialmente p. 30 (versão arXiv:2105.06308v3) e Figura 13d.

O texto afirma explicitamente que o espaço de cobertura é \(\mathbb R^2\setminus\mathbb Z^2\), mas que, nessa representação:
- os punctures não especiais são representados por pontos marcados;
- o puncture especial é representado por quadrados marcados;
- os dois arcos de parametrização terminam nos vértices desses quadrados (Figura 13d).

Essa descrição corrige uma identificação usada nas seções 18–20 do diário: não se deve identificar o puncture especial com uma classe de paridade de pontos da rede inteira. A rede de pontos marcados representa os levantamentos dos punctures não especiais; o especial é codificado pela marcação de quadrados. Assim, a atribuição anterior “classe (0,0) = puncture especial” fica suspensa e deve ser retirada de qualquer cálculo futuro que dependa da identificação geométrica dos punctures.

### 21.1. O que permanece válido no representante de inclinação \(3/5\)

A curva afim escolhida
\[
\lambda(t)=(1+5t,3t),\qquad 0\le t\le1,
\]
tem extremos nos pontos inteiros \((1,0)\) e \((6,3)\), distintos. Na convenção da seção 6.1 de *Thin Links and Conway Spheres*, pontos inteiros são os marcadores dos punctures não especiais. Portanto, a escolha dos extremos é compatível com a exigência de ligar dois punctures não especiais.

Além disso, a prova aritmética de que não há ponto inteiro no interior continua válida: se \(1+5t\) e \(3t\) são inteiros, então \(5t\) e \(3t\) são inteiros; como \(\gcd(5,3)=1\), segue que \(t\in\mathbb Z\), impossível para \(0<t<1\). A sequência de cruzamentos com as linhas inteiras e a palavra de tipos \(\bullet\circ\bullet\bullet\circ\bullet\) também não muda.

O que não permanece certificado é a interpretação anterior dos quatro tipos de puncture por paridade, nem a afirmação de que o especial corresponde ao ponto inteiro de classe \((0,0)\). A tradução entre o toro duplo usado nas seções anteriores e a convenção de quadrados marcados de KWZ precisa ser refeita com um mapa explícito.

### 21.2. Consequência metodológica

A Figura 13d de *Thin Links and Conway Spheres* deve agora ser usada como referência principal para levantar os arcos parametrizadores e distinguir punctures especiais e não especiais no plano. A Figura 1 de *Immersed Curves in Khovanov Homology* continua sendo a referência para o quiver e a retração. São diagramas com funções distintas; não se deve fundi-los sem construir a identificação entre suas parametrizações.

**Classificação:** distinção pontos marcados/quadrados marcados — afirmada explicitamente pelos autores; validade dos extremos inteiros de \(\lambda\) como não especiais — compatível com essa convenção; correspondência exata entre as coordenadas duplicadas anteriores e os quadrados marcados — pendente; caminhos de retração e rótulos dos sete diferenciais — pendentes.

Fonte: A. Kotelskiy, L. Watson e C. Zibrowius, *Thin Links and Conway Spheres*, arXiv:2105.06308v3, seção 5.3, linhas relativas à cobertura \(\mathbb R^2\setminus\mathbb Z^2\), e seção 6.1, p. 30, especialmente a descrição da Figura 13d. https://arxiv.org/abs/2105.06308.


## 22. Regra local de retração e rótulo dos diferenciais: leitura da Figura 16

A seção 6.1 de *Thin Links and Conway Spheres* fornece uma regra operacional explícita para ler componentes do diferencial a partir de segmentos de curvas no recobrimento. A Figura 16(a) mostra segmentos básicos \(\widetilde\psi_i\) contidos em uma única face do tipo \(S\); para faces do tipo \(D\), somente os segmentos com índice \(i\) par são relevantes.

Se
\[
\partial\widetilde\psi_i=\widetilde x'_i-\widetilde x_i,
\]
há um domínio de conexão único \(\varphi_i\) de \(\widetilde x_i\) a \(\widetilde x'_i\) que evita o puncture da face. O número de cantos convexos desse domínio é \(i+2\), portanto sua medida de Euler é
\[
e(\varphi_i)=\frac12-\frac i4.
\]
A componente do diferencial correspondente ao segmento é rotulada por
\[
a_i=
\begin{cases}
S^i,&\text{se a face é do tipo }S,\\
D^{i/2},&\text{se a face é do tipo }D.
\end{cases}
\]
Assim, \(\delta(a_i)=-i/2\), e a convenção de graduação usada nessa seção dá
\[
\delta(x'_i)-\delta(x_i)
=-1-\delta(a_i)
=-1+\frac i2
=-2e(\varphi_i).
\]

A Figura 16(b) fornece a regra para pareamentos de duas curvas: o diferencial associado a um ponto de interseção é lido escolhendo os geradores nas duas curvas conectados por um caminho que vira à direita no ponto de interseção. A retração desse caminho à fronteira da face determina o rótulo \(S^i\) ou \(D^{i/2}\), sendo \(i\) o número de cantos. O domínio correspondente tem \(i+3\) cantos convexos e multiplicidade \(+1\), logo
\[
e(\varphi)=\frac{1-i}{4}.
\]

### 22.1. Convenção de orientação

A seção 6.1 fixa o campo normal das superfícies pela regra da mão direita apontando para fora da página. A fronteira de uma região de multiplicidade \(1\) no plano é, portanto, orientada no sentido anti-horário. Os autores observam que isso é oposto à convenção usada na seção 4 do mesmo artigo e produz sinais diferentes. Não se deve transportar fórmulas de orientação da seção 4 para a seção 6 sem converter a convenção.

### 22.2. O que a Figura 16 permite e o que ainda não permite

A Figura 16 e sua prova fornecem:
- unicidade do domínio de conexão que evita o puncture da face para os segmentos básicos;
- contagem de cantos convexos;
- fórmula da medida de Euler;
- correspondência entre tipo de face e potência de \(S\) ou \(D\);
- regra de escolha do caminho que vira à direita para ler um diferencial.

Ainda não fornecem, por si sós, a lista dos sete caminhos da curva \(3/5\). Para isso, precisamos localizar cada subarco na decomposição em faces do modelo da Figura 13(d), respeitando a parametrização e a posição dos punctures quadrados. A contagem de cruzamentos da seção 18 não basta para essa localização.

### 22.3. Aplicação planejada à curva \(3/5\)

Para cada subarco \(\alpha_j\) da seção 18, o cálculo futuro deverá registrar, nesta ordem:
1. face atravessada e tipo \(S\) ou \(D\);
2. levantamento e extremidades dos geradores;
3. caminho que vira à direita no encontro relevante;
4. retração do caminho à fronteira da face;
5. número \(i\) de cantos;
6. rótulo \(S^i\) ou \(D^{i/2}\);
7. verificação da graduação e das relações da álgebra \(\mathcal B\).

Nenhum rótulo foi atribuído aos sete subarcos nesta seção, pois a identificação geométrica entre a curva afim previamente escolhida e a decomposição em faces ainda não foi construída.

**Classificação:** regra local e fórmulas — publicadas e transcritas da demonstração de KWZ; aplicação à curva \(3/5\) — pendente; atribuição de rótulos individuais — não realizada.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Compositio Math. 160 (2024), pp. 1501–1502, Figura 16 e prova dos resultados 6.1–6.4. https://doi.org/10.1112/S0010437X24007152.


## 23. Auditoria visual da Figura 13(d): padrão de punctures e faces no recobrimento

A inspeção direta da Figura 13(d) da versão publicada de *Thin Links and Conway Spheres* (p. 1498) permite refinar a correção da seção 21. O desenho mostra o recobrimento \(\mathbb R^2\setminus\mathbb Z^2\) com dois tipos distintos de marcação da rede: pontos circulares para punctures não especiais e quadrados para levantamentos do puncture especial. As marcações alternam-se na rede; portanto, não é correto afirmar que todos os pontos de \(\mathbb Z^2\) representam punctures não especiais.

### 23.1. Padrão de paridade

Escolhendo a origem e os eixos de modo que a fileira inferior/esquerda da malha comece em um ponto circular e os quadrados apareçam nas interseções alternadas, a Figura 13(d) é compatível com:
- punctures especiais (quadrados): uma classe de paridade da rede, representável por \((1,1)\pmod 2\);
- punctures não especiais (pontos circulares): as outras três classes de paridade.

A identificação da classe especial depende da escolha da origem e da orientação dos eixos; o dado geométrico invariável é que os quadrados ocupam uma das quatro classes módulo \(2\), enquanto as outras três classes são pontos circulares. A convenção \((1,1)\) é uma normalização visual possível, não uma afirmação de que os autores fixaram coordenadas cartesianas absolutas na figura.

Isso corrige explicitamente a seção 21.1: a afirmação de que “pontos inteiros são os marcadores dos punctures não especiais” era forte demais. O correto é que os pontos inteiros da rede contêm os levantamentos dos quatro punctures, com uma classe marcada por quadrados e as outras três por pontos.

### 23.2. Verificação dos extremos da curva \(3/5\)

Na normalização acima, os extremos da curva
\[
\lambda(t)=(1+5t,3t)
\]
são \((1,0)\) e \((6,3)\). Suas classes são
\[
(1,0)\pmod2,\qquad(0,1)\pmod2,
\]
ambas classes circulares, portanto não especiais. A escolha dos extremos continua compatível com a definição de curva racional que liga punctures não especiais.

A prova de que não há puncture no interior permanece válida, agora de forma ainda mais forte: não há nenhum ponto da rede \(\mathbb Z^2\) no interior do segmento, independentemente de sua marcação como ponto ou quadrado. Com efeito, se \(1+5t\) e \(3t\) são inteiros, então \(5t,3t\in\mathbb Z\); como \(\gcd(5,3)=1\), \(t\in\mathbb Z\), impossível para \(0<t<1\).

A contagem dos cruzamentos com as linhas inteiras e a palavra de tipos \(\bullet\circ\bullet\bullet\circ\bullet\) não são alteradas por essa correção. Ainda assim, a identificação precisa de quais faixas cinzentas são faces \(S\) ou \(D\) e de como cada subarco passa entre elas não está determinada apenas pela paridade dos extremos.

### 23.3. Faces e parametrização

A Figura 13(d) sombreia duas faces não adjacentes e suas preimagens no recobrimento; as linhas pontilhadas representam a parametrização levantada. O artigo identifica essa figura como o levantamento de \(\widetilde{\operatorname{BN}}(P_{2,-3})\), não como um diagrama universal do quiver. Portanto:
- a malha e a alternância ponto/quadrado fornecem a localização dos punctures;
- as regiões cinzentas mostram as preimagens das duas faces não adjacentes da parametrização;
- as curvas azuis desenhadas são componentes do invariante daquele tangle específico;
- não se deve interpretar automaticamente a curva azul da figura como a curva \(3/5\) em estudo.

O próximo cálculo exige sobrepor a curva \(\lambda\) à parametrização levantada, identificando a face atravessada em cada intervalo e o tipo dessa face. Só depois será legítimo aplicar a regra da seção 22 para obter \(S^i\) ou \(D^{i/2}\).

**Classificação:** distinção ponto/quadrado e alternância da marcação — confirmadas visualmente na Figura 13(d) e pelo texto da p. 1501; normalização da classe especial como \((1,1)\pmod2\) — escolha de coordenadas para a leitura da figura; compatibilidade dos extremos de \(\lambda\) — verificada nessa normalização; sequência de faces e rótulos dos diferenciais — pendentes.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Compositio Math. 160 (2024), Figura 13(d), p. 1498; texto da seção 6.1, p. 1501. https://doi.org/10.1112/S0010437X24007152.


## 24. Transporte afim explícito da curva \(3/5\) por uma classe de mapeamento

A seção 5.3 de *Thin Links and Conway Spheres* afirma que, para \(p/q\in\mathbb QP^1\), a curva racional de inclinação \(p/q\) é obtida da curva de inclinação zero pela ação de uma matriz
\[
M=\begin{pmatrix}q&r\\p&s\end{pmatrix},
\qquad qs-pr=1,
\]
vista como classe em \(\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z)\). A transformação fixa o puncture especial e envia retas horizontais a retas de inclinação \(p/q\).

Para \(p/q=3/5\), a matriz escolhida anteriormente,
\[
M=\begin{pmatrix}5&3\\3&2\end{pmatrix},
\]
satisfaz \(\det M=10-9=1\) e
\[
M\binom10=\binom53.
\]
Logo, ela transporta a direção horizontal para a direção de nossa curva.

Há também uma identidade afim exata, útil para a parametrização adotada na seção 18. Considere o segmento horizontal de referência
\[
\lambda_0(t)=(t,1),\qquad 0\le t\le1.
\]
Então
\[
M\lambda_0(t)
=\begin{pmatrix}5&3\\3&2\end{pmatrix}
\binom{t}{1}
=\binom{5t+3}{3t+2},
\]
e, portanto,
\[
M\lambda_0(t)-\binom22
=\binom{1+5t}{3t}
=\lambda(t).
\]
A translação por \((-2,-2)\) é um elemento da rede de períodos \(2\mathbb Z^2\) no modelo de coordenadas duplicadas do toro. Assim, a curva da seção 18 é a imagem da curva horizontal de referência pela classe \(M\), seguida de uma escolha de levantamento equivalente por translação de período.

### 24.1. Extremos e puncture especial

Fixamos nesta comparação a origem no puncture especial. As classes de punctures no recobrimento são lidas módulo \(2\), e a classe especial é \((0,0)\). Os extremos da curva de referência são
\[
(0,1),\quad(1,1),
\]
ambos não nulos módulo \(2\). Suas imagens por \(M\) são
\[
(3,2)\equiv(1,0),\qquad
(8,5)\equiv(0,1)\pmod2,
\]
também não especiais. A translação por \((-2,-2)\) não altera essas classes. Isso confirma, nesta convenção explicitamente centrada no puncture especial, que os extremos de \(\lambda\) são não especiais.

A identidade acima é uma verificação geométrica e algébrica do transporte da reta; não demonstra, por si só, que o segmento de referência escolhido é o representante canônico de \(r_1(0)\) nem determina a classe relativa exata sem comparar sua posição com os arcos parametrizadores.

### 24.2. O que a transformação resolve

A transformação fornece:
- uma matriz de determinante \(1\) que fixa o puncture especial;
- um transporte explícito da direção horizontal para a inclinação \(3/5\);
- uma identidade parametrizada exata entre o segmento de referência e \(\lambda\), a menos de período;
- preservação da distinção especial/não especial quando as classes são comparadas na mesma convenção.

Ela ainda não fornece:
- a identificação do segmento de referência com a curva racional canônica da definição usada pelos autores;
- a sequência de faces \(S\) e \(D\) que o segmento de referência atravessa;
- os caminhos retraídos no quiver e os sete rótulos diferenciais.

O próximo passo correto é localizar \(\lambda_0\) no diagrama de parametrização da esfera e verificar sua classe relativa aos três punctures não especiais. Depois, a ação de \(M\) transportará essa informação para \(\lambda\). Não se deve inferir os tipos das faces apenas a partir da inclinação ou da matriz.

**Classificação:** ação de \(SL(2,\mathbb Z)\) e transporte de inclinações — publicados em KWZ; identidade afim para a matriz escolhida — cálculo próprio verificado; identificação da curva-base com representante canônico e leitura das faces — pendentes.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, seção 5.3, especialmente a definição das curvas racionais e a ação de \(PSL(2,\mathbb Z)\), pp. 29–30. https://arxiv.org/abs/2105.06308.


## 25. Auditoria da Figura 14: correção da identificação da curva-base \(r_1(0)\)

A inspeção em alta resolução da Figura 14 (p. 1501) de *Thin Links and Conway Spheres* exige uma correção importante da seção 24.

A matriz
\[
M=\begin{pmatrix}5&3\\3&2\end{pmatrix}
\]
está corretamente associada à ação de uma classe de mapeamento que leva a direção horizontal à inclinação \(3/5\), pois \(\det M=1\) e \(M(1,0)^T=(5,3)^T\). Porém, a identidade afim calculada na seção 24,
\[
M(t,1)^T-(2,2)^T=(1+5t,3t)^T,
\]
é apenas uma identidade entre segmentos parametrizados no recobrimento. Ela não demonstra que o segmento \(\lambda_0(t)=(t,1)\) seja a curva-base \(r_1(0)\) definida pelos autores.

A Figura 14 distingue claramente:
- \(r_n(0)\), desenhada na fileira inferior das figuras (a)–(c);
- \(s_{2n}(0)\), desenhada na fileira superior;
- os respectivos levantamentos \(\widetilde r_n(0)\) e \(\widetilde s_{2n}(0)\), na figura (d).

Em particular, \(r_1(0)\) é uma curva fechada imersa na esfera, e seu levantamento é uma componente periódica no recobrimento. Não é o segmento finito que termina em dois punctures. A definição da seção 5.3 transporta a curva \(r_n(0)\) inteira pela ação da matriz, não um segmento arbitrário que apenas tenha a direção correta.

Há ainda uma distinção conceitual: a frase dos autores de que uma componente de \(\widetilde{\mathrm{Kh}}(T)\) pode ser isotopada para uma vizinhança arbitrariamente pequena de uma reta racional passando por punctures descreve a posição assintótica/linear da curva levantada. A curva propriamente dita evita os punctures e não é igual à reta nem ao segmento que a aproxima.

### 25.1. Consequências para o cálculo \(3/5\)

Permanecem válidos:
- a matriz \(M\), sua determinante e a ação sobre a direção \((1,0)\);
- a inclinação \(3/5\) da imagem;
- a identidade afim entre os dois segmentos parametrizados, como cálculo em coordenadas;
- a contagem de encontros da reta auxiliar com as linhas inteiras, desde que apresentada como cálculo auxiliar de uma reta, não como a cadeia de geradores de \(r_1(3/5)\).

Ficam suspensas:
- a identificação de \(\lambda_0\) com \(r_1(0)\);
- a identificação de \(\lambda\) com a curva racional canônica \(r_1(3/5)\);
- a interpretação dos seis encontros da reta auxiliar como geradores do complexo;
- a lista de sete subarcos como segmentos consecutivos da curva racional \(r_1(3/5)\).

A construção correta precisa começar com o levantamento periódico \(\widetilde r_1(0)\) mostrado na Figura 14(d), incluindo sua posição relativa aos punctures e às duas faixas parametrizadoras. Depois se aplica \(M\) ao levantamento inteiro e se isotopa a imagem, se necessário, para a forma linear da definição. Só então se identificam os cruzamentos efetivos com os arcos parametrizadores e se lê o diferencial.

### 25.2. Protocolo revisado

1. Transcrever a geometria periódica de \(\widetilde r_1(0)\) da Figura 14(d), sem substituir a curva por um segmento.
2. Fixar uma origem e uma base do recobrimento que identifiquem explicitamente a classe especial (quadrados) e as três classes não especiais (pontos).
3. Registrar as duas faixas parametrizadoras levantadas e suas fronteiras.
4. Aplicar \(M\) ao desenho periódico completo, não somente ao vetor diretor.
5. Calcular os cruzamentos da curva transformada com as linhas/arcos parametrizadores.
6. Para cada trecho entre geradores consecutivos, identificar a face e aplicar a regra local da Figura 16 para obter o rótulo.

**Classificação:** ação matricial sobre inclinações — publicada e verificada; identidade entre segmentos — cálculo auxiliar correto; identificação do segmento horizontal com \(r_1(0)\) — incorreta e retirada; cruzamentos e diferenciais da curva racional canônica — ainda não calculados.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, seção 5.3, pp. 1500–1501, Figura 14 e definição de \(r_n(p/q)\). https://doi.org/10.1112/S0010437X24007152.


## 26. Transcrição direta da Figura 14(d): levantamento correto de \(r_1(0)\)

A inspeção da página impressa 1501, em alta resolução, permite avançar além da descrição textual anterior. A Figura 14(d) mostra explicitamente dois padrões distintos:
- acima, \(\widetilde s_{2n}(0)\), com grupos de \(2n\) punctures alternando quadrados (especiais) e pontos (não especiais);
- abaixo, \(\widetilde r_n(0)\), com grupos de \(n\) punctures formados exclusivamente por pontos circulares (não especiais).

Para \(n=1\), a curva \(r_1(0)\) na esfera é desenhada na Figura 14(a) como uma curva imersa com um cruzamento próprio, envolvendo os dois punctures circulares. Seu levantamento não é um segmento horizontal arbitrário: é o padrão inferior da Figura 14(d), isto é, uma curva no recobrimento que passa em relação prescrita aos grupos de punctures não especiais. A figura representa o levantamento completo por um trecho fundamental entre grupos consecutivos; as cópias restantes são obtidas pelas transformações de deck.

A forma inferior da figura é particularmente importante: a curva levantada passa abaixo do primeiro grupo de \(n\) punctures e acima do grupo seguinte, conectando os dois blocos por um trecho quase horizontal. Para \(n=1\), isso determina o padrão de passagem relativo aos punctures, embora a figura não forneça coordenadas métricas nem uma parametrização analítica do traço.

### 26.1. Dados topológicos que podem ser transcritos com segurança

Para \(r_1(0)\):
1. A curva-base na esfera é compacta e imersa, com um cruzamento próprio (Figura 14(a)).
2. Ela envolve dois punctures não especiais, representados por círculos.
3. O levantamento ilustrado em 14(d) é organizado em blocos de punctures circulares; para \(n=1\), cada bloco fundamental contém um puncture.
4. O traço levantado evita os punctures e tem passagem relativa alternada aos blocos consecutivos: abaixo de um bloco e acima do seguinte.
5. O desenho superior de \(\widetilde s_{2n}(0)\), que contém punctures especiais e não especiais alternados, não deve ser usado para reconstruir \(r_1(0)\).

A Figura 14(d) não fornece, por si só, o comprimento exato dos trechos, coordenadas dos pontos de tangência, nem a identificação dos dois arcos parametrizadores como subconjuntos orientados do plano. Esses dados não serão inventados.

### 26.2. Consequência para o transporte por \(M\)

A ação
\[
M=\begin{pmatrix}5&3\\3&2\end{pmatrix}
\]
deve ser aplicada ao padrão inferior completo de \(\widetilde r_1(0)\), incluindo a relação do traço com os punctures e com as suas cópias por deck, e não a uma reta horizontal isolada. A imagem será uma curva periódica de direção assintótica \((5,3)\), isotópica à curva racional \(r_1(3/5)\).

Como \(M\in SL(2,\mathbb Z)\), preserva a rede \(\mathbb Z^2\) e induz uma bijeção das classes de punctures no quociente. A curva transportada continua evitando todos os punctures. A ação fixa o puncture especial como classe de mapeamento, conforme a seção 5.3.

### 26.3. O que ainda falta para contar geradores

A figura fixa o padrão topológico do levantamento de \(r_1(0)\), mas não mostra explicitamente, no mesmo painel, os dois arcos pontilhados da parametrização de \(\widetilde{\operatorname{Kh}}\). Para contar os geradores de \(r_1(3/5)\), é necessário sobrepor a parametrização da Figura 13(d) ao padrão inferior da Figura 14(d), com a mesma origem, orientação e convenção de quadrados. Sem essa sobreposição, não é legítimo converter a quantidade \(n=1\) de punctures por bloco em quantidade de interseções com os arcos.

**Classificação:** padrão de levantamento de \(r_n(0)\) — publicado e visualmente transcrito; descrição de \(r_1(0)\) como curva imersa com cruzamento próprio — publicada na Figura 14(a); ação de \(M\) sobre o padrão completo — consequência da definição 5.3; contagem de interseções com a parametrização — pendente.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Figura 14(a)–(d), p. 1501; texto da seção 5.3, pp. 1500–1501. https://doi.org/10.1112/S0010437X24007152.


## 27. Separação definitiva entre as Figuras 13 e 14; identificação canônica do caso \(3/5\)

A leitura conjunta do texto integral da seção 5.3 e das legendas das figuras exige explicitar uma distinção que não pode ser apagada na reconstrução:

- **Figura 13(c)–(d):** mostra a parametrização de \(S^2_{4,*}\) pelos dois arcos pontilhados e seu levantamento ao plano perfurado. A Figura 13(d) também apresenta as regiões sombreadas e os levantamentos das componentes dos invariantes de \(P_{2,-3}\).
- **Figura 14(a)–(d):** mostra as curvas-modelo \(r_n(0)\), \(s_{2n}(0)\) e seus levantamentos ao plano perfurado. Não é, por si só, o diagrama da parametrização pelos dois arcos.

Portanto, a sobreposição necessária para calcular geradores deve ser feita entre objetos de figuras diferentes, mas com uma identificação comum do recobrimento: o levantamento da curva \(r_1(0)\), vindo da Figura 14(d), deve ser colocado no mesmo modelo de cobertura em que os arcos parametrizadores da Figura 13(d) foram levantados. A origem, os eixos, a classe especial e a ação de deck precisam coincidir antes de contar interseções.

### 27.1. Identificação canônica do tangle racional

O Exemplo 5.12 do artigo afirma:
\[
\widetilde{\operatorname{Kh}}(Q_{p/q})=\mathbf r_1(p/q)
\]
para toda inclinação \(p/q\in\mathbb QP^1\).

Em particular:
\[
\widetilde{\operatorname{Kh}}(Q_{3/5})=\mathbf r_1(3/5).
\]

Isso identifica o objeto-alvo do nosso estudo sem depender da reta auxiliar construída anteriormente. O cálculo da matriz
\[
M=\begin{pmatrix}5&3\\3&2\end{pmatrix}
\]
continua sendo um representante de \(SL(2,\mathbb Z)\) com primeira coluna \((5,3)^T\), compatível com a inclinação \(3/5\). A matriz transporta a curva-modelo \(r_1(0)\) para \(r_1(3/5)\), conforme a construção da seção 5.3; não transforma uma reta auxiliar em curva canônica.

### 27.2. Plano de cálculo revisado

O cálculo de \(\widetilde{\operatorname{Kh}}(Q_{3/5})\) deve agora seguir esta ordem:

1. Fixar uma única identificação do recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), incluindo a rede de punctures e a classe especial.
2. Transcrever o levantamento periódico de \(r_1(0)\) da Figura 14(d).
3. Transcrever, na mesma normalização, os dois arcos parametrizadores levantados da Figura 13(d), distinguindo-os das curvas de \(P_{2,-3}\) desenhadas nessa figura.
4. Aplicar \(M\) à curva-modelo completa e, de modo compatível, transportar a parametrização ou manter a parametrização fixa e transformar a curva por isotopia equivalente.
5. Reduzir a posição por isotopia para obter interseções mínimas com os arcos parametrizadores.
6. Listar cada interseção como gerador, com tipo \(\bullet/\circ\) determinado pelo arco.
7. Entre geradores consecutivos, identificar a face e o caminho no quiver; só então aplicar a regra local da Figura 16 para obter \(S^i\) ou \(D^{i/2}\).

### 27.3. Correção de escopo da seção 26

A descrição dos blocos de punctures na seção 26 deve ser entendida estritamente como leitura do levantamento das curvas-modelo na Figura 14(d). Ela não identifica os arcos parametrizadores e não fornece, sozinha, uma contagem de geradores. A expressão “abaixo de um bloco e acima do seguinte” é uma descrição visual do padrão do levantamento, não uma parametrização analítica nem uma lista de cruzamentos com os arcos.

**Classificação:** distinção entre as Figuras 13 e 14 — confirmada pelo texto e legendas do artigo; identidade \(\widetilde{\operatorname{Kh}}(Q_{3/5})=\mathbf r_1(3/5)\) — resultado publicado (Exemplo 5.12); matriz para a inclinação \(3/5\) — cálculo matricial verificado; cadeia de geradores e diferenciais de \(Q_{3/5}\) — ainda pendente.

Fonte primária: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, seção 5.3, Figuras 13–14 e Exemplo 5.12, Compositio Mathematica 160 (2024), 1467–1524, DOI: 10.1112/S0010437X24007152.


## 28. Auditoria visual conjunta das Figuras 13(d)–(e) e 14(d)

A inspeção direta das páginas 1498–1501 permite fixar com mais precisão o que cada painel contém.

### 28.1. Figura 13: parametrização e invariantes do pretzel

A Figura 13(d) é o levantamento de \(\widetilde{\operatorname{BN}}(P_{2,-3})\), enquanto a Figura 13(e) é o levantamento de \(\widetilde{\operatorname{Kh}}(P_{2,-3})\). Em ambos, o plano perfurado contém a rede de punctures e os quadrados marcados que representam o puncture especial. As faixas cinzentas indicam as duas faces não adjacentes e suas preimagens, não são, elas próprias, os arcos parametrizadores.

O texto da seção 5.3 diz expressamente que a parametrização de \(S^2_{4,*}\) foi levantada ao plano e que as duas faces não adjacentes e suas preimagens estão sombreadas. A Figura 13(d) e a Figura 13(e) incluem ainda as curvas dos invariantes do pretzel. Portanto, para reconstruir apenas os arcos parametrizadores, não se pode tomar os contornos das faixas cinzentas nem as curvas azuis do pretzel como se fossem os arcos.

### 28.2. Figura 14: curva-modelo

A Figura 14(d) fornece o levantamento das curvas-modelo \(r_n(0)\) e \(s_{2n}(0)\). A legenda e o texto da seção 5.3 fixam:
- \(r_n(0)\): comprimento \(n\), levantamento inferior, com blocos de \(n\) punctures não especiais;
- \(s_{2n}(0)\): comprimento \(2n\), levantamento superior, com punctures especiais e não especiais;
- \(r_n(p/q)\) e \(s_{2n}(p/q)\): imagens dessas curvas pela classe de mapeamento representada por
\[
\begin{pmatrix}q&r\\p&s\end{pmatrix},
\qquad qs-pr=1.
\]

Para \(n=1\), a Figura 14(a) mostra \(r_1(0)\) envolvendo dois punctures não especiais; a Figura 14(d) é o padrão periódico do levantamento correspondente. A figura esquemática inferior desenha grupos de punctures e a passagem alternada do traço, mas não fornece coordenadas de cruzamentos com os arcos parametrizadores.

### 28.3. Identidade canônica e o que não se pode inferir

O Exemplo 5.12 estabelece, para todo \(p/q\in\mathbb QP^1\),
\[
\widetilde{\operatorname{Kh}}(Q_{p/q})=r_1(p/q).
\]
Logo, para o caso em estudo:
\[
\widetilde{\operatorname{Kh}}(Q_{3/5})=r_1(3/5).
\]

Isso identifica a curva que devemos sobrepor à parametrização, mas não fornece a cadeia de interseções. A Figura 13(e) é relativa a \(P_{2,-3}\), não a \(Q_{3/5}\), e não pode ser usada como se já exibisse a curva \(r_1(3/5)\).

### 28.4. Procedimento geométrico corrigido

1. Tomar a parametrização dos dois arcos na esfera conforme Figuras 13(b)–(c).
2. Levantá-los ao recobrimento, usando a rede de punctures, os quadrados especiais e as faixas sombreadas apenas como referência de posição.
3. Construir o levantamento de \(r_1(0)\) pela Figura 14(d), mantendo a periodicidade.
4. Aplicar a matriz \(\begin{pmatrix}5&3\\3&2\end{pmatrix}\) ao levantamento inteiro.
5. Contar as interseções efetivas da curva transformada com os levantamentos dos dois arcos.
6. Verificar que a isotopia usada para reduzir interseções não atravessa punctures e preserva a classe da curva.
7. Para cada trecho entre geradores, identificar face e domínio antes de atribuir rótulo algébrico.

**Classificação:** conteúdos das Figuras 13 e 14 — verificados diretamente; identidade para \(Q_{3/5}\) — teorema/exemplo publicado; contagem de geradores para \(Q_{3/5}\) — pendente; qualquer contagem baseada diretamente nas curvas azuis da Figura 13(e) — inadequada para este tangle.

Fontes primárias: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Figura 13, p. 1498; seção 5.3 e Figura 14, pp. 1500–1501; DOI 10.1112/S0010437X24007152.


## 29. Identificação visual da parametrização na Figura 13(c) e seu levantamento

A inspeção direta da página impressa 1498 (Figura 13) permite fixar a localização precisa da parametrização usada para \(\widetilde{\operatorname{Kh}}\):

- A Figura 13(a) mostra o tangle \(P_{2,-3}\) e a parametrização de \(\partial B^3\setminus\partial T\).
- A Figura 13(b) mostra \(\widetilde{\operatorname{BN}}(P_{2,-3})\).
- A Figura 13(c) mostra \(\widetilde{\operatorname{Kh}}(P_{2,-3})\) e os **dois arcos pontilhados** que parametrizam \(S^2_{4,*}\).
- A Figura 13(d) é o levantamento ao plano da parametrização e das curvas de \(\widetilde{\operatorname{BN}}(P_{2,-3})\).
- A Figura 13(e) é o levantamento de \(\widetilde{\operatorname{Kh}}(P_{2,-3})\).

O texto do Exemplo 5.4 confirma que a identificação de \(S^2_{4,*}\) com a fronteira perfurada é dada por dois arcos pontilhados como nas Figuras 13(b) e 13(c); a seção 5.2 especifica que, para a construção de \(\widetilde{\operatorname{Kh}}\), a parametrização é dada pelos dois arcos da Figura 13(c). Assim, para o nosso problema, a referência primária é a Figura 13(c), não as curvas azuis do pretzel.

### 29.1. Leitura do levantamento

Na Figura 13(d), as preimagens da parametrização aparecem no arranjo periódico horizontal/vertical do plano. Os quadrados com asterisco marcam o puncture especial; os círculos marcam os três tipos de punctures não especiais. O texto da seção 6.1 esclarece que os arcos terminam nos vértices dos quadrados que representam o puncture especial.

A figura combina três tipos de informação que devem ser separados na transcrição:
1. a rede de punctures (quadrados especiais e pontos não especiais);
2. as preimagens dos dois arcos parametrizadores (linhas pontilhadas associadas às faixas horizontais e verticais);
3. as duas faces não adjacentes sombreadas e suas preimagens.

Não se deve tomar a faixa cinzenta inteira como arco parametrizador: a faixa representa uma face sombreada; a parametrização é o conjunto de arcos pontilhados que a figura e o texto identificam. O levantamento é periódico e deve ser tratado como duas famílias de arcos, não como um único caminho finito.

### 29.2. Consequência para a reconstrução de \(r_1(3/5)\)

O cálculo deve agora usar, no mesmo plano:
- a curva periódica \(\widetilde r_1(0)\) da Figura 14(d);
- as duas famílias de arcos parametrizadores levantadas na Figura 13(d), identificadas pela convenção de término nos vértices dos quadrados;
- a ação da matriz \(M=\left[\begin{smallmatrix}5&3\\3&2\end{smallmatrix}\right]\) sobre a curva-modelo completa.

A Figura 13(d) contém também o levantamento de \(\widetilde{\operatorname{BN}}(P_{2,-3})\), que não é a curva-alvo. A Figura 13(e) contém \(\widetilde{\operatorname{Kh}}(P_{2,-3})\), também não sendo a curva-alvo \(r_1(3/5)\). Esses desenhos servem para conferir a parametrização e a rede, não para substituir \(r_1(3/5)\).

### 29.3. Limite atual e tarefa geométrica concreta

A imagem permite identificar topologicamente as duas famílias de arcos e a posição dos seus extremos nos vértices dos quadrados. Ainda não temos, a partir da figura impressa, uma lista numérica completa de coordenadas de cada arco nem a isotopia mínima da curva transformada em relação a essas famílias.

A tarefa seguinte é definir um modelo combinatório da rede:
- quadrados especiais centrados nos pontos da classe especial;
- pontos circulares nas demais classes;
- vértices de quadrados como extremos dos arcos;
- duas famílias periódicas de arcos, uma horizontal e outra vertical, com incidências determinadas pela Figura 13(d).

Depois, deve-se transcrever a passagem da curva de \(\widetilde r_1(0)\) pelos blocos da Figura 14(d), aplicar \(M\), e calcular as interseções com essas duas famílias. Só então os geradores poderão ser listados.

**Correção editorial da seção 28:** onde se lê que os arcos parametrizadores devem ser tomados genericamente das Figuras 13(b)–(d), leia-se que os arcos são mostrados em 13(c), e suas preimagens aparecem em 13(d). A Figura 13(e) é apenas a liftagem do invariante de Khovanov do pretzel.

**Classificação:** localização dos arcos na Figura 13(c) — confirmada; interpretação dos extremos nos vértices dos quadrados — confirmada pelo texto da seção 6.1; incidência combinatória completa e interseções com \(r_1(3/5)\) — pendentes.

Fontes primárias: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Exemplo 5.4 e Figura 13, p. 1498; seção 5.2, linhas sobre a parametrização de \(\widetilde{\operatorname{Kh}}\); seção 6.1, p. 1501; DOI 10.1112/S0010437X24007152.


## 30. Leitura combinatória direta das Figuras 13(d) e 14(d)

A inspeção em página inteira das imagens oficiais (p. 1498 e p. 1501) permite refinar a transcrição sem introduzir coordenadas que o artigo não fornece.

### 30.1. O que a Figura 13(d) realmente codifica

A Figura 13(d) contém simultaneamente:
- a rede periódica de punctures: quadrados marcados para o puncture especial e pontos circulares para os outros três;
- as preimagens dos dois arcos parametrizadores, desenhadas como traços pontilhados que terminam nos vértices dos quadrados;
- as duas faces não adjacentes e suas preimagens, sombreadas em cinza;
- a curva sólida de \(\widetilde{\operatorname{BN}}(P_{2,-3})\).

A Figura 13(e), por sua vez, contém a curva tracejada de \(\widetilde{\operatorname{Kh}}(P_{2,-3})\). Logo, não se deve confundir a curva sólida de Bar–Natan, a curva tracejada de Khovanov, os arcos pontilhados da parametrização e as faixas cinzentas das faces.

O texto da seção 6.1 fornece uma incidência inequívoca: os arcos parametrizadores terminam nos vértices dos quadrados. A figura mostra as suas preimagens em padrão periódico. Isso permite construir um grafo de incidência com vértices nos cantos dos quadrados e arestas correspondentes aos trechos dos arcos entre vértices consecutivos. Entretanto, a figura não fornece uma tabela de coordenadas ou uma parametrização algébrica dessas arestas; qualquer atribuição de coordenadas inteiras específicas seria uma escolha de modelo, não uma transcrição literal.

### 30.2. O que a Figura 14(d) acrescenta

A Figura 14(d) mostra explicitamente os levantamentos \(\widetilde s_{2n}(0)\) (fileira superior) e \(\widetilde r_n(0)\) (fileira inferior). Os colchetes indicam blocos de punctures:
- na fileira superior, blocos de \(2n\) punctures;
- na fileira inferior, blocos de \(n\) punctures.

O traço azul da fileira inferior passa por baixo de um bloco e por cima do bloco seguinte. Para \(n=1\), trata-se do padrão periódico de uma curva racional de comprimento 1. A figura é suficiente para fixar a classe topológica do levantamento, mas não as coordenadas métricas de suas curvas de transição.

### 30.3. Modelo combinatório mínimo que podemos afirmar

Podemos representar os dados por um grafo periódico \(G_{\mathrm{par}}\):
- vértices: os vértices dos quadrados especiais;
- arestas: os trechos dos dois arcos parametrizadores entre vértices consecutivos;
- marcas: pontos não especiais, que são evitados pelos arcos;
- regiões: as duas classes de faces não adjacentes, distinguidas pelas sombras da Figura 13(d).

A curva \(\widetilde r_1(0)\) é então uma curva periódica no mesmo plano perfurado, com posição relativa aos blocos de punctures indicada na Figura 14(d). A ação de \(M\) transporta essa curva, enquanto o grafo parametrizador pode ser mantido fixo para contar interseções, ou transportado simultaneamente se a mudança de coordenadas for aplicada a todo o diagrama.

Essa última escolha é apenas uma equivalência de cálculo: transformar a curva e manter o grafo fixo é equivalente a manter a curva e transformar o grafo pela inversa, desde que se use a mesma isotopia e a mesma identificação do recobrimento.

### 30.4. Limite e correção de método

Não há base suficiente, apenas pelas imagens esquemáticas, para declarar uma sequência numérica de cruzamentos de \(r_1(3/5)\) com os arcos, nem para fixar a ordem dos geradores. O próximo cálculo deve primeiro formalizar \(G_{\mathrm{par}}\) com uma coordenatização explicitamente escolhida e demonstrar que ela reproduz as incidências do desenho. Em seguida, uma representação combinatória da curva \(\widetilde r_1(0)\) deve ser transportada por \(M\), com verificação de que evita a rede de punctures e preserva o padrão de passagem.

**Classificação:** incidência dos arcos nos vértices dos quadrados — publicada e confirmada; padrão de blocos de \(\widetilde r_n(0)\) — publicado e confirmado; grafo periódico \(G_{\mathrm{par}}\) — formalização nossa, ainda sem coordenatização certificada; interseções, ordem dos geradores e rótulos do diferencial para \(Q_{3/5}\) — pendentes.

Fontes: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Figura 13 e texto da seção 6.1, p. 1498 e p. 1501; Figura 14(d), p. 1501; DOI 10.1112/S0010437X24007152.


## 31. Correção de leitura: \(r_1(p/q)\) é uma curva figure-eight; natureza da parametrização de Khovanov

A consulta linha a linha ao texto integral da seção 5.2–6.1 e à Figura 14 exige corrigir duas formulações anteriores.

### 31.1. Geometria de \(r_1(0)\) e seu levantamento

O artigo não descreve o levantamento de \(\widetilde r_n(0)\) como uma curva que alternadamente passa “abaixo de um bloco e acima do seguinte”. Essa frase, usada na seção 26, é uma interpretação visual excessivamente específica e fica retirada.

O dado publicado que podemos afirmar é:
- Figura 14(a): \(r_1(0)\) é a curva inferior, figure-eight, envolvendo dois punctures não especiais;
- Figura 14(d): seu levantamento é a curva azul inferior \(\widetilde r_n(0)\), horizontal com uma pequena curvatura, com blocos de \(n\) punctures não especiais indicados por chaves;
- para \(n=1\), cada bloco indicado contém um puncture;
- a figura não fornece coordenadas analíticas da curva nem uma sequência explícita de interseções com os arcos parametrizadores.

Assim, o padrão visual deve ser registrado como uma curva levantada próxima de uma linha horizontal que passa pelos punctures, mas evita os punctures. Não há fundamento no texto para impor uma alternância “abaixo/acima” como dado topológico independente.

### 31.2. Natureza do invariante racional de Khovanov

O Exemplo 5.5 afirma que, para um tangle racional \(Q_s\), \(\widetilde{\operatorname{BN}}(Q_s)\) é um único arco obtido empurrando para a esfera a corda do tangle que não termina no extremo distinguido. Já \(\widetilde{\operatorname{Kh}}(Q_s)\) é uma curva figure-eight em uma pequena vizinhança desse arco, envolvendo os dois extremos do tangle em cada lado. O artigo ressalta que essa curva não é embutida (Proposição 5.6).

O Exemplo 5.12 identifica essa curva com \(r_1(p/q)\):
\[
\widetilde{\operatorname{Kh}}(Q_{p/q})=r_1(p/q).
\]
Logo, para o caso de estudo:
\[
\widetilde{\operatorname{Kh}}(Q_{3/5})=r_1(3/5),
\]
onde \(r_1(3/5)\) é a imagem da curva figure-eight \(r_1(0)\) pela classe de mapeamento correspondente à inclinação \(3/5\). O sistema local é trivial na convenção sobre \(\mathbb F_2\) adotada na definição das curvas-modelo.

### 31.3. Consequência para a contagem de geradores

A curva figure-eight deve ser colocada em posição mínima em relação aos dois arcos parametrizadores da construção de Khovanov, que são distintos dos quatro arcos usados na parametrização de HFT. A interseção com esses dois arcos, e não com uma grade horizontal/vertical presumida, determina o conjunto de geradores.

A Figura 14(d) não permite, isoladamente, contar tais interseções. A Figura 13(d) mostra o levantamento da parametrização e as faces sombreadas, mas também inclui curvas de \(\widetilde{\operatorname{BN}}(P_{2,-3})\). Não se deve usar essas curvas como substitutas da curva-alvo \(r_1(3/5)\).

### 31.4. Correções explícitas às seções anteriores

- Seção 26: retirar a afirmação de passagem alternada “abaixo de um bloco e acima do seguinte”; substituí-la pela descrição da curva levantada horizontal, levemente curvada, próxima da linha de punctures e evitando-os.
- Seção 30: \(G_{\mathrm{par}}\) é apenas uma formalização auxiliar da incidência dos arcos; não há ainda evidência para afirmar que as arestas são segmentos retos horizontais/verticais ou que formam uma grade cartesiana.
- Seções 18–25: as contagens de encontros da reta auxiliar permanecem cálculos aritméticos auxiliares, sem equivalência demonstrada com os geradores da curva figure-eight.
- O resultado \(\widetilde{\operatorname{Kh}}(Q_{3/5})=r_1(3/5)\) é publicado; uma cadeia explícita de geradores e diferenciais ainda não foi calculada neste estudo.

**Classificação:** identificação de \(r_1(0)\) como figure-eight — publicada (Figura 14(a), Exemplo 5.5); forma do levantamento — publicada esquematicamente (Figura 14(d)); identidade para \(Q_{3/5}\) — publicada (Exemplo 5.12); coordenadas e número de geradores na parametrização de Khovanov — pendentes; descrição alternada abaixo/acima — retirada por falta de suporte.

Fontes primárias: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Exemplo 5.5, Proposição 5.6, Figuras 13–14, Exemplo 5.12, pp. 1498–1501, DOI 10.1112/S0010437X24007152.


## 32. Teorema 5.13: linearidade no recobrimento e limite da reconstrução da figure-eight

A leitura do texto integral da seção 5.3 acrescenta uma ferramenta estrutural decisiva.

### 32.1. Resultado publicado

O artigo afirma que, para qualquer tangle de Conway \(T\), cada componente de \(\widetilde{\operatorname{Kh}}(T)\) é racional ou especial (Teorema 5.13). Antes disso, os autores observam que, no recobrimento planar \(\mathbb R^2\setminus\mathbb Z^2\), cada componente de \(\widetilde{\operatorname{Kh}}(T)\) pode ser isotopada para uma vizinhança arbitrariamente pequena de uma reta de inclinação racional que passa por punctures.

Para o tangle racional \(Q_{3/5}\), o Exemplo 5.12 dá:
\[
\widetilde{\operatorname{Kh}}(Q_{3/5})=r_1(3/5).
\]
Assim, a componente é racional de inclinação \(3/5\), e seu levantamento pode ser representado por uma curva em uma vizinhança arbitrariamente pequena de uma reta de inclinação \(3/5\) que passa pela rede de punctures. A curva efetiva evita os punctures; a reta é apenas o modelo linear de referência.

### 32.2. Consequência e correção de linguagem

A descrição anterior de \(\widetilde r_1(0)\) como “horizontal com uma pequena curvatura” é apenas uma leitura esquemática da Figura 14(d). A formulação matematicamente segura é: seu levantamento admite isotopia para uma vizinhança arbitrariamente pequena da reta de inclinação zero que passa por punctures. Depois da ação da matriz de inclinação, a reta de referência passa a ter inclinação \(3/5\).

Não devemos tratar a curva figure-eight na esfera como uma reta, nem afirmar que seu levantamento coincide com a reta. A curva é uma representante evitante de punctures, e a reta fornece apenas sua classe de direção racional e uma posição-limite.

### 32.3. O que o teorema não fornece

A linearidade não resolve automaticamente a contagem dos geradores. Para isso ainda precisamos:
- escolher um representante concreto da curva na vizinhança da reta racional;
- posicioná-lo relativamente aos dois arcos parametrizadores específicos de \(\widetilde{\operatorname{Kh}}\);
- determinar as interseções transversais e sua ordem;
- identificar os domínios entre interseções e suas faces;
- calcular os rótulos \(S^i\) ou \(D^{i/2}\) pela regra local da seção 6.1.

O tamanho da vizinhança pode ser escolhido arbitrariamente pequeno, mas a isotopia não pode atravessar punctures nem alterar a classe de homotopia relativa à parametrização. A ordem e a multiplicidade dos cruzamentos devem ser demonstradas, não lidas da inclinação isoladamente.

### 32.4. Formulação consolidada do problema

O problema geométrico concreto fica agora formulado assim: dado o padrão de parametrização \(\mathcal A=\alpha\cup\beta\) no recobrimento e a classe racional de inclinação \(3/5\), construir um representante evitante de punctures de \(r_1(3/5)\) em posição transversal a \(\mathcal A\), minimizar/interpretrar suas interseções por isotopia admissível e extrair os domínios diferenciais. A matriz
\[
M=\begin{pmatrix}5&3\\3&2\end{pmatrix}
\]
pode ser usada para transportar a curva-modelo de inclinação zero; qualquer transcrição coordenada ainda deve ser verificada contra a rede e a parametrização.

**Classificação:** linearidade por isotopia no recobrimento — publicada (seção 5.3, antes do Teorema 5.13); dicotomia racional/especial — publicada (Teorema 5.13); inclinação \(3/5\) para \(Q_{3/5}\) — publicada (Exemplo 5.12); posição transversal explícita, interseções e diferenciais — cálculo ainda pendente.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, seção 5.3, pp. 1500–1501, Teorema 5.13 e Exemplo 5.12; DOI 10.1112/S0010437X24007152.


## 33. Cálculo certificado de interseção de Floer para inclinação \(3/5\)

Uma fonte complementar fornece uma fórmula explícita que permite obter um primeiro número exato sem reconstruir coordenadas da figure-eight: Kotelskiy–Lidman–Moore–Watson–Zibrowius, *Cosmetic Operations and Khovanov Multicurves*, Lemma 2.10.

### 33.1. Fórmula publicada

Para duas inclinações racionais \(p/q\) e \(p'/q'\), define-se
\[
\Delta(p/q,p'/q')=
\left|\det\begin{pmatrix}q&q'\\p&p'\end{pmatrix}\right|
=|qp'-pq'|.
\]
Se \(a_s=\widetilde{\operatorname{BN}}(Q_s)\) e \(\gamma\) é uma curva racional ou especial de comprimento \(\ell\) e inclinação \(r\ne s\), então
\[
\dim \operatorname{HF}(a_s,\gamma)=\ell\,\Delta(s,r).
\]
A demonstração reduz por uma transformação de \(SL(2,\mathbb Z)\) ao caso de inclinação zero e conta as interseções no recobrimento \(\mathbb R^2\setminus\mathbb Z^2\).

### 33.2. Aplicação ao caso \(Q_{3/5}\)

Escolhemos \(s=0/1\) e \(r=3/5\). Como
\[
\Delta(0,3/5)
=\left|\det\begin{pmatrix}1&5\\0&3\end{pmatrix}\right|
=3,
\]
e \(r_1(3/5)\) tem comprimento \(\ell=1\), obtemos
\[
\boxed{\dim\operatorname{HF}\bigl(\widetilde{\operatorname{BN}}(Q_0),
r_1(3/5)\bigr)=3.}
\]

Esse é um resultado exato, não uma estimativa numérica. Pela fórmula de colagem (Teorema 2.3 do mesmo artigo), essa dimensão calcula o Khovanov reduzido da colagem correspondente dos dois tangles, com as convenções de orientação e identificação de fronteira especificadas naquele teorema.

### 33.3. O que esse número significa — e o que não significa

O número \(3\) é a dimensão do Floer entre a curva de Bar–Natan do tangle racional \(Q_0\) e a curva de Khovanov \(r_1(3/5)\). Como o Floer é calculado por representantes em posição mínima, ele também fornece o número de pontos de interseção mínimos entre essas duas curvas, desde que não sejam homotópicas, como é o caso das inclinações distintas.

**Não** é a quantidade de geradores do complexo \(\mathcal D_1(Q_{3/5})\) obtida ao intersectar \(r_1(3/5)\) com os dois arcos parametrizadores. Esses são dois problemas geométricos diferentes:
- interseções curva–arcos parametrizadores: geradores do complexo do tangle;
- interseções curva–curva de dois tangles colados: geradores do Floer que calcula o invariante do link fechado.

O resultado de dimensão 3 funciona como teste independente da inclinação e do comprimento atribuídos à curva racional.

### 33.4. Verificação aritmética

Para uma curva racional de comprimento geral \(\ell\) e inclinação \(3/5\), a mesma fórmula dá
\[
\dim\operatorname{HF}(a_0,\gamma)=3\ell.
\]
Para \(r_1(3/5)\), \(\ell=1\), portanto o valor é exatamente 3. A matriz \(M=\left[\begin{smallmatrix}5&3\\3&2\end{smallmatrix}\right]\) tem primeira coluna \((5,3)^T\), e a distância de inclinações é o determinante absoluto entre os vetores primitivos \((1,0)\) e \((5,3)\), também igual a 3.

**Classificação:** fórmula de dimensão — publicada (Lemma 2.10); aplicação \(\Delta(0,3/5)=3\) — cálculo próprio elementar; dimensão Floer igual a 3 — consequência rigorosa; geradores e diferenciais internos de \(\mathcal D_1(Q_{3/5})\) — continuam pendentes.

Fonte primária: A. Kotelskiy, T. Lidman, A. H. Moore, L. Watson e C. Zibrowius, *Cosmetic Operations and Khovanov Multicurves*, Lemma 2.10, Definition 2.9 e Theorem 2.3, pp. 6–9 do preprint/publicação. https://doi.org/10.1007/s00208-023-02697-5.


## 34. Matriz de interseções por determinantes: testes em cinco inclinações

A fórmula do Lema 2.10 permite montar uma matriz de dimensões de Floer. Para uma curva \(\gamma\) de inclinação \(p/q\) e comprimento \(\ell\), e para o arco de Bar–Natan de inclinação \(a/b\), com inclinações distintas:
\[
\dim HF(\mathbf a_{a/b},\gamma)
=\ell\,|bp-aq|.
\]
A expressão é o valor absoluto do determinante dos vetores primitivos \((b,a)\) e \((q,p)\). Como matrizes de \(SL(2,\mathbb Z)\) preservam determinantes, a fórmula é compatível com a ação do grupo de classes de mapeamento.

### 34.1. Tabela de distâncias básicas

Para as inclinações de referência \(0/1\), \(1/1\) e \(1/2\), os fatores de interseção são:

| Inclinação de \(\gamma\) | \(\Delta(0,p/q)\) | \(\Delta(1,p/q)\) | \(\Delta(1/2,p/q)\) |
|---|---:|---:|---:|
| \(1/2\) | 1 | 1 | 0 |
| \(2/3\) | 2 | 1 | 1 |
| \(3/5\) | 3 | 2 | 1 |
| \(2/5\) | 2 | 3 | 1 |
| \(5/8\) | 5 | 3 | 2 |

A coluna \(\Delta(1/2,p/q)=0\) para \(1/2\) não é uma dimensão zero prevista pelo Lema 2.10: nesse caso as inclinações coincidem, e a hipótese de inclinações distintas falha. A tabela registra apenas o determinante aritmético; a interpretação Floer exige inclinações distintas.

### 34.2. Comprimento e tipo

Pela classificação de multicurvas racionais e especiais, as curvas \(r_n(p/q)\) têm comprimento \(n\), enquanto \(s_{2n}(p/q)\) têm comprimento \(2n\). Assim, para inclinações distintas:
\[
\dim HF(\mathbf a_{a/b},r_n(p/q))
=n\,|bp-aq|,
\]
\[
\dim HF(\mathbf a_{a/b},s_{2n}(p/q))
=2n\,|bp-aq|.
\]
Em particular, para uma curva de inclinação \(3/5\):
- \(r_1(3/5)\): dimensões \(3,2,1\) contra inclinações \(0,1,1/2\), respectivamente;
- \(r_2(3/5)\): dimensões \(6,4,2\);
- \(s_2(3/5)\): dimensões \(6,4,2\).

O último exemplo mostra que a dimensão Floer distingue o comprimento, mas não distingue por si só o tipo racional do especial quando comprimento e inclinação coincidem. A classificação completa exige também o tipo da curva e os dados de graduação/local system pertinentes.

### 34.3. Consequências e limites

1. A dimensão Floer cresce linearmente com o comprimento para inclinações fixas e distintas.
2. Para inclinações primitivas distintas, o fator determinantal é um inteiro positivo.
3. A ação de \(SL(2,\mathbb Z)\) preserva o fator determinantal se aplicada simultaneamente às duas inclinações.
4. A dimensão não recupera, isoladamente, os bigradings dos geradores, os diferenciais internos ou o tipo racional/especial.
5. A fórmula não pode ser usada no caso de inclinações iguais; aí é necessário analisar separadamente a posição relativa, os deslocamentos, os sistemas locais e os dados de graduação.

**Classificação:** fórmula geral — resultado publicado (Lemma 2.10); classificação \(r_n,s_{2n}\) por tipo, inclinação e comprimento — resultado publicado (Theorem 2.5 na exposição de *Cosmetic Operations and Khovanov Multicurves*, que remete ao Theorem 6.5 da classificação original); tabela — cálculo aritmético próprio; interpretação de igualdade de comprimento — consequência direta, sem alegação de que dimensão classifique curvas.

Fontes: https://pmc.ncbi.nlm.nih.gov/articles/PMC11139753/ (Definitions 2.9, Observation 2.11, Lemma 2.10 e Theorem 2.5); https://doi.org/10.1007/s00208-023-02697-5.


## 35. Caso de inclinações iguais: classificação publicada por tipo e suporte em \(\delta\)

A lacuna deixada pelo determinante nulo tem uma resposta estrutural explícita em Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Lemma 6.10 (Compositio Mathematica 160 (2024), p. 1503).

### 35.1. Enunciado

Sejam \(\gamma,\gamma'\) duas curvas lineares em \(S^2_{4,*}\), ambas com sistemas locais, e com a mesma inclinação \(s\in\mathbb QP^1\). Então:

1. Se uma é racional e a outra especial, \(\operatorname{HF}(\gamma,\gamma')=0\).
2. Se ambas são racionais ou ambas especiais, \(\operatorname{HF}(\gamma,\gamma')\neq0\).
3. No segundo caso, o Floer é suportado em exatamente duas graduações \(\delta\) consecutivas:
\[
\delta(\gamma,\gamma'),\qquad
\delta(\gamma,\gamma')-1.
\]

O artigo afirma que curvas da mesma inclinação e do mesmo tipo intersectam não trivialmente; a prova do suporte em duas graduações é reduzida à prova do Lema 4.20 para duas curvas especiais.

### 35.2. Consequência para o determinante

Quando as inclinações coincidem,
\[
\Delta(s,s)=0.
\]
Isso não significa que o Floer seja zero. A fórmula do Lema 2.10 de *Cosmetic Operations and Khovanov Multicurves* foi enunciada apenas para inclinações distintas. No caso coincidente, a classificação correta é a do Lema 6.10 acima:
- tipo misto (racional/especial): Floer nulo;
- mesmo tipo: Floer não nulo, com suporte em duas graduações consecutivas.

Logo, o determinante mede a interseção transversal no regime de inclinações distintas, mas não é um invariante completo para o regime de inclinações iguais.

### 35.3. O que permanece indeterminado

O Lema 6.10 não fornece, por si só, uma fórmula numérica universal para a dimensão total de \(\operatorname{HF}(\gamma,\gamma')\), nem permite ignorar os sistemas locais e as graduações absolutas. Portanto, não afirmamos que o Floer seja sempre bidimensional: “suportado em duas graduações” significa que os grupos não nulos aparecem nessas duas posições, sem fixar suas dimensões.

Também não substituímos a hipótese geométrica por uma simples distância entre representantes paralelos. A classificação é feita para curvas lineares com sistemas locais no modelo da esfera quatro-puncturada, não por um parâmetro euclidiano de deslocamento arbitrário.

### 35.4. Teste conceitual

Para inclinação \(3/5\):
- \(r_1(3/5)\) contra outra curva racional linear de inclinação \(3/5\): Floer não nulo, suportado em duas graduações consecutivas;
- \(r_1(3/5)\) contra uma curva especial linear de inclinação \(3/5\): Floer nulo;
- \(r_1(3/5)\) contra curva de inclinação \(0\): o Lema 2.10 continua aplicável e dá dimensão 3.

A primeira afirmação não determina a dimensão total; a segunda e a terceira são afirmações distintas e não devem ser confundidas.

**Classificação:** resultado publicado — Lemma 6.10 de *Thin Links and Conway Spheres*; comparação com \(\Delta=0\) — consequência aritmética; ausência de fórmula universal de dimensão no enunciado — limite explícito do resultado citado. Nenhuma conjectura nova é reivindicada.

Fonte primária: A. Kotelskiy, L. Watson e C. Zibrowius, *Thin Links and Conway Spheres*, Compositio Mathematica 160 (2024), 1467–1524, Lemma 6.10, p. 1503. https://doi.org/10.1112/S0010437X24007152.


## 36. Graduação absoluta, sistemas locais e distinção entre HFT e Khovanov

A auditoria direta do PDF de *Thin Links and Conway Spheres* permite precisar a etapa anterior e extrair uma consequência para a curva de inclinação \(3/5\).

### 36.1. Dois lemas próximos, mas não intercambiáveis

Há dois resultados paralelos no artigo:
- **Lema 4.20, seção 4 (HFT):** para curvas com a mesma inclinação, o Floer é zero ou está suportado em \(\delta(\gamma,\gamma')\) e \(\delta(\gamma,\gamma')+1\). Para curvas racionais com sistemas locais triviais, o Floer não é nulo; o artigo também dá uma condição de não anulação para curvas especiais com os mesmos extremos compatíveis.
- **Lema 6.10, seção 6 (Khovanov):** para curvas lineares em \(S^2_{4,*}\) com a mesma inclinação, o Floer é zero no caso racional–especial; nos demais casos é não nulo e suportado em \(\delta(\gamma,\gamma')\) e \(\delta(\gamma,\gamma')-1\).

Portanto, a seção 35 citou corretamente o Lema 6.10 e o sinal \(-1\) para o contexto Khovanov. O Lema 4.20, com \(+1\), pertence ao contexto HFT e não deve ser usado para corrigir o enunciado Khovanov. A semelhança dos resultados não elimina a diferença de convenções de graduação.

### 36.2. Fórmula para a graduação relativa na inclinação \(3/5\)

Para curvas lineares de inclinação \(s\neq0\), a definição 4.16 no setor HFT e a definição 6.6–6.7 no setor Khovanov identificam a graduação relativa de duas curvas de mesma inclinação por meio das graduações de seus encontros com as linhas horizontais de parametrização:
\[
\delta(\gamma,\gamma')=\delta_-(\gamma')-\delta_-(\gamma).
\]
Como \(3/5>0\), a relação entre os encontros horizontais e verticais no setor Khovanov é
\[
\delta_{|}(\gamma)=\delta_-(\gamma)-\frac12.
\]
O Teorema 6.16 ainda permite escolher levantamentos absolutos para os invariantes Khovanov de modo que
\[
\delta_-(\gamma)\in\mathbb Z,\qquad
\delta_+(\gamma)\in\mathbb Z+\frac12.
\]

Assim, se \(\gamma=r_1(3/5)\) e \(\gamma'\) é outra curva racional de inclinação \(3/5\), a graduação relativa central é o inteiro
\[
d=\delta_-(\gamma')-\delta_-(r_1(3/5)),
\]
e o Lema 6.10 localiza o Floer nas posições
\[
\boxed{d\quad\text{e}\quad d-1.}
\]
Se \(\gamma'\) for especial, o Floer é zero.

### 36.3. Limite quantitativo

A graduação absoluta de \(r_1(3/5)\) não foi determinada pelos dados geométricos de inclinação e comprimento registrados até aqui. O Teorema 6.16 garante uma normalização coerente para as componentes de um invariante de tangle, mas não atribui, sem o tangle e o deslocamento bigradado correspondentes, um valor numérico universal a \(\delta_-(r_1(3/5))\).

Além disso, o Lema 6.10 determina o suporte em duas graduações, não as dimensões dos grupos em cada uma. Para obter essas dimensões, é necessário conhecer os sistemas locais e os dados concretos das curvas que se comparam. Não se deve concluir dimensão total 2.

### 36.4. Consequência estrutural do Teorema 6.16

O Teorema 6.16 constrói uma tradução combinatória \(\Phi\) das multicurvas Khovanov em conjuntos finitos de linhas com dados:
- inclinação \(s\);
- tipo \(\varepsilon\), distinguindo racional e especial;
- graduação relativa \(g\).

Essa tradução preserva o conjunto de inclinações, o espaço de preenchimentos finos, a propriedade de ser racional em uma inclinação e a condição de finura do Floer entre multicurvas. Em particular, o problema de finura pode ser reduzido a dados discretos de inclinação, tipo e graduação, sem afirmar que a tradução recupere a curva imersa completa ou seus diferenciais internos.

**Classificação:** Lemas 4.20 e 6.10 e Teorema 6.16 — resultados publicados; fórmulas para \(3/5\) — especialização direta; valor absoluto de \(\delta_-(r_1(3/5))\) e dimensões em cada graduação — não determinados; equivalência combinatória para finura — consequência do Teorema 6.16, não reconstrução do complexo.

Fonte primária: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, Compositio Mathematica 160 (2024), pp. 1490 e 1503–1505, Lemas 4.20 e 6.10 e Teorema 6.16. https://doi.org/10.1112/S0010437X24007152.


## 37. Algoritmo finito para a tradução \(\Phi\) e o teste de finura

A prova do Teorema 6.16 fornece uma construção efetiva de \(\Phi\), não apenas uma afirmação abstrata de existência. Cada componente linear \(\gamma\) de uma multicurva Khovanov é substituída por uma linha
\[
c(\gamma)=(s,g,\varepsilon),
\]
onde \(s=s(\gamma)\), \(\varepsilon=0\) para componente racional e \(\varepsilon=1\) para especial, e
\[
g=
\begin{cases}
\delta_-(\gamma),&s\ne0,\\[1mm]
\delta_-(\gamma)-\frac12,&s=0.
\end{cases}
\]
A coleção finita dessas linhas é \(\Phi(\Gamma)\), com a convenção de multiconjunto/remoção de duplicatas especificada na passagem de \(\mathbb Z\) para \(\mathbb Z/2\).

### 37.1. Cálculo da função de graduação entre linhas

Fixamos a coordenada angular da inclinação \(s=p/q\), representada pelo vetor primitivo \((q,p)\):
\[
x(s)=\frac{1}{\pi}\arg(q+ip)\pmod 1,\qquad 0\le x(s)<1.
\]
Para uma linha \(c=(s,g,\varepsilon)\), escolhemos o levantamento
\[
\eta(c)=x(s)+g\in\mathbb R.
\]
A função combinatória do artigo pode então ser calculada por
\[
\kappa(c,d)=\lfloor\eta(d)-\eta(c)\rfloor.
\]
A coordenada \(\varepsilon\) não entra nessa fórmula; ela é usada separadamente para distinguir linhas racionais e especiais. A expressão é a realização pela função piso descrita no Remark 2.1, com a extensão pelo fator \(\{0,1\}\).

A escolha de um representante angular diferente apenas desloca todos os levantamentos por uma constante inteira comum e não altera \(\kappa\).

### 37.2. Teste de finura de dois conjuntos finitos

Sejam \(C,D\) os conjuntos finitos de linhas associados a duas multicurvas. O teste reproduz a Definition 2.3:

1. Para cada par \((c,d)\in C\times D\) com \(s(c)=s(d)\), exigir
\[
(\varepsilon(c),\varepsilon(d))\in\{(0,1),(1,0)\}.
\]
2. Para cada par com inclinações distintas, calcular \(\kappa(c,d)\).
3. Exigir que todos esses valores sejam iguais a uma única constante \(n\in G\).

Se as duas condições forem satisfeitas, o par é \(G\)-thin; caso contrário, não é. Para \(G=\mathbb Z/2\), os valores inteiros são reduzidos módulo 2 e devem ser tratadas as duplicatas conforme a convenção do artigo.

### 37.3. Exemplo mínimo de verificação

Considere uma linha racional de inclinação \(0\) e uma linha racional de inclinação \(3/5\), ambas com coordenada de graduação \(g=0\). Temos
\[
x(0)=0,\qquad x(3/5)=\frac{\arctan(3/5)}{\pi}\in(0,1/2).
\]
Logo,
\[
\kappa(c_0,c_{3/5})=0,\qquad
\kappa(c_{3/5},c_0)=-1.
\]
A assimetria é exatamente a relação de simetria do artigo para inclinações distintas:
\[
\kappa(c,d)+\kappa(d,c)=-1.
\]
Para conjuntos unitários com inclinações distintas, o teste de finura é automaticamente satisfeito, pois há apenas um valor de \(\kappa\). Se as inclinações coincidirem, o teste depende dos tipos: racional–especial passa a condição de tipo; racional–racional e especial–especial não passam.

### 37.4. Cálculo dos espaços de preenchimento

Para um conjunto de linhas \(C\), o espaço \(\Theta_G(C)\) é calculado testando a linha racional padrão \((s,0,0)\) contra todas as linhas de \(C\), conforme a Definition 2.3. Como a função de graduação só muda ao atravessar uma inclinação de suporte, basta:
- testar as inclinações de \(S_C\);
- testar um representante racional em cada intervalo entre inclinações consecutivas de \(S_C\), na ordem cíclica de \(\mathbb QP^1\).

O Teorema 2.9 garante que o resultado será vazio, um ponto, dois pontos ou um intervalo; no caso \(G=\mathbb Z/2\), dois pontos distintos não ocorrem. Esse teorema é uma validação estrutural do algoritmo.

### 37.5. Limites e requisitos de entrada

O procedimento é finito e exato uma vez conhecidos os dados \((s,\varepsilon,\delta_-)\) de cada componente. Ele **não** extrai esses dados diretamente de um diagrama arbitrário, nem reconstrói a curva imersa, seus sistemas locais ou o complexo diferencial. A etapa geométrica de identificação das componentes e das graduações absolutas continua necessária.

**Classificação:** construção de \(\Phi\), fórmula piso, teste de finura e classificação dos espaços \(\Theta_G\) — consequências diretas das Definitions 2.1–2.3, Remark 2.1, Theorems 2.9 e 6.16 do artigo; algoritmo em etapas — formalização computacional própria dessas definições; exemplo \(0\) versus \(3/5\) — cálculo elementar. Não se reivindica novo teorema.

Fonte primária: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, Compositio Mathematica 160 (2024), §§2.1–2.2 e §6.3, especialmente Remark 2.1, Definition 2.3, Theorem 2.9 e Theorem 6.16. https://doi.org/10.1112/S0010437X24007152.


## 38. Implementação exata e testes unitários da finura

Foi criado o módulo Python em codigo/finura_multicurvas/thin_multicurves.py, acompanhado de sete testes unitários e README de execução. A implementação usa apenas a biblioteca padrão do Python.

### 38.1. Normalização geométrica e ordem cíclica

A inclinação é representada por uma fração reduzida \(p/q\), com \(q>0\), ou por inf para \(1/0\). A ordem cíclica em \(\mathbb RP^1\), iniciando em \(0\), é calculada exatamente:
- inclinações finitas não negativas, em ordem crescente;
- inclinação vertical \(1/0\);
- inclinações negativas, em ordem crescente.

Isso corresponde à escolha do levantamento angular \(\eta\) com \(\eta(0,0,0)=0\), sem avaliar funções trigonométricas numericamente.

Para linhas \(c=(s_c,g_c,\varepsilon_c)\) e \(d=(s_d,g_d,\varepsilon_d)\), a função é implementada por
\[
g(c,d)=g_d-g_c-
\mathbf 1_{\{s_d<_{\rm cíc} s_c\}},
\]
quando \(G=\mathbb Z\), e reduzida módulo 2 quando \(G=\mathbb Z/2\). A fórmula é a função piso da Remark 2.1, escrita usando apenas a ordem cíclica. Em particular:
\[
g(c,d)+g(d,c)=-1
\]
para inclinações distintas, e \(g(c,d)+g(d,c)=0\) para inclinações iguais.

### 38.2. Funções implementadas

O módulo contém:
- slope_key: ordem cíclica exata;
- normalize: normalização das graduações e remoção de duplicatas após a projeção para \(\mathbb Z/2\);
- g: função de graduação;
- is_thin: teste da Definition 2.3 para dois line sets;
- theta_contains: teste de pertinência de uma inclinação a \(\Theta_G(C)\);
- theta_on_candidates: testes sobre uma lista finita fornecida pelo usuário.

### 38.3. Testes

Sete testes foram executados e passaram:
1. cálculo de \(g\) entre inclinações 0 e \(3/5\);
2. identidade de simetria para inclinações distintas;
3. condição de tipos opostos para inclinações iguais;
4. finura de dois conjuntos unitários com inclinações distintas;
5. pertinência a \(\Theta_G(C)\) no exemplo \(C=\{(0,0,0),(3/5,0,1)\}\);
6. ordem cíclica atravessando a inclinação vertical;
7. remoção de duplicatas em \(\mathbb Z/2\), preservando-as em \(\mathbb Z\).

Resultado local: **7/7 testes aprovados**. Os testes verificam a implementação das fórmulas e dos casos escolhidos; não constituem, por si só, uma prova independente do Teorema 2.9.

### 38.4. Limites explicitados

A função theta_on_candidates testa apenas as inclinações fornecidas; não enumera todos os racionais de \(\Theta_G(C)\). Para obter o espaço completo, é necessário combinar a função de pertinência com os Lemas 2.6–2.8 e o Teorema 2.9, tratando separadamente suporte unitário, dois slopes e conjuntos excepcionais.

A implementação trabalha com line sets normalizados. Ela não preserva multiplicidades de multicurvas geométricas, não extrai inclinações ou graduações de diagramas e não calcula sistemas locais. Essas extensões não foram presumidas.

**Classificação:** módulo e testes — implementação computacional própria; fórmulas matemáticas — Definitions 2.1–2.3 e Remark 2.1 publicadas; sete testes — verificação computacional local. Não há alegação de novo teorema.

Arquivos:
- codigo/finura_multicurvas/thin_multicurves.py
- codigo/finura_multicurvas/test_thin_multicurves.py
- codigo/finura_multicurvas/README.md

Execução documentada: python -m unittest discover -s codigo/finura_multicurvas -v.

Fonte: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, §§2.1–2.2, especialmente Remark 2.1, Definitions 2.2–2.3 e Theorems 2.9 e 2.14. https://doi.org/10.1112/S0010437X24007152.


## 39. Perfil completo de \(\Theta_G(C)\): classificação finita e correção de coordenadas

A leitura direta das Definitions 2.1–2.3 e dos Lemas 2.4–2.8 permite substituir a busca por uma lista arbitrária de candidatos por um cálculo finito exato.

### 39.1. Caso de suporte unitário

Se \(S_C=\{s\}\), aplicamos diretamente o Lema 2.6. O perfil depende de duas propriedades:
- \(s\)-consistência: \(g(c,c')=0\) para todos os pares de linhas de \(C\) com inclinação \(s\);
- \(s\)-especialidade: todas as linhas de \(C\) são especiais.

As quatro possibilidades são:
\[
\Theta_G(C)=
\begin{cases}
\{s\},&\text{inconsistente e especial},\\
\mathbb QP^1,&\text{consistente e especial},\\
\varnothing,&\text{inconsistente e não especial},\\
\mathbb QP^1\setminus\{s\},&\text{consistente e não especial}.
\end{cases}
\]
Isto também explicita por que um suporte unitário não deve ser tratado como um intervalo genérico.

### 39.2. Suporte com pelo menos duas inclinações

Ordene os slopes distintos do suporte ciclicamente:
\[
S_C=\{s_1,\ldots,s_m\},\qquad m\ge2.
\]
A função \(s\mapsto ((s,0,0),C)\) só pode mudar de valor ao atravessar um slope de \(S_C\), pois a função \(g\) é constante em cada arco aberto que não contém slope de suporte. Portanto, para determinar \(\Theta_G(C)\), basta:
1. testar cada ponto \(s_i\) diretamente pela Definition 2.3;
2. escolher um único slope racional \(r_i\in(s_i,s_{i+1})\) em cada arco cíclico;
3. testar \(r_i\) diretamente;
4. representar \(\Theta_G(C)\) como união dos pontos de suporte aceitos e dos arcos abertos aceitos.

A amostra de cada arco pode ser calculada sem trigonometria. Para \(s=p/q\), escolha o vetor primitivo orientado \(v_s=(q,p)\) se \(p\ge0\), e \(v_s=(-q,-p)\) se \(p<0\); para \(s=\infty\), use \(v_s=(0,1)\). Se o arco atravessa a classe angular \(0\), troque \(v_{s_{i+1}}\) por \(-v_{s_{i+1}}\). A soma dos dois vetores aponta estritamente para dentro do arco e fornece uma inclinação racional exata pela razão entre suas coordenadas. Isso fornece uma amostra sem aproximações.

### 39.3. Relação com os resultados publicados

O procedimento é finito porque a pertinência é constante em cada componente de \(\mathbb QP^1\setminus S_C\). Os Lemas 2.7 e 2.8 e o Teorema 2.9 dão um controle adicional:
- se algum ponto fora do suporte pertence a \(\Theta_G(C)\), então \(\Theta_G(C)\) é um intervalo;
- se \(\Theta_G(C)\subseteq S_C\) e \(|S_C|>2\), então contém no máximo um slope;
- para \(G=\mathbb Z/2\), exatamente dois pontos distintos não podem ocorrer.

No caso \(G=\mathbb Z\), o caso de dois pontos pode ocorrer somente no regime excepcional com exatamente dois slopes de suporte; a Proposição 2.13 descreve como a redução módulo 2 transforma esse caso em intervalo.

### 39.4. Normalização exata de slopes

A implementação foi reforçada para canonicalizar frações equivalentes: as expressões \(2/4\) e \(1/2\) passam a representar o mesmo slope. A ordem cíclica usa a convenção \(p/q\mapsto(q,p)\), com os vetores negativos orientados para o semiplano angular \([0,\pi)\). Nenhum cálculo usa ponto flutuante.

### 39.5. Implementação

O módulo agora inclui a função theta_profile(C, group), que retorna:
- a classificação do caso de suporte unitário;
- a pertinência de cada slope de suporte;
- uma amostra racional exata e a pertinência de cada arco aberto;
- um diagnóstico de forma (empty, single_point, punctured_circle, all, interval ou disconnected).

O rótulo disconnected é um alarme de auditoria: para um line set válido, contradiz a classificação do Teorema 2.9 e deve levar à revisão da implementação ou das hipóteses, não a uma nova classe matemática.

**Classificação:** Lema 2.6, Lemas 2.7–2.8, Teorema 2.9 e Proposição 2.13 — resultados publicados; amostragem racional por soma de vetores e perfil finito — implementação algorítmica derivada das definições; não há alegação de novo teorema.

Arquivos atualizados:
- codigo/finura_multicurvas/thin_multicurves.py
- codigo/finura_multicurvas/test_thin_multicurves.py
- codigo/finura_multicurvas/README.md

Fonte primária: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, §§2.1–2.2, Lemas 2.4–2.8, Teorema 2.9 e Proposição 2.13. https://doi.org/10.1112/S0010437X24007152.


### 39.6. Refinamento da classificação de saída

O perfil distingue agora explicitamente single_point e two_points quando nenhum arco aberto é aceito. Se algum arco é aceito, a conectividade cíclica dos pontos e arcos decide entre interval e o diagnóstico disconnected. Isso evita classificar erroneamente um ponto isolado como intervalo apenas porque ocupa uma única célula da decomposição.


### 39.7. Restrição de coeficientes no diagnóstico

O classificador só devolve two_points quando \(G=\mathbb Z\). Para \(G=\mathbb Z/2\), dois pontos isolados são marcados como diagnóstico incompatível (disconnected), em conformidade com a segunda afirmação do Teorema 2.9. Esse rótulo não é uma nova possibilidade para \(\Theta_{\mathbb Z/2}(C)\); sinaliza dados ou cálculo que precisam ser revistos.


## 40. Teorema 2.14: certificado de colagem fina

A consulta à versão publicada de *Thin Links and Conway Spheres*, §2.2, corrigiu e completou o critério de colagem que deve ser implementado. A formulação exata exige duas condições, não apenas cobertura por \(\Theta\).

Se \(C,D\) são line sets não triviais e não são ambos excepcionais, então:
\[
(C,D)\text{ é }G\text{-thin}\iff
\begin{cases}
\Theta_G(C)\cup\Theta_G(D)=\mathbb QP^1,\\
\text{para todo }s\in\partial\Theta_G(C)\cap\partial\Theta_G(D),\\
\qquad C\text{ ou }D\text{ é }s\text{-racional}.
\end{cases}
\]
Aqui, \(C\) é \(s\)-racional se todas as linhas de \(C\) com inclinação \(s\) são racionais (\(\varepsilon=0\)). Sob a hipótese de cobertura, o Lema 2.15 identifica
\[
S_C\cap S_D=\partial\Theta(C)\cap\partial\Theta(D).
\]
Logo, a verificação de fronteira só envolve inclinações que aparecem nos dois suportes.

### 40.1. Excepcionalidade

Pela Definition 2.12, \(C\) é excepcional exatamente quando:
1. \(S_C\) contém exatamente dois slopes distintos \(s,s'\);
2. \(C\) é \(s\)-consistente e \(s'\)-consistente;
3. existem \(c,c'\in C\), um em cada fibra, tais que \(g(c,c')\ne0\) e \(g(c',c)\ne0\).

Para \(G=\mathbb Z/2\), não existem conjuntos excepcionais. A implementação testa a definição literalmente; não infere excepcionalidade apenas pelo formato de \(\Theta(C)\).

### 40.2. Algoritmo de certificação

O módulo thin_multicurves.py agora contém:
- is_s_rational(C, s);
- is_trivial(C, group);
- is_exceptional(C, group);
- theta_boundary(C, group);
- thin_gluing_certificate(C, D, group).

A cobertura é decidida por uma decomposição celular finita da reta projetiva: união dos suportes de \(C,D\), teste em cada ponto de suporte e uma amostra racional exata em cada arco aberto complementar. Para suporte unido unitário, o algoritmo verifica também o complemento do único ponto, em vez de tratar o ponto como se delimitasse um arco degenerado.

A fronteira é calculada comparando, em cada slope de suporte, a pertinência do próprio ponto com a pertinência dos dois arcos adjacentes. No suporte unitário, os casos \(\{s\}\) e \(\mathbb QP^1\setminus\{s\}\) têm fronteira \(\{s\}\), enquanto o conjunto vazio e a reta projetiva inteira têm fronteira vazia.

O certificado aplica o Teorema 2.14 somente quando ambos os line sets são não triviais e não são simultaneamente excepcionais. Fora dessas hipóteses, usa o teste direto da Definition 2.3 e marca explicitamente que o teorema não foi aplicado. Nos casos em que o teorema se aplica, o resultado é comparado ao teste direto, fornecendo um controle interno da implementação.

### 40.3. Verificação exploratória

Foi feita uma verificação independente da lógica do certificado, reproduzindo as operações combinatórias em Python e comparando a previsão do Teorema 2.14 com a Definition 2.3 em 40.000 pares aleatórios de line sets finitos, distribuídos igualmente entre \(G=\mathbb Z\) e \(G=\mathbb Z/2\). Não apareceu discrepância nos casos em que o teorema era aplicável.

Essa experiência é um teste de consistência computacional, não uma prova do Teorema 2.14 nem substitui a execução da suíte versionada do repositório. Os testes unitários específicos foram adicionados ao arquivo de testes, mas ainda não foram executados pelo GitHub Actions.

### 40.4. Limite essencial

O Exemplo 2.17 do artigo mostra por que a hipótese “não ambos excepcionais” não pode ser simplesmente apagada. Para dois line sets excepcionais, a cobertura dos espaços \(\Theta\) pode não decidir a finura; o artigo fornece um exemplo em que a finura depende da igualdade de dois parâmetros de graduação. Por isso, o nosso certificado recua para a Definition 2.3 quando ambos são excepcionais, em vez de extrapolar o teorema.

**Classificação:** Teorema 2.14, Definition 2.12, Lema 2.15 e Exemplo 2.17 — resultados publicados; funções de certificação — implementação derivada das definições; varredura aleatória — evidência computacional exploratória, sem força de prova.

Fonte primária: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, Compositio Mathematica 160 (2024), §2.2, pp. 1476–1479, DOI: https://doi.org/10.1112/S0010437X24007152.


### 40.5. Teste de regressão para o Exemplo 2.17

Foi incluído um teste que reproduz a estrutura do Exemplo 2.17 com \(\Delta_C=\Delta_D=1\) e com \(\Delta_C=1,\Delta_D=2\). Em ambos os casos os dois line sets são excepcionais, portanto o certificado declara o Teorema 2.14 inaplicável e usa a Definition 2.3 diretamente. O primeiro par é thin; o segundo não é. Isso verifica precisamente que a implementação não tenta decidir a patologia excepcional apenas pela cobertura de \(\Theta\).

O teste está versionado, mas a suíte completa ainda precisa ser executada no ambiente do repositório.


## 41. Exemplo publicado: multicurva de Khovanov do pretzel \(P_{2,-3}\)

O exemplo da seção 7.3 e a Tabela 1 do artigo fornecem dados suficientes para uma primeira entrada concreta no nosso algoritmo. A multicurva \(\widetilde{\mathrm{Kh}}(P_{2,-3})\) tem:
- uma componente especial de inclinação \(\infty\), com \(\delta_-=-1\);
- uma componente racional de inclinação \(-2\), com \(\delta_-=-1\).

Como ambas as inclinações são diferentes de zero, a construção de \(\Phi\) no Teorema 6.16 usa \(g=\delta_-\). Assim,
\[
C_{P_{2,-3}}=\{(\infty,-1,1),(-2,-1,0)\}.
\]
O símbolo \(1\) marca componente especial e \(0\), racional. A notação \(s_4\) usada na tabela descreve a curva geométrica; no conjunto de linhas, cada componente contribui com uma linha, não quatro linhas por causa do índice.

### 41.1. Cálculo exato de \(\Theta\)

Aplicando a função de graduação do Remark 2.1 e a Definition 2.3:
- a inclinação \(-2\) não pertence a \(\Theta\), pois há uma componente racional de inclinação \(-2\);
- a inclinação \(\infty\) pertence, pois a linha de teste racional e a linha especial têm tipos opostos;
- no arco aberto de \(-2\) a \(\infty\), a amostra racional \(-1\) satisfaz a condição de graduação comum;
- no arco complementar, de \(\infty\) a \(-2\), a amostra \(-3\) não satisfaz essa condição.

Portanto,
\[
\Theta_{\mathbb Z}(C_{P_{2,-3}})
=\Theta_{\mathbb Z/2}(C_{P_{2,-3}})
=(-2,\infty].
\]
A fronteira é \(\{-2,\infty\}\). O conjunto não é excepcional: para o par de linhas de slopes distintos, um dos dois valores direcionais de \(g\) é zero. A igualdade dos dois espaços \(\Theta\) também concorda com a Proposition 2.11, pois o espaço é um intervalo.

### 41.2. Teste do preenchimento racional de slope zero

O artigo identifica \(P_{2,-3}(0)\) como soma conexa do trevo com o elo de Hopf e afirma que esse preenchimento é thin e A-link. Nosso teste usa a linha racional de preenchimento \(r(0)\), representada por \((0,0,0)\). O cálculo dá:
\[
g((0,0,0),(\infty,-1,1))=-1,\qquad
g((0,0,0),(-2,-1,0))=-1.
\]
Logo, o par é \(G\)-thin para \(G=\mathbb Z\) e para \(G=\mathbb Z/2\). Equivalentemente, \(\Theta(r(0))=\mathbb QP^1\setminus\{0\}\), e sua união com \((-2,\infty]\) cobre \(\mathbb QP^1\). As fronteiras são disjuntas, então a condição de racionalidade na fronteira comum é vazia.

O teste versionado compara o certificado do Teorema 2.14 com a Definition 2.3, nos dois grupos de coeficientes.

### 41.3. O que foi e o que não foi reconstruído

**Reconstruído a partir de dados explícitos da publicação:** slopes, tipos, graduações \(\delta_-\), line set \(\Phi\), espaço \(\Theta\), fronteira e finura do preenchimento de slope zero.

**Não reconstruído:** o diagrama imerso integral, parametrizações, sistemas locais em toda a multicurva, cadeia de Floer e os geradores individuais. O resultado computacional valida a tradução combinatória dos dados tabelados, não substitui a construção geométrica original.

Referência: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, Compositio Mathematica 160 (2024), §7.3 e Tabela 1, pp. 1510–1512; Teorema 6.16, p. 1505. DOI: https://doi.org/10.1112/S0010437X24007152.


### 41.4. Correções encontradas pela integração contínua

A primeira execução do CI revelou duas falhas nos testes de normalização, não no exemplo \(P_{2,-3}\): a expectativa de ordem cíclica para a inclinação \(-1\) estava incorreta, e a função de normalização não aceitava denominadores negativos. Corrigimos a expectativa para a ordem cíclica iniciada em \(0\), e a canonicalização passou a converter frações com denominador negativo para a forma reduzida com denominador positivo.

A execução seguinte, no commit de testes \`0b1b925bf3fcdd7c85cfb99874cccf5f907fc189\`, foi concluída com sucesso: **23 testes aprovados, 0 falhas, 0 erros**, em Python 3.12. O teste concreto de \(P_{2,-3}\) passou tanto em \(\mathbb Z\) quanto em \(\mathbb Z/2\), assim como o teste de colagem direta e o teste de regressão do Exemplo 2.17.

Workflow: \`.github/workflows/python-tests.yml\`. Esta é a primeira execução aprovada da suíte completa versionada; ela valida a implementação testada, não constitui prova independente dos teoremas matemáticos.


## 42. Tangle do nó figura-oito: \(T_{41}\)

**Correção de notação:** o artigo escreve \(T_{41}\), sem vírgula. Não se trata de um tangle com índices \(4,1\) separados; \(T_{41}\) é o tangle associado à involução forte do nó figura-oito.

### 42.1. Dados publicados e tradução \(\Phi\)

Na Tabela 1 de Kotelskiy–Watson–Zibrowius, a multicurva reduzida de Khovanov de \(T_{41}\) é:
\[
s_4(\infty):\delta_-^3+\delta_-^4,\qquad
r_1(4):\delta_-^3.
\]
Isto significa duas componentes especiais de slope \(\infty\), em graduações adjacentes 3 e 4, e uma componente racional de slope 4, na graduação 3. Como os slopes são não nulos, a regra do Teorema 6.16 não exige o deslocamento de meio grau usado para slope zero. O line set é
\[
C_{T_{41}}=\{(\infty,3,1),(\infty,4,1),(4,3,0)\}.
\]
A notação \(s_4\) codifica uma curva especial com a multiplicidade/conjugação geométrica descrita pelos autores; na tradução de line sets, o par especial é representado pelas duas linhas com as duas graduações listadas. Não inferimos multiplicidades adicionais.

### 42.2. Cálculo de \(\Theta\)

As duas linhas especiais na fibra \(\infty\) não são \(\infty\)-consistentes:
\[
g((\infty,3,1),(\infty,4,1))=1,\qquad
g((\infty,4,1),(\infty,3,1))=-1.
\]
Consequentemente, qualquer slope de teste diferente de \(\infty\) precisa comparar as duas linhas especiais de graduações distintas, o que impede a igualdade exigida na Definition 2.3. O slope \(4\) também é excluído porque há uma linha racional de mesmo slope que a linha de teste. Já em \(\infty\), a linha de teste racional tem tipo oposto às duas linhas especiais; a única comparação entre slopes distintos é com a linha racional de slope 4, e ela satisfaz a condição de graduação comum.

Logo,
\[
\Theta_{\mathbb Z}(C_{T_{41}})
=\Theta_{\mathbb Z/2}(C_{T_{41}})
=\{\infty\}.
\]
O line set não é excepcional, pois sua fibra de slope \(\infty\) falha na consistência exigida pela Definition 2.12. O mesmo cálculo funciona módulo 2: as graduações 3 e 4 continuam distintas após redução.

### 42.3. Verificação topológica e computacional

A Tabela 1 confirma \(\Theta(T_{41})=\{\infty\}\). A seção 7.6 explica que o preenchimento \(\infty\) é o nó trivial e que esse é o único preenchimento A-link. Como todo preenchimento thin é A-link, o espaço de thin fillings deve estar contido nesse singleton; a tabela confirma que contém \(\infty\), logo coincide com ele.

Foi acrescentado teste de regressão para ambos os grupos \(G=\mathbb Z,\mathbb Z/2\), verificando:
- o perfil completo por pontos de suporte e arcos abertos;
- a fronteira \(\partial\Theta=\{\infty\}\);
- a não excepcionalidade;
- a finura do preenchimento racional de slope \(\infty\);
- a não finura do preenchimento racional de slope zero.

**Limite:** o teste confirma a tradução combinatória dos dados publicados. Não reconstrói a geometria imersa, os sistemas locais nem o complexo de Khovanov completo.

Fonte: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, Compositio Mathematica 160 (2024), Tabela 1 e §7.6, pp. 1511–1517, DOI: https://doi.org/10.1112/S0010437X24007152.


### 42.4. Integração contínua

A execução 7 do workflow \`Python finite multicurve tests\`, disparada pelo commit \`5e5c58fcc2675ff42be61fbc104c850da7998120\`, foi concluída com sucesso em Python 3.12: **24 testes aprovados, 0 falhas, 0 erros**. O novo teste de \(T_{41}\) passou. Isso confirma que a implementação reproduz a classificação tabulada para os dados codificados, sem substituir a demonstração publicada nem a reconstrução geométrica das curvas.


## 43. O tangle exótico \(T_b\): reconstrução da Tabela 2

### 43.1. Dados publicados

O artigo define \(T_b\) como a soma de duas cópias de \(T_{41}\), após rotacionar uma delas por \(\pi/2\). A Tabela 2 fornece diretamente a multicurva de Khovanov:
\[
\begin{aligned}
\mathbf s_4(\infty)&:
4\,\delta_-^{11/2}+12\,\delta_-^{9/2}+8\,\delta_-^{7/2},\\
\mathbf s_4(4)&:\delta_{\mid}^{3}+\delta_{\mid}^{4},\\
\mathbf r_1(15/4)&:\delta_{\mid}^{3}.
\end{aligned}
\]
A tabela também declara \(\Theta_{\mathrm{Kh}}(T_b)=\varnothing\). O texto da seção 7.8 explica que não há preenchimento A-link porque aparecem componentes especiais em graduações adjacentes em duas inclinações distintas; portanto, também não há preenchimento thin.

### 43.2. Tradução das graduações para line sets

É necessário não misturar \(\delta_-\) e \(\delta_{\mid}\). Para inclinação positiva, a convenção estabelecida no artigo é
\[
\delta_{\mid}=\delta_- -\frac12,
\qquad\text{logo}\qquad
\delta_-=\delta_{\mid}+\frac12.
\]
Assim, as componentes especiais de slope \(4\) têm graduações absolutas \(\delta_-=7/2,9/2\), e a componente racional de slope \(15/4\) tem \(\delta_-=7/2\). As componentes especiais de slope \(\infty\) já estão expressas em \(\delta_-\): \(11/2,9/2,7/2\).

A função \(g\) no módulo trabalha com graduações inteiras. Podemos subtrair \(1/2\) de todas as graduações: a definição de thinness depende apenas de diferenças de graduação, portanto uma translação global comum não altera \(\Theta\). Após essa normalização:
\[
\begin{aligned}
C_{T_b}=\{&
(\infty,5,1),(\infty,4,1),(\infty,3,1),\\
&(4,3,1),(4,4,1),\\
&(15/4,3,0)\}.
\end{aligned}
\]
O Poincaré-polynomial da Tabela 2 registra multiplicidades \(4,12,8\) para os três níveis especiais de slope \(\infty\). O line set \(\Phi\) guarda os dados decorados distintos, não a multiplicidade de componentes geométricas coincidentes. Essa projeção é suficiente para o cálculo de \(\Theta\), mas não é uma reconstrução do multiconjunto geométrico completo.

### 43.3. Por que o espaço é vazio

Há componentes especiais em duas fibras diferentes, \(\infty\) e \(4\), e em cada uma delas aparecem graduações adjacentes. A fibra de \(\infty\) contém as graduações normalizadas \(3,4,5\); a fibra de \(4\), as graduações \(3,4\). A linha racional de slope \(15/4\) também está presente.

A avaliação direta da Definition 2.3 mostra:
- slope de teste igual a \(\infty\): falha nas comparações com a fibra especial de slope \(4\);
- slope de teste igual a \(4\): falha nas comparações com a fibra especial de slope \(\infty\);
- slope de teste \(15/4\): falha já na comparação de mesmo slope, pois a linha de teste e a linha existente são ambas racionais;
- qualquer outro slope: as diferenças de graduação impostas pelas fibras especiais adjacentes são incompatíveis, não podendo produzir um único valor comum de \(g\).

O perfil cíclico exato verifica todos os pontos do suporte e um racional em cada arco aberto. O resultado é
\[
\boxed{\Theta_{\mathbb Z}(C_{T_b})
=\Theta_{\mathbb Z/2}(C_{T_b})=\varnothing.}
\]
A redução módulo 2 não elimina a obstrução: graduações adjacentes continuam distintas em \(\mathbb Z/2\). O teste de regressão confirma o perfil vazio nos dois grupos.

### 43.4. Limites da reconstrução e auditoria da rotação

Não reconstruímos a transformação de slope da rotação isoladamente nem o processo geométrico de soma de tangles a partir dos diagramas. A identificação dos slopes \(\infty\), \(4\) e \(15/4\), assim como as graduações, vem diretamente da Tabela 2 publicada. Isso evita atribuir à rotação uma matriz de \(\mathrm{PSL}(2,\mathbb Z)\) sem ter fixado explicitamente os quatro punctures, a parametrização e a convenção de orientação.

A soma de tangles não deve ser tratada como união disjunta de line sets dos dois \(T_{41}\): a multicurva final possui os dados próprios da Tabela 2, incluindo o slope racional \(15/4\) e as graduações fracionárias. Portanto, a reconstrução acima é uma tradução dos dados finais publicados, não uma derivação independente por operação de soma.

**Classificação:** resultado publicado e reconstruído combinatoriamente; cálculo exato reproduzido pelo módulo; reconstrução geométrica da soma e da rotação permanece pendente.

Fonte: Kotelskiy, Watson e Zibrowius, *Thin Links and Conway Spheres*, Compositio Mathematica 160 (2024), Tabela 2 e §7.8, pp. 1511–1517, DOI: https://doi.org/10.1112/S0010437X24007152.


### 43.5. Integração contínua

O teste de \(T_b\) foi executado no workflow 10 do GitHub Actions, commit \`0c15496887af104010cf46dfbc641c751f845621\`: **25 testes aprovados, 0 falhas e 0 erros**, em Python 3.12. A execução confirmou o perfil vazio para \(G=\mathbb Z\) e \(G=\mathbb Z/2\). Isso valida a implementação sobre a tradução finita codificada; não é uma prova independente da construção geométrica nem dos resultados gerais do artigo.


## 44. Ação do grupo de mapeamento versus colagem Floer: distinção essencial

### 44.1. Ação de uma rotação sobre o invariante

O Teorema 5.2 de Kotelskiy–Watson–Zibrowius afirma que, para toda classe
\(\tau\in\operatorname{Mod}(S^2_4)\),
\[
\widetilde{\operatorname{Kh}}(\tau(T))
=\tau\bigl(\widetilde{\operatorname{Kh}}(T)\bigr),
\]
e a mesma naturalidade vale para \(\widetilde{\operatorname{BN}}\). A ação é, portanto, geométrica sobre as curvas na esfera quatro-pontuada, não uma operação de união de line sets.

Na parametrização pontuada usada para Khovanov, o artigo identifica
\[
\operatorname{Mod}(S^2_{4,*})\cong\operatorname{PSL}(2,\mathbb Z).
\]
A curva racional/especial de slope \(p/q\) é obtida da curva de slope zero pela matriz
\[
A=\begin{pmatrix}q&r\\p&s\end{pmatrix},
\qquad qs-pr=1.
\]
Logo, se uma transformação \(\tau\) estiver representada por
\(M=\begin{pmatrix}a&b\\c&d\end{pmatrix}\), sua ação na inclinação projetiva é
\[
\frac pq\longmapsto\frac{cq+dp}{aq+bp}
\]
quando se usa a convenção de vetores-coluna \((q,p)^T\) e \(M(q,p)^T\). Essa expressão é apenas a regra matricial geral; ainda não identifica qual \(M\) representa a rotação do diagrama \(T_{41}\) usada na construção de \(T_b\).

### 44.2. A operação de espelho no teorema de colagem é outra

Não confundir a rotação da construção de \(T_b\) com o mapa \(\mathfrak m\) que aparece no teorema de colagem. No Teorema 5.8 e no Lema 5.9, o primeiro tangle é substituído por seu espelho com orientação de todas as componentes invertida. O mapa \(\mathfrak m\) é a involução da esfera quatro-pontuada que fixa os quatro punctures ponto a ponto, preserva os arcos parametrizantes como conjuntos e troca frente e verso. O artigo afirma
\[
\widetilde{\operatorname{Kh}}(T_1^*)=
\mathfrak m\bigl(\widetilde{\operatorname{Kh}}(T_1)\bigr)
\]
a menos de deslocamento bigradado apropriado. A operação induz, na convenção de inclinações do artigo, o espelhamento \(s\mapsto -s\).

Para a colagem que produz um link \(L=T_1\cup T_2\), o Teorema 5.8 fornece
\[
\widetilde{\operatorname{Kh}}(L)\otimes V
\cong
\operatorname{HF}\!\left(
\mathfrak m(\widetilde{\operatorname{Kh}}(T_1)),
\widetilde{\operatorname{Kh}}(T_2)
\right),
\]
com \(V\) bidimensional e suportado em \(\delta=1/2\). Isso é um emparelhamento Floer entre duas multicurvas, não uma fórmula para a multicurva de um tangle obtido por soma.

### 44.3. Consequência metodológica para \(T_b\)

Há, portanto, três operações que precisam permanecer separadas:
1. **Ação de mapping class** sobre um tangle: transforma a multicurva pelo Teorema 5.2.
2. **Espelho/orientação reversa**: aparece na colagem de tangles para formar um link, por meio de \(\mathfrak m\).
3. **Soma de tangles que produz \(T_b\)**: exige especificar a operação topológica e sua identificação de fronteira antes de transportar a multicurva.

A afirmação de §7.8 e o diagrama de \(T_b\) identificam sua construção por soma e rotação, mas não autorizam substituir essa construção por \(\mathfrak m\), nem permitem somar os line sets. A Tabela 2 permanece a fonte direta dos dados finais de \(\widetilde{\operatorname{Kh}}(T_b)\).

**Resultado desta etapa:** a naturalidade sob mapping classes e a fórmula de gluing foram identificadas com precisão; a matriz da rotação concreta e a derivação da multicurva de \(T_b\) a partir de duas cópias de \(T_{41}\) continuam em aberto. Não se registra uma matriz como fato até fixar a identificação dos punctures, os arcos parametrizantes e a orientação do diagrama.

Referências primárias: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Teorema 5.2, Teorema 5.8, Lema 5.9, Definição 1.11 e §7.8, DOI: https://doi.org/10.1112/S0010437X24007152.


## 45. Recuperação da transformação projetiva efetiva a partir de \(T_{41}\) e \(T_b\)

### 45.1. Dados observados

A Tabela 1 fornece para \(T_{41}\) o suporte de slopes
\[
S(T_{41})=\{\infty,4\},
\]
com componente especial em \(\infty\) e componente racional em \(4\). A Tabela 2 fornece para \(T_b\)
\[
S(T_b)=\left\{\infty,4,\frac{15}{4}\right\}.
\]
A construção textual de §7.8 diz que \(T_b\) é a soma de duas cópias de \(T_{41}\), após uma rotação de \(\pi/2\) de uma delas.

Uma leitura estrutural compatível com os suportes é que a cópia não transformada contribua com \(\{\infty,4\}\), enquanto a outra cópia, depois da identificação de fronteira relevante à soma, transporte os slopes
\[
\infty\mapsto4,\qquad 4\mapsto\frac{15}{4}.
\]
A sobreposição no slope \(4\) explica por que o suporte final tem três, e não quatro, inclinações distintas. Essa leitura é uma inferência a partir dos suportes; a atribuição de cada componente à cópia de origem ainda requer o diagrama detalhado e a convenção de colagem.

### 45.2. Cálculo da única transformação em \(\mathrm{PSL}(2,\mathbb Z)\) compatível com esses dois dados

Escreva a ação de uma matriz
\[
M=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\qquad ad-bc=1,
\]
sobre o vetor-coluna primitivo \((q,p)^T\), cuja inclinação é \(p/q\). A transformação é
\[
f_M(x)=\frac{c+dx}{a+bx}.
\]
As condições inferidas dos slopes são
\[
f_M(\infty)=\frac db=4,\qquad
f_M(4)=\frac{c+4d}{a+4b}=\frac{15}{4}.
\]
Uma solução inteira com determinante \(1\) é
\[
\boxed{M_{\mathrm{ef}}=
\begin{pmatrix}0&1\\-1&4\end{pmatrix}},
\qquad \det M_{\mathrm{ef}}=1.
\]
De fato,
\[
f_{M_{\mathrm{ef}}}(x)=4-\frac1x,
\quad
f_{M_{\mathrm{ef}}}(\infty)=4,
\quad
f_{M_{\mathrm{ef}}}(4)=\frac{15}{4}.
\]
As imagens vetoriais também conferem:
\[
(0,1)^T\mapsto(1,4)^T,\qquad
(1,4)^T\mapsto(4,15)^T.
\]
Os vetores de cada par são primitivos e a matriz preserva o determinante, como deve ocorrer para uma ação de \(\mathrm{PSL}(2,\mathbb Z)\).

Na convenção usual \(S=\begin{psmallmatrix}0&-1\\1&0\end{psmallmatrix}\), \(T=\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}\), temos
\[
M_{\mathrm{ef}}=-ST^{-4},
\]
e o sinal global é irrelevante em \(\mathrm{PSL}(2,\mathbb Z)\). Portanto, o transporte efetivo pode ser escrito como a composição de uma inversão de slope com quatro twists, segundo essa convenção.

### 45.3. O que foi e o que não foi demonstrado

**Demonstrado algebricamente:** a matriz \(M_{\mathrm{ef}}\) tem determinante \(1\) e realiza exatamente as duas correspondências projetivas inferidas. A fórmula de ação é compatível com a convenção de vetores-coluna previamente fixada.

**Inferência geométrica plausível:** \(M_{\mathrm{ef}}\) é a identificação projetiva efetiva que leva os slopes da segunda cópia aos slopes observados em \(T_b\).

**Ainda não demonstrado:** que \(M_{\mathrm{ef}}\) seja a rotação plana de \(\pi/2\) isoladamente. Uma rotação euclidiana simples do plano de cobertura teria matriz de rotação e ação de slope diferente. O mapa recuperado pode incluir a reparametrização da fronteira usada na soma de tangles. Tampouco a matriz, por si só, determina os shifts absolutos de \(\delta\), os sistemas locais ou as multiplicidades dos componentes.

A condição de unicidade deve ser lida com cuidado: os dois pares de slopes, junto com a exigência de uma matriz inteira de determinante \(1\), produzem a matriz acima na convenção adotada; não provam que essa seja a identificação topológica escolhida pelos autores. Para fechar essa identificação é necessário acompanhar os quatro endpoints e os arcos parametrizantes no diagrama de soma.

**Conclusão da etapa:** recuperamos um candidato exato e verificável para o transporte projetivo efetivo,
\[
\boxed{x\longmapsto4-\frac1x},
\]
que envia os slopes da cópia \(\{\infty,4\}\) para \(\{4,15/4\}\). A identificação com a rotação geométrica permanece como questão aberta, sem confundir compatibilidade numérica com prova topológica.

Fontes: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Tabela 1, Tabela 2 e §7.8, DOI: https://doi.org/10.1112/S0010437X24007152.


## 46. Fatoração elementar do transporte projetivo efetivo

### 46.1. Convenção e fatoração

Mantemos vetores-coluna \((q,p)^T\), inclinação \(p/q\), e a ação
\[
\begin{pmatrix}a&b\\c&d\end{pmatrix}(q,p)^T
=(aq+bp,cq+dp)^T.
\]
A matriz recuperada na etapa 45 é
\[
M_{\mathrm{ef}}=\begin{pmatrix}0&1\\-1&4\end{pmatrix}.
\]
Com os geradores
\[
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\]
temos
\[
T^{-4}=\begin{pmatrix}1&-4\\0&1\end{pmatrix},
\qquad
ST^{-4}=\begin{pmatrix}0&1\\1&-4\end{pmatrix}
=-M_{\mathrm{ef}}.
\]
Como \(M\) e \(-M\) definem a mesma classe em \(\mathrm{PSL}(2,\mathbb Z)\),
\[
\boxed{[M_{\mathrm{ef}}]=[ST^{-4}].}
\]
A ordem é importante: a convenção é produto matricial da direita para a esquerda, logo \(T^{-4}\) atua primeiro e \(S\) depois.

### 46.2. Ação em inclinações

A transformação induzida é
\[
f(x)=4-\frac1x.
\]
Alguns valores de controle:
\[
\begin{array}{c|cccccc}
x&0&\infty&4&1&-1&1/2\\ \hline
f(x)&\infty&4&15/4&3&5&2
\end{array}
\]
Em particular,
\[
\infty\mapsto4,\qquad4\mapsto15/4,
\]
como requerido pela correspondência projetiva inferida dos suportes das Tabelas 1 e 2. O fato de \(0\mapsto\infty\) fornece uma previsão adicional que pode ser confrontada com uma identificação geométrica explícita, caso se obtenha a parametrização da fronteira.

### 46.3. Relação com a rotação de \(\pi/2\)

O gerador \(S\) tem ação \(x\mapsto-1/x\), enquanto \(T^{-4}\) tem ação \(x\mapsto x-4\). Portanto \(ST^{-4}\) não é simplesmente a rotação \(S\): inclui quatro twists antes da troca de direções. Isso é compatível com a possibilidade de que a identificação de fronteira da soma incorpore uma mudança de parametrização adicional, mas não demonstra que ela o faça.

A Figura 1 do artigo descreve a convenção geral de colagem: \(T_2\) é girado em torno do eixo vertical para obter a decomposição do mesmo link. A frase de §7.8 sobre \(T_b\), porém, não fornece uma matriz, uma palavra em geradores nem uma identificação pontuada explícita. Assim, não podemos identificar automaticamente a rotação geométrica com \(S\), nem afirmar que \(T^{-4}\) seja parte da rotação física. A fatoração acima é da transformação projetiva efetiva inferida, não da rotação isolada.

### 46.4. Estado lógico

- **Provado por cálculo:** \(M_{\mathrm{ef}}\in\mathrm{SL}(2,\mathbb Z)\), \([M_{\mathrm{ef}}]=[ST^{-4}]\), e as imagens de \(0,\infty,4,1,-1,1/2\) listadas acima.
- **Compatível com os dados:** o transporte de \(\{\infty,4\}\) para \(\{4,15/4\}\).
- **Em aberto:** identificar os quatro punctures, a base de arcos e o caminho de twists no diagrama de \(T_b\); verificar a ação em todas as componentes, não apenas nos slopes.
- **Não deduzido:** shifts de \(\delta\), sistemas locais, multiplicidades e a operação completa de soma de multicurvas.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Figura 1 e §7.8, DOI: https://doi.org/10.1112/S0010437X24007152.


## 47. Parametrização apontada e correção da ação intermediária

### 47.1. A estrutura pontuada é essencial

A seção 5.1 define o objeto de Khovanov como um *pointed Conway tangle*: além dos quatro extremos, escolhe-se um extremo distinguido \(\ast\). A classificação geométrica usa \(S^2_{4,\ast}\), com esse puncture especial. Diferentemente de \(\operatorname{HFT}\), a parametrização de \(\widetilde{\operatorname{Kh}}\) utiliza dois arcos pontilhados, não quatro; as curvas não compactas podem terminar apenas nos três punctures não especiais. No recobrimento \(\mathbb R^2\setminus\mathbb Z^2\), o puncture especial é representado por quadrados marcados e os outros três por pontos marcados.

A seção 5.3 identifica explicitamente
\[
\operatorname{Mod}(S^2_{4,\ast})\cong\operatorname{PSL}(2,\mathbb Z)
\]
como o grupo das classes que fixam o puncture especial. Essa é a ação matricial que parametriza slopes e curvas racionais/especiais. O artigo enuncia o Teorema 5.2 com a notação \(\operatorname{Mod}(S^2_4)\), mas, para a descrição por slopes em §5.3, a versão pontuada e o estabilizador de \(\ast\) são os dados inequívocos.

Consequência para \(T_b\): antes de atribuir a matriz \(M_{\rm ef}\) à rotação de uma cópia de \(T_{41}\), é necessário identificar qual extremo é \(\ast\) em cada cópia e verificar se a rotação/colagem transporta esse extremo ao extremo distinguido da parametrização final. Se não o fizer, não temos uma ação direta do estabilizador pontuado na mesma coordenada; será preciso compor a rotação com uma reidentificação que restaure o apontamento.

### 47.2. Correção de uma ação intermediária na seção 46

Há uma correção algébrica necessária na explicação verbal da seção 46. Mantendo a convenção
\[
M=\begin{pmatrix}a&b\\c&d\end{pmatrix},
\qquad x\longmapsto\frac{c+dx}{a+bx},
\]
e os geradores
\[
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\]
as ações individuais são
\[
S(x)=-\frac1x,\qquad T(x)=\frac{x}{1+x},
\qquad T^{-4}(x)=\frac{x}{1-4x}.
\]
Portanto não é correto dizer que \(T^{-4}\) age por \(x\mapsto x-4\) nesta convenção. A composição correta, com produto matricial da direita para a esquerda, é
\[
S(T^{-4}(x))
=-\frac{1-4x}{x}
=4-\frac1x.
\]
E, de fato,
\[
ST^{-4}
=\begin{pmatrix}0&-1\\1&-4\end{pmatrix}
=-\begin{pmatrix}0&1\\-1&4\end{pmatrix}
=-M_{\rm ef}.
\]
Assim, a fatoração em \(\operatorname{PSL}(2,\mathbb Z)\) continua correta; corrige-se apenas a descrição da ação intermediária de \(T^{-4}\). O sinal global não altera a classe projetiva.

### 47.3. O que a fonte permite concluir sobre a rotação

A Figura 1 e a definição de colagem mostram \(T_2\) girado em torno do eixo vertical para formar a decomposição do link. Já §7.8 afirma que \(T_b\) é a soma de duas cópias de \(T_{4_1}\), após girar uma delas por \(\pi/2\). A fonte não fornece, nessa passagem, a identificação do extremo distinguido antes/depois da rotação nem a palavra de Dehn twists da parametrização pontuada.

Logo, os dados publicados sustentam a existência da operação geométrica de rotação e da soma, mas não identificam por si só a rotação com \(ST^{-4}\). A matriz da etapa 45 permanece uma transformação efetiva inferida dos slopes, não uma reconstrução topológica da rotação.

### 47.4. Estado e tarefas verificáveis

- **Fonte textual confirmada:** §5.1–5.3 descreve o pointed Conway tangle, o puncture especial, os dois arcos parametrizantes e \(\operatorname{Mod}(S^2_{4,\ast})\cong\operatorname{PSL}(2,\mathbb Z)\).
- **Correção matemática:** \(T^{-4}(x)=x/(1-4x)\), e \(S\circ T^{-4}(x)=4-1/x\).
- **Ainda em aberto:** identificar o extremo especial no diagrama de \(T_{4_1}\), seguir sua imagem na rotação de \(\pi/2\), e obter a identificação pontuada induzida pela soma.
- **Não autorizado pelos dados atuais:** concluir que a rotação geométrica isolada seja \(ST^{-4}\), ou inferir shifts absolutos e multiplicidades a partir da ação nos slopes.

Fonte primária: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, §§5.1–5.3 e 7.8, DOI: https://doi.org/10.1112/S0010437X24007152.


## 48. Limites documentais da reconstrução do apontamento em \(T_b\)

### 48.1. O que as figuras do artigo mostram — e o que não mostram

A auditoria direta de §§5.1–5.3, §7.8 e das figuras relevantes estabelece:

1. §5.1 define um Conway tangle apontado como um tangle com um extremo distinguido \(\ast\).
2. A parametrização de \(\widetilde{\mathrm{Kh}}\) é dada por dois arcos pontilhados na esfera de quatro punctures; o puncture especial é tratado de modo diferente dos outros três no recobrimento.
3. A Figura 13 ilustra essa parametrização e os invariantes do tangle \(P_{2,-3}\), não de \(T_{4_1}\).
4. A Tabela 1 lista os dados de \(\widetilde{\mathrm{Kh}}(T_{4_1})\), mas não fornece, junto a essa entrada, um diagrama do tangle com o extremo \(\ast\) e os dois arcos parametrizantes identificados.
5. §7.8 diz que \(T_b\) é a soma de duas cópias de \(T_{4_1}\), após girar uma delas por \(\pi/2\), mas não especifica nessa passagem a bijeção dos quatro extremos, o transporte do extremo distinguido ou a palavra de mapping class da parametrização.

Portanto, não é legítimo tomar a Figura 13 como desenho de \(T_{4_1}\), nem atribuir ao puncture especial uma posição visual que a fonte não dá para esse tangle. Para reconstruir a ação pontuada, será necessário obter o diagrama original usado no cálculo de \(T_{4_1}\), ou uma descrição independente e inequívoca da forte inversão e da identificação da fronteira.

### 48.2. Cuidado com a notação do grupo de mapping classes

O Teorema 5.2 escreve literalmente \(\operatorname{Mod}(S^2_4)\), enquanto a construção da multicurva é descrita na superfície \(S^2_{4,\ast}\) e a parametrização distingue um puncture. A Remark 5.3 acrescenta que, sobre \(\mathbb F_2\), o extremo distinguido só intervém na segunda etapa da construção; fora da característica 2, também afeta a primeira etapa por meio das escolhas de isomorfismo e sinais.

Assim, a formulação segura é: o teorema afirma naturalidade sob a ação indicada pelos autores como \(\operatorname{Mod}(S^2_4)\); a construção de Khovanov continua dependente do apontamento em sua parametrização/identificação. Não substituímos a notação publicada por um estabilizador pontuado sem explicitar a convenção de grupo adotada.

### 48.3. Separação entre três operações

É necessário distinguir:

- **Rotação física usada para formar \(T_b\):** a operação de \(\pi/2\) mencionada em §7.8.
- **Identificação da fronteira:** a correspondência entre os quatro extremos e a parametrização padrão da esfera, incluindo os dois arcos e a escolha do extremo especial.
- **Ação projetiva efetiva inferida:** a classe de matriz \(M_{\rm ef}\), que envia \(\infty\mapsto4\) e \(4\mapsto15/4\) no suporte observado.

A igualdade entre a terceira operação e a composição das duas primeiras ainda não foi provada. A soma de tangles tampouco autoriza unir diretamente os line sets: o teorema de colagem de Khovanov usa o espelho do primeiro tangle, com orientações invertidas, e Floer Lagrangiano das multicurvas.

### 48.4. Próximo dado necessário

A próxima busca documental deve se concentrar na referência primária dos cálculos de \(T_{4_1}\) citada pelos autores para a Tabela 1 (KWZ21a) e nos dados brutos/orientações ali indicados. O objetivo é recuperar: (i) o diagrama de tangle escolhido pela forte inversão; (ii) o extremo distinguido; (iii) a orientação das duas componentes; (iv) a parametrização dos quatro extremos. Sem esses dados, a reconstrução geométrica de \(ST^{-4}\) permanece indeterminada.

**Estado:** limite documental demonstrado a partir do artigo de 2024; nenhuma nova identificação topológica foi alegada.

Fonte: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, §§5.1–5.3, §7.8, Tabela 1 e Figuras 13; DOI https://doi.org/10.1112/S0010437X24007152.


## 49. Recuperação efetiva de KWZ21a: diagramas, códigos de entrada e orientações

### 49.1. Fonte primária localizada

A referência [KWZ21a] da bibliografia de *Thin Links and Conway Spheres* aponta para a base pública kht++/examples/ThinLinksAndConwaySpheres, que contém páginas específicas para T_4_1 e T_b. As páginas exibem o diagrama SVG, a palavra/código de entrada do tangle, os dados de orientação e as saídas de multicurvas calculadas pelo kht++.

- Índice: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- T_4_1: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- T_b: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

Isso corrige o limite documental enunciado na seção 48: não é verdade que a base não tenha diagrama para T_4_1. A página de T_4_1 inclui uma imagem SVG e a entrada
\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0}
\]
seguida pelos dados \(\texttt{,1,0}\). A página de T_b inclui sua própria imagem SVG e
\[
\texttt{l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2}
\]
seguida por \(\texttt{,1,1}\).

### 49.2. O que os campos de orientação significam

A documentação do kht++ para a opção de orientação superior explica que o vetor de orientação é aplicado aos extremos superiores do tangle. A opção de exemplo r1 com orientação 1,1 adiciona uma cup no topo e produz dois extremos superiores orientados para cima. Portanto, os campos após a vírgula são dados de orientação dos extremos superiores, não rótulos de slopes nem uma descrição direta do puncture especial.

Aplicação aos registros:
- T_4_1: ,1,0;
- T_b: ,1,1.

A diferença é observável e deve ser preservada em qualquer reprodução. Não é possível, apenas com esses dois bits, identificar qual dos quatro extremos é o especial \(\ast\), nem deduzir a identificação dos arcos pontilhados.

### 49.3. Saídas independentes do kht++

Na página T_4_1, a saída \(\widetilde{\mathrm{Kh}}\) apresenta três componentes:
\[
r(4)\text{ em }\delta_{\mid}=5/2,\quad
s_4(\infty)\text{ em }\delta_-=3,\quad
s_4(\infty)\text{ em }\delta_-=4,
\]
com polinômios de Poincaré associados \(q^{84/5}\), \(q^{18}\) e \(q^{12}\), respectivamente. Isso confirma diretamente o suporte usado na Tabela 1.

Na página T_b, a saída \(\widetilde{\mathrm{Kh}}\) enumera as componentes e seus dados de graduação. Os registros de c0 incluem componentes especiais em slope infinito, e componentes adicionais em slopes 15/4 e 4; os dados coincidem com a estrutura resumida na Tabela 2. As opções c0, c2, c3, c5, c7, c11 são variantes de apresentação/otimização do cálculo, não tangles diferentes. Não se deve somar suas listas como se fossem saídas independentes.

### 49.4. Consequência para a reconstrução

Agora dispomos dos diagramas de entrada e dos códigos de tangle efetivamente usados pelo cálculo. O próximo trabalho concreto é decodificar a convenção dos símbolos r_i,l_i,x_i,y_i,u_i na documentação do kht++, extrair a ordem dos quatro extremos e cruzamentos, e comparar os dois diagramas após a rotação física de \(\pi/2\). Só então será possível acompanhar o extremo especial e testar a identificação de fronteira.

A matriz projetiva M_ef continua uma inferência de suporte. Os códigos de entrada, por si sós, ainda não demonstram ST^{-4} como a classe geométrica induzida pela rotação/colagem.

### 49.5. Correção do registro anterior

A seção 48 dizia que a fonte não fornecia um diagrama de T_4_1. A formulação correta é: o artigo de 2024 não o reproduz junto à entrada da Tabela 1, mas a base de dados [KWZ21a] contém uma página de T_4_1 com SVG e código de entrada. A seção 48 deve ser lida com esta correção documental.

Fontes: KWZ21a, base kht++; documentação da opção de orientação do kht++; Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Tabela 1 e §7.8.


## 50. Gramática dos códigos kht++ e distinção entre soma computacional e soma de §7.8

### 50.1. Gramática documentada

A documentação oficial de entrada do kht++ define a apresentação Morse do tangle como uma sequência de fatias elementares, em ordem de cima para baixo. Cada fatia é codificada por uma letra e um índice:
- x_i: cruzamento, com o ramo superior vindo do canto superior esquerdo;
- y_i: cruzamento, com o ramo superior vindo do canto superior direito;
- l_i: cap orientado à esquerda;
- r_i: cap orientado à direita;
- u_i: cup.

O índice i é o índice da haste à esquerda na fatia, contado da esquerda e começando em zero. Os códigos são separados por pontos. A linha após a vírgula registra as orientações dos extremos superiores, da esquerda para a direita, com 1 para cima e 0 para baixo.

Fonte documental: https://cbz20.raspberryip.com/code/khtpp/docs/Input.html

### 50.2. Aplicação aos códigos de T41 e Tb

A entrada de T41 é
\[
r_1\,y_0\,y_2\,l_4\,y_3\,y_3\,y_2\,y_2\,y_2\,u_1\,y_1\,y_1\,u_0,
\]
com vetor de orientação superior (1,0).

A entrada de Tb é
\[
l_1\,r_3\,y_2\,x_0\,y_2\,y_1\,y_1\,y_1\,y_2\,y_2\,x_0\,u_1\,l_2\,x_1\,y_3\,y_3\,y_2\,y_2\,y_2\,x_1\,y_3\,y_3\,u_4\,u_2,
\]
com vetor de orientação superior (1,1).

A leitura das palavras mostra que são apresentações Morse distintas; não é lícito identificar a segunda como uma simples rotação textual da primeira. Para estabelecer equivalência geométrica ou a identificação de fronteira, ainda precisamos reconstruir as curvas e os extremos da apresentação, respeitando a convenção de fatias.

### 50.3. Cuidado com o comando --sum

A documentação da opção --sum <s1>:<s2> diz explicitamente que ela calcula a soma de dois Conway tangles obtida empilhando o primeiro sobre o segundo. A opção recebe arquivos de curvas previamente calculadas e aplica a operação de colagem correspondente a esse empilhamento.

Isso não é, sem uma identificação adicional, a operação específica de §7.8 que descreve Tb como soma de duas cópias de T41, com uma delas girada por π/2. Logo, não podemos usar a semântica de --sum para afirmar que o programa aplicou exatamente a rotação descrita no artigo. Tampouco podemos inferir a matriz ST^{-4} apenas do nome da operação.

Fonte documental: https://cbz20.raspberryip.com/code/khtpp/docs/main_8cpp.html

### 50.4. Consequência metodológica

A gramática agora está decodificada, mas a correspondência geométrica dos quatro extremos ainda não. O próximo cálculo deve:
1. reconstruir os diagramas de T41 e Tb a partir das fatias;
2. identificar a ordem dos extremos nas duas apresentações;
3. determinar a bijeção de fronteira compatível com a rotação de π/2;
4. acompanhar o extremo especial e os dois arcos parametrizantes;
5. só então calcular a ação em slopes e compará-la com x ↦ 4 − 1/x.

Estado: gramática documentada e códigos transcritos; identificação pontuada e matriz geométrica permanecem em aberto.

Fontes: documentação kht++, Input e main.cpp; Kotelskiy–Watson–Zibrowius, §7.8.


## 51. Reconstrução combinatória de cortes e componentes de fronteira de T41 e Tb

### 51.1. Auditoria direta da implementação

A leitura do código-fonte upstream cbz20/khtpp, arquivo sources/modules/Tangles.cpp, no construtor Tangle::Tangle(std::string, std::vector<bool>, bool), permite fixar sem ambiguidade as transições dos vetores de orientação entre cortes horizontais:

- x_i e y_i: trocam as entradas nas posições i e i+1;
- l_i: inserem o par (0,1) na posição i do corte inferior;
- r_i: inserem o par (1,0) na posição i do corte inferior;
- u_i: exigem orientações opostas nas posições i,i+1 do corte superior e removem esse par.

A documentação oficial também estabelece que as fatias são lidas de cima para baixo e que o vetor depois da vírgula dá as orientações dos extremos superiores, da esquerda para a direita. A implementação oferece uma correção automática se uma fatia u encontra orientações incompatíveis; nenhuma correção foi necessária nas duas entradas aqui auditadas.

Fontes:
- https://github.com/cbz20/khtpp/blob/a8be0afe9d8e80396449eeb891930b62f47a0cf8/sources/modules/Tangles.cpp
- https://cbz20.raspberryip.com/code/khtpp/docs/Input.html

### 51.2. Rastreamento exato dos cortes

Para T41, palavra
\[
r_1.y_0.y_2.l_4.y_3.y_3.y_2.y_2.y_2.u_1.y_1.y_1.u_0
\]
e corte superior (1,0), a sequência de larguras dos cortes é
\[
(2,4,4,4,6,6,6,6,6,6,4,4,4,2),
\]
e o corte inferior termina em (0,1).

Para Tb, palavra
\[
l_1.r_3.y_2.x_0.y_2.y_1.y_1.y_1.y_2.y_2.x_0.u_1.l_2.x_1.y_3.y_3.y_2.y_2.y_2.x_1.y_3.y_3.u_4.u_2
\]
e corte superior (1,1), a sequência de larguras é
\[
(2,4,6,6,6,6,6,6,6,6,6,6,4,6,6,6,6,6,6,6,6,6,6,4,2),
\]
e o corte inferior termina em (1,1).

Essas sequências foram calculadas pela aplicação literal das transições acima. Todos os índices são válidos; as duas fatias u de T41 e as duas de Tb removem pares de orientações opostas.

### 51.3. Componentes de fronteira

Foi construído um grafo de conectividade dos fios, ignorando apenas a informação de cruzamento alto/baixo quando se calcula a conectividade dos extremos. Em cada cruzamento, as duas posições adjacentes são permutadas; l/r cria um arco no corte inferior; u une um par no corte superior.

O resultado da conectividade de fronteira é:

\[
\begin{array}{c|c}
T_{4_1}&\{\{\mathrm{top}_0,\mathrm{top}_1\},
\{\mathrm{bottom}_0,\mathrm{bottom}_1\}\}\\[2pt]
T_b&\{\{\mathrm{top}_0,\mathrm{bottom}_0\},
\{\mathrm{top}_1,\mathrm{bottom}_1\}\}
\end{array}
\]

Portanto, nas apresentações fornecidas, T41 tem os dois extremos superiores pareados entre si e os dois inferiores pareados entre si; Tb tem dois fios que conectam cada extremo superior ao inferior correspondente. Esse dado é uma consequência combinatória das palavras e das regras locais do código, não uma identificação da rotação ou do puncture especial.

### 51.4. Código reprodutível e testes

Foi acrescentado o módulo independente codigo/khtpp_morse/trace_morse.py, com:
- parser de palavras Morse;
- validação dos índices;
- transição de orientações em cada fatia;
- rastreamento da conectividade dos quatro extremos;
- testes específicos para T41 e Tb e testes de entradas inválidas.

O módulo não calcula invariantes de Khovanov, isotopias, arcos parametrizantes ou a classe de mapping class. Em particular, não prova que a soma de tangles induz x ↦ 4 − 1/x.

Arquivos:
- codigo/khtpp_morse/trace_morse.py
- codigo/khtpp_morse/test_trace_morse.py
- codigo/khtpp_morse/README.md

A workflow de Python foi ampliada para executar também esses testes. A execução CI foi iniciada no push do commit 576349f277af623f7d3312140651461b88d61990; seu resultado deve ser registrado após a conclusão.

### 51.5. Consequência matemática e próxima tarefa

A diferença entre os pareamentos de fronteira de T41 e Tb é um dado novo que deve ser explicado pela construção de soma e pela rotação, não ocultado. O próximo passo é comparar a rotação geométrica do diagrama de T41 com a palavra Morse de Tb, permitindo isotopias de apresentação e a identificação correta dos extremos. Precisamos determinar a bijeção de fronteira que transforma os dois arcos de cada apresentação nos arcos parametrizantes comuns. Somente então se pode calcular a ação em slopes e testar a matriz efetiva.

Estado: cortes e pareamentos de fronteira reconstruídos combinatoriamente; identificação geométrica da soma, puncture especial e ação projetiva ainda em aberto.


### 51.6. CI: resultado confirmado

A execução GitHub Actions do push que atualizou a workflow concluiu com sucesso:
- Run: 49415184387
- URL: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49415184387
- Suíte de finura de multicurvas: 25 testes aprovados.
- Suíte Morse kht++: 4 testes aprovados.
- Total: 29 testes, zero falhas e zero erros.

Os logs foram consultados diretamente; ambos os comandos unittest terminaram com OK. A advertência de depreciação de Node 20 refere-se às actions de checkout/setup-python e não afetou a execução.


## 52. Rotação de §7.8 e fatoração projetiva: separação entre o que a fonte diz e o que os slopes determinam

### 52.1. Precisão na descrição geométrica

A leitura direta de §7.8 do artigo estabelece literalmente que \(T_b\) é obtido pela soma de duas cópias de \(T_{4_1}\), depois de girar uma delas por \(\pi/2\). A convenção geral de colagem de tangles é ilustrada na Figura 1: a decomposição é realizada identificando as fronteiras após uma rotação de um dos tangles em torno do eixo vertical. Isso é uma operação de colagem tridimensional de Conway tangles, não uma simples rotação textual da palavra Morse.

Referências:
- §7.8, linhas 1740–1743 da versão HTML: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8
- Figura 1 e convenção de colagem, linhas 593–606 da mesma fonte.

A rotação euclidiana do desenho projetado e a identificação da esfera de fronteira devem ser mantidas conceitualmente separadas. A figura do artigo fornece a convenção de colagem; não fornece, por si só, a identificação marcada dos quatro punctures necessária para escrever uma matriz em uma base escolhida.

### 52.2. O que a ação projetiva candidata faz

Mantendo a convenção de vetores-coluna \((q,p)^T\), slope \(x=p/q\) e ação
\[
f_M(x)=\frac{c+dx}{a+bx},
\]
a matriz candidata da seção 45 é
\[
M_{\mathrm{ef}}=\begin{pmatrix}0&1\\-1&4\end{pmatrix},
\qquad \det M_{\mathrm{ef}}=1,
\]
e portanto
\[
f_{\mathrm{ef}}(x)=4-\frac1x.
\]
Ela satisfaz
\[
f_{\mathrm{ef}}(\infty)=4,\qquad
f_{\mathrm{ef}}(4)=\frac{15}{4}.
\]
Entre matrizes inteiras de determinante \(+1\), essas duas condições fixam \(M_{\mathrm{ef}}\) até sinal global: escrevendo \(d=4b\) e \(a=4k\), a condição da segunda imagem reduz o determinante a \(b(k+b)=1\), o que força \(b=1,k=0\), ou a matriz oposta.

### 52.3. Fatoração e interpretação limitada

Com
\[
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\]
temos
\[
M_{\mathrm{ef}}=-ST^{-4}.
\]
O sinal é irrelevante em \(PSL(2,\mathbb Z)\). Essa fatoração separa algebricamente uma transformação do tipo \(S\), associada à troca dos dois slopes coordenados, e quatro potências negativas da transformação elementar \(T\).

Mas esta é, por enquanto, uma fatoração algébrica da matriz inferida. Não demonstramos que a rotação física de \(\pi/2\) represente \(S\) na parametrização concreta da Figura 1, nem que o termo \(T^{-4}\) seja uma torção efetivamente presente na identificação da fronteira. Para fazer essa afirmação, ainda precisamos fixar os arcos parametrizantes, a orientação da esfera e a correspondência puncture a puncture.

### 52.4. Correção de linguagem e estado

A descrição anterior como “rotação euclidiana do diagrama” era imprecisa. A formulação segura é: o artigo prescreve uma rotação de um Conway tangle por \(\pi/2\) no contexto de uma soma/colagem de tangles; a Figura 1 ilustra a identificação de fronteira por rotação em torno do eixo vertical. A realização da ação marcada em \(S^2_4\) ainda deve ser reconstruída.

**Conclusão:** \(M_{\mathrm{ef}}\) é unicamente determinada pelos dois pares de slopes sob a hipótese de ação por \(SL(2,\mathbb Z)\), mas sua identificação com a classe geométrica específica da colagem continua não provada. Nenhuma alteração é feita nas conclusões sobre \(\Theta_{\mathrm{Kh}}(T_b)=\varnothing\), que vêm diretamente da Tabela 2 e do cálculo já testado.

Fontes: Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, Figura 1, §7.8 e Tabela 2.


## 53. Parametrização de \(S^2_4\), convenção de slopes e teste da rotação-padrão

### 53.1. O que a parametrização realmente fixa

A Seção 3.1 do artigo fixa uma parametrização auxiliar da esfera quatro-puncturada por quatro arcos embutidos que conectam as extremidades do tangle. A construção do invariante depende dessa parametrização; as curvas são consideradas em posição mínima em relação aos arcos. O artigo afirma ainda que adicionar twists às extremidades corresponde à ação natural de \(\operatorname{Mod}(S^2_4)\) sobre as curvas.

Na Seção 5.1, a convenção é refinada para \(S^2_{4,*}\), com um puncture especial marcado. O artigo identifica
\[
\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z)
\]
e, para \(p/q\), escolhe uma matriz
\[
A=\begin{pmatrix}q&r\\p&s\end{pmatrix},
\qquad qs-pr=1,
\]
que leva a curva de slope zero à curva de slope \(p/q\). Portanto, para uma coluna de direção \((q_0,p_0)^T\), a ação induzida é
\[
(q_0,p_0)^T\longmapsto
(q q_0+r p_0,\;p q_0+s p_0)^T,
\]
e, na coordenada \(x=p_0/q_0\),
\[
x\longmapsto\frac{p+s x}{q+r x}.
\]
Essa fórmula coincide com a convenção matricial já adotada no nosso diário, desde que se identifique \(a=q,b=r,c=p,d=s\).

Fontes: Kotelskiy–Watson–Zibrowius, §§3.1 e 5.1, especialmente a definição de curvas de slope \(p/q\) e a matriz em torno das linhas 1334–1337 da versão HTML.

### 53.2. O teste de uma rotação de quarto de volta na cobertura

Na cobertura dupla ramificada \(T^2\to S^2_{4,*}\), uma rotação orientada de quarto de volta do modelo quadrado, quando realizada na base marcada e com a convenção usual de eixos, é representada por
\[
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
\quad\text{em }PSL(2,\mathbb Z).
\]
Sua ação na coordenada \(x=p/q\) é
\[
x\longmapsto-\frac1x,
\]
com \(\infty\mapsto0\), \(0\mapsto\infty\), \(4\mapsto-1/4\). A escolha do sentido horário ou anti-horário não altera a classe em \(PSL(2,\mathbb Z)\), pois \(S^{-1}=-S\).

**Condição importante:** essa identificação é válida para a rotação-padrão do quadrado da cobertura, preservando a estrutura marcada que permite usar \(PSL(2,\mathbb Z)\). Ainda precisamos provar que a rotação espacial usada na Figura 1 do artigo, aplicada ao tangle específico e à sua parametrização, induz exatamente essa classe. Não se deve confundir uma rotação física do tangle no espaço com uma mudança arbitrária de coordenadas na esfera.

### 53.3. Comparação com a transformação efetiva inferida dos slopes

A matriz candidata obtida anteriormente é
\[
M_{\rm ef}=\begin{pmatrix}0&1\\-1&4\end{pmatrix}.
\]
Ela admite a fatoração
\[
M_{\rm ef}=S\,T^{-4}\quad\text{em }PSL(2,\mathbb Z),
\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\]
De fato,
\[
S T^{-4}
=\begin{pmatrix}0&-1\\1&-4\end{pmatrix}
=-\begin{pmatrix}0&1\\-1&4\end{pmatrix}.
\]
Assim, **se** a rotação geométrica de referência for \(S\), a transformação efetiva dos slopes difere dela por uma torção de Dehn de potência \(-4\), na convenção adotada. Isso não prova que quatro twists estejam fisicamente presentes: o fator pode resultar da escolha de parametrização, da identificação de fronteira ou da hipótese usada para comparar as duas cópias.

O contraste é explícito:
\[
S:\ \infty\mapsto0,\quad 4\mapsto-\tfrac14;
\qquad
M_{\rm ef}:\ \infty\mapsto4,\quad4\mapsto\tfrac{15}{4}.
\]
Logo, \(M_{\rm ef}\) não pode ser chamado simplesmente de “a rotação de \(\pi/2\)” na parametrização padrão sem uma mudança adicional de base ou uma torção demonstrada.

### 53.4. Distinção entre as duas estruturas de marcação no artigo

O artigo usa \(\operatorname{Mod}(S^2_4)\) na discussão geral de HFT e usa explicitamente \(\operatorname{Mod}(S^2_{4,*})\cong PSL(2,\mathbb Z)\) no modelo de curvas de Khovanov, com um puncture especial fixado. A matriz \(2\times2\) só pode ser aplicada diretamente depois de verificar que a transformação de fronteira preserva o puncture especial e a marcação pertinente. Se a rotação espacial o permuta com outro puncture, será necessário primeiro descrever a permutação e transportar a parametrização; não se pode inserir automaticamente uma matriz de \(PSL(2,\mathbb Z)\).

**Estado lógico:** (i) convenção de slope/matriz do artigo — estabelecida; (ii) ação \(S:x\mapsto-1/x\) da rotação-padrão da cobertura quadrada — cálculo condicionado à marcação padrão; (iii) identificação da rotação da Figura 1 com \(S\), ou com \(ST^{-4}\) — em aberto; (iv) interpretação geométrica do fator \(T^{-4}\) — em aberto.

Fontes primárias:
- Kotelskiy–Watson–Zibrowius, *Thin Links and Conway Spheres*, §§3.1–3.3 e §§5.1–5.2: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8
- Figura 1 e convenção de colagem: mesma fonte, linhas 593–606.
- Exemplo \(T_b\) e rotação de \(\pi/2\): §7.8, linhas 1740–1750.


## 54. Auditoria crítica: a correspondência de slopes que gerou \(M_{\rm ef}\) ainda não está demonstrada

A revisão das etapas 45, 52 e 53 exige restringir o estatuto lógico de \(M_{\rm ef}\). A matriz
\[
\begin{pmatrix}0&1\\-1&4\end{pmatrix}
\]
é a única matriz de \(SL(2,\mathbb Z)\), até sinal, que satisfaz simultaneamente
\[
\infty\mapsto4,\qquad 4\mapsto15/4.
\]
A unicidade algébrica está correta **condicionada a esses dois pares de imagens**.

O que não foi demonstrado é que esses pares sejam a correspondência geométrica correta entre uma cópia de \(T_{4_1}\) e as componentes de \(\widetilde{\mathrm{Kh}}(T_b)\). A Tabela 1 dá para \(T_{4_1}\) duas componentes especiais em slope \(\infty\) e uma componente racional em slope \(4\). A Tabela 2 dá para \(T_b\) componentes especiais nos slopes \(\infty\) e \(4\), além de uma racional em \(15/4\). Portanto, a identificação informal “uma cópia permanece e a outra é transformada” não pode ser tratada como união de suportes: a gluing theorem calcula Floer homology entre o invariante do tangle espelhado e o do segundo tangle, não a união dos dois conjuntos de slopes.

Consequência metodológica:
1. \(M_{\rm ef}\) permanece como **hipótese condicional de correspondência**, não como matriz já extraída da rotação física.
2. A fatoração \(M_{\rm ef}=ST^{-4}\) é uma identidade matricial correta, mas não prova a presença geométrica de quatro twists.
3. O próximo teste correto é determinar a homeomorfia marcada da fronteira na Figura 1 e aplicar sua ação ao invariante de uma cópia de \(T_{4_1}\), incluindo o espelhamento prescrito no teorema de colagem. Só depois se comparam os resultados com a Tabela 2.
4. A classificação dos componentes (especial/racional), as multiplicidades e os shifts de \(\delta\) devem ser acompanhados; igualdade de conjuntos de slopes isoladamente é insuficiente.

**Status corrigido:** unicidade algébrica sob hipótese — provada; correspondência geométrica que alimenta a hipótese — não estabelecida; identificação da rotação com \(S\) ou \(ST^{-4}\) — em aberto. Esta correção prevalece sobre qualquer frase anterior que tenha sugerido que \(M_{\rm ef}\) já foi identificada como a ação efetiva da rotação.

Fonte primária: Kotelskiy–Watson–Zibrowius, Tabela 1, Tabela 2, Figura 1, Teoremas 3.5 e 5.8 e §7.8.


## 55. Espelhamento \(m\), gluing theorem e rotação de \(\pi/2\): operações distintas

### 55.1. Dado explícito do artigo

O Teorema 5.8 não calcula a colagem diretamente entre \(\widetilde{\mathrm{Kh}}(T_1)\) e \(\widetilde{\mathrm{Kh}}(T_2)\). Ele usa
\[
\widetilde{\mathrm{Kh}}(L)\otimes V
\cong
\operatorname{HF}\bigl(\widetilde{\mathrm{Kh}}(T_1^*),
\widetilde{\mathrm{Kh}}(T_2)\bigr),
\]
quando as orientações combinam na colagem indicada pela Figura 1. O Lema 5.9 diz que
\[
\widetilde{\mathrm{Kh}}(T^*)=m(\widetilde{\mathrm{Kh}}(T))
\]
a menos de um shift de bigraduação. O texto define \(m\) como involução da esfera quatro-puncturada que fixa os punctures individualmente, fixa os arcos parametrizantes como conjuntos e troca frente e verso (§5.2, linhas 1315–1323).

Separadamente, a Definição 1.11 define o espelho de um conjunto de slopes por
\[
X^{\mathrm m}=\{-s\mid s\in X\}.
\]
A correspondência de slope é, portanto, \(s\mapsto-s\), e não a transformação \(s\mapsto-1/s\) da rotação-padrão de quarto de volta.

Fontes:
- Teorema 5.8 e Lema 5.9: https://www.cambridge.org/core/journals/compositio-mathematica/article/thin-links-and-conway-spheres/7E6B29AF00C22F45123EED9AE7F1EEA8 (linhas 1315–1323).
- Definição 1.11: mesma fonte (linhas 605–607).

### 55.2. Aplicação ao suporte de \(T_{4_1}\)

A Tabela 1 registra para \(T_{4_1}\) as componentes:
\[
C_{T_{4_1}}=\{(\infty,3,1),(\infty,4,1),(4,3,0)\}.
\]
No nível apenas do suporte de slopes, o espelhamento definido em 1.11 produz
\[
\{\infty,4\}\xrightarrow{m}\{\infty,-4\}.
\]
O slope infinito permanece infinito, pois \(-\infty=\infty\) em \(\mathbb QP^1\). O slope racional \(4\) muda para \(-4\).

A operação \(m\) também afeta a geometria das curvas e deve ser aplicada aos objetos completos, não somente aos números de slope. A tabela de suporte não carrega, sozinha, todos os dados de parametrização, orientação, local system e shifts.

### 55.3. Não confundir três mapas

Temos agora três operações que precisam ser mantidas separadas:

1. **Espelhamento do tangle \(m\):** fixa os punctures e os arcos parametrizantes como conjuntos, troca frente e verso; no suporte de slopes, \(s\mapsto-s\).
2. **Rotação-padrão de quarto de volta no modelo quadrado da cobertura:** sob a marcação padrão, sua ação é representada por \(S\), \(x\mapsto-1/x\).
3. **Rotação de \(\pi/2\) usada para formar \(T_b\):** é a operação geométrica citada no §7.8; a sua expressão na parametrização marcada da fronteira ainda precisa ser calculada.

A rotação descrita na Figura 1 para a convenção de colagem é ainda outra descrição geométrica: a figura mostra decomposições isotópicas do mesmo link após girar um dos tangles em torno do eixo vertical. O texto não autoriza identificar automaticamente essa operação com \(m\) ou com \(S\).

### 55.4. Consequência para a hipótese \(M_{\rm ef}\)

A comparação anterior que levou a
\[
M_{\rm ef}=\begin{pmatrix}0&1\\-1&4\end{pmatrix}
\]
não incorporava explicitamente a etapa \(T_1\mapsto T_1^*\) do teorema de colagem. Portanto, essa matriz não pode ser interpretada como a transformação completa da colagem. O suporte espelhado da primeira cópia é \(\{\infty,-4\}\); a rotação da segunda cópia e a identificação da fronteira ainda precisam ser aplicadas na ordem correta.

**Conclusão corrigida:** a operação de espelho do teorema de colagem está identificada e atua em slopes por \(s\mapsto-s\). A ação marcada da rotação que produz \(T_b\), e sua composição com a identificação da Figura 1, permanece em aberto. A matriz \(M_{\rm ef}\) continua apenas uma hipótese condicional de correspondência, não a matriz do gluing theorem.

Fontes primárias: Kotelskiy–Watson–Zibrowius, Definição 1.11, Figura 1, Teorema 5.8, Lema 5.9, §7.8 e Tabelas 1–2.


## 56. Auditoria da base KWZ21a: confronto entre as saídas originais de kht++ e as Tabelas 1–2

### 56.1. Recuperação da fonte de dados citada pelos autores

A bibliografia do artigo identifica explicitamente KWZ21a como a base de dados dos invariantes de tangles calculados com kht++, incluindo os dados brutos e as orientações usados para fixar o \(\delta\)-grading absoluto. O índice público da base contém entradas separadas para \(T_{4_1}\) e \(T_b\):
https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html

Páginas de dados:
- \(T_{4_1}\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- \(T_b\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_b.html

### 56.2. Saída bruta de \(T_{4_1}\)

A entrada \(T_{4_1}\) registra o input Morse
\[
\texttt{r1.y0.y2.l4.y3.y3.y2.y2.y2.u1.y1.y1.u0},\quad (1,0).
\]
Na seção Khovanov multicurve, a saída apresenta:
- uma componente racional \(r(4)\), com \(\delta_{|}=5/2\);
- uma componente especial \(s_4(\infty)\), com \(\delta_-=3\);
- uma componente especial \(s_4(\infty)\), com \(\delta_-=4\).

Isso confirma diretamente o suporte e os dois níveis especiais usados na Tabela 1. A notação da página bruta inclui também as graduações \(h,q\); não se deve descartá-las quando se estudar shifts absolutos.

### 56.3. Saída bruta de \(T_b\)

A entrada \(T_b\) registra o input Morse
\[
\texttt{l1.r3.y2.x0.y2.y1.y1.y1.y2.y2.x0.u1.l2.x1.y3.y3.y2.y2.y2.x1.y3.y3.u4.u2},\quad (1,1).
\]
A página bruta de \(\widetilde{\mathrm{Kh}}(T_b)\) exibe 27 geradores/componentes listados. Agrupando as linhas pelo tipo, slope e \(\delta\)-grading, obtemos:
- \(s_4(\infty)\): 4 ocorrências em \(\delta_-=11/2\), 12 ocorrências em \(\delta_-=9/2\), 8 ocorrências em \(\delta_-=7/2\);
- \(s_4(4)\): uma ocorrência em \(\delta_{|}=3\) e uma em \(\delta_{|}=4\);
- \(r_1(15/4)\): uma ocorrência em \(\delta_{|}=3\).

A soma \(4+12+8+2+1=27\) confere com a quantidade de linhas da saída Khovanov bruta. Os dados reproduzem a Tabela 2 do artigo. A página contém variantes de apresentação para diferentes opções de cálculo; a agregação acima é feita sobre a saída Khovanov, não sobre as saídas Bar–Natan.

### 56.4. O que esse confronto prova — e o que não prova

O confronto independente entre o artigo e a base original confirma:
1. os dois inputs Morse usados nas etapas 51 e 55;
2. o suporte de slopes de \(T_{4_1}\) e \(T_b\);
3. as multiplicidades e os \(\delta\)-gradings absolutos tabulados;
4. que a discrepância de multiplicidade não é erro de transcrição da Tabela 2.

Ele **não** fornece, por si só, a matriz da rotação de \(\pi/2\). A base lista o tangle e seu invariante calculado, mas a página de dados não fornece uma decomposição computacional de \(T_b\) em duas cópias de \(T_{4_1}\) com a identificação marcada da fronteira. A matriz deve vir da homeomorfia de fronteira, e o invariante da soma deve ser obtido pelo teorema de colagem, não por união das listas.

### 56.5. Estado da investigação

- Dados brutos e graduações de \(T_{4_1}\): conferidos.
- Dados brutos e graduações de \(T_b\): conferidos.
- Correspondência de slopes para a primeira cópia espelhada: \(\{\infty,4\}\mapsto\{\infty,-4\}\) no nível do suporte, conforme a convenção de espelho do artigo.
- Homeomorfia marcada que realiza a rotação de \(\pi/2\) na segunda cópia: ainda não reconstruída.
- Cálculo da homologia de Floer da colagem a partir das duas multicurvas completas: ainda não realizado.

Fontes: artigo, Tabelas 1–2 e referência KWZ21a; páginas primárias kht++ acima.


## 57. O espelhamento de slopes é uma transformação de determinante negativo

### 57.1. Representação matricial correta

Na coordenada \(x=p/q\), a convenção de ação projetiva adotada no artigo e no diário é
\[
\begin{pmatrix}q_0\\p_0\end{pmatrix}
\longmapsto
\begin{pmatrix}a&b\\c&d\end{pmatrix}
\begin{pmatrix}q_0\\p_0\end{pmatrix},
\qquad
x\longmapsto\frac{c+dx}{a+bx}.
\]
A operação de espelhamento na coordenada de slopes é \(m(x)=-x\). Ela é representada por
\[
R=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad \det R=-1.
\]
Logo, \(R\in GL(2,\mathbb Z)\), mas \(R\notin SL(2,\mathbb Z)\). Em particular, o mapa de espelho não é um elemento do grupo \(PSL(2,\mathbb Z)\) de transformações orientadas usado para a ação de \(\operatorname{Mod}(S^2_{4,*})\).

Isso é compatível com a distinção geométrica: o espelho troca frente e verso, enquanto a ação de mapping classes considerada em \(PSL(2,\mathbb Z)\) é orientada.

### 57.2. Relações algébricas com \(S\) e \(T\)

Para
\[
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\]
um cálculo direto dá
\[
RSR=-S,\qquad RTR=T^{-1}.
\]
No grupo projetivo, \(RSR\) e \(S\) representam a mesma classe, enquanto a reflexão conjuga a torção positiva à torção negativa. Assim, se uma descrição geométrica exigir passar o espelho através de uma palavra de Dehn twists, o sinal das potências de \(T\) será invertido:
\[
R T^n R=T^{-n}.
\]
Essa relação é uma identidade matricial, não uma afirmação de que o espelhamento seja um mapping class orientado.

### 57.3. Consequência para a composição das operações

A composição relevante para a colagem deve ser escrita como uma composição em \(PGL(2,\mathbb Z)\) ou como operações geométricas separadas, com domínio e contradomínio explicitados. Não é correto somar ou multiplicar informalmente a matriz \(R\) com uma matriz de \(PSL(2,\mathbb Z)\) e depois chamar o resultado de mapping class orientado.

Para o suporte de \(T_{4_1}\), \(R\) leva \(\{\infty,4\}\) a \(\{\infty,-4\}\). Se uma rotação orientada \(A\in SL(2,\mathbb Z)\) for aplicada depois, a transformação de slopes será \(A R\) na convenção de vetores-coluna. Se a ordem geométrica for a oposta, será \(R A\); essas expressões em geral são distintas. A ordem deve ser lida da identificação de fronteira, não escolhida para ajustar a Tabela 2.

### 57.4. Teste algébrico da hipótese anterior

A matriz \(M_{\rm ef}\) da etapa 45 tem determinante \(+1\), portanto representa uma transformação projetiva orientada. Mas o mapa composto que inclui o espelhamento \(R\) tem determinante negativo, seja \(M_{\rm ef}R\) ou \(R M_{\rm ef}\). Portanto, \(M_{\rm ef}\) não pode, isoladamente, representar a operação completa que começa pelo espelhamento e termina na comparação dos slopes.

**Estado:** representação de \(m\) por \(R\) e relações de conjugação — demonstradas por cálculo; identificação da ordem geométrica entre \(R\), rotação e colagem — ainda em aberto. Não há alteração nos invariantes calculados; esta etapa corrige apenas a estrutura algébrica usada para interpretá-los.

Fontes: Kotelskiy–Watson–Zibrowius, Definição 1.11, §§5.1–5.2; cálculos matriciais reproduzíveis acima.


## 58. Não comutatividade: dois ordenamentos possíveis produzem slopes diferentes

Para tornar explícito por que a ordem das operações não pode ser omitida, tomamos apenas como teste algébrico a matriz condicional
\[
M=\begin{pmatrix}0&1\\-1&4\end{pmatrix}
\]
e a reflexão de slopes
\[
R=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]
Não afirmamos que \(M\) seja a rotação geométrica; usamos a matriz somente para comparar as duas ordens possíveis.

### 58.1. Espelho primeiro, transformação orientada depois

\[
MR=\begin{pmatrix}0&-1\\-1&-4\end{pmatrix},
\qquad \det(MR)=-1.
\]
A ação na coordenada \(x=p/q\) é
\[
x\longmapsto \frac{-1-4x}{-x}=4+\frac1x.
\]
Assim,
\[
\infty\mapsto4,\qquad4\mapsto\frac{17}{4}.
\]

### 58.2. Transformação orientada primeiro, espelho depois

\[
RM=\begin{pmatrix}0&1\\1&-4\end{pmatrix},
\qquad \det(RM)=-1.
\]
A ação é
\[
x\longmapsto\frac{1-4x}{x}=\frac1x-4,
\]
e portanto
\[
\infty\mapsto-4,\qquad4\mapsto-\frac{15}{4}.
\]

### 58.3. Conclusão do teste

As duas composições não coincidem:
\[
MR\ne RM.
\]
Elas produzem imagens distintas até mesmo para o slope \(4\), \(17/4\) contra \(-15/4\). Portanto, não é legítimo usar a transformação efetiva inferida em etapas anteriores sem primeiro fixar o diagrama de composição das operações geométricas.

Este cálculo também mostra que não basta observar que \(T_b\) contém slopes \(4\) e \(15/4\): o espelhamento muda sinais, e a ordem da rotação/identificação pode alterar os valores. O teste decisivo continua sendo a homeomorfia marcada da fronteira seguida do cálculo Floer da colagem.

**Classificação:** identidades algébricas demonstradas; associação de \(M\) à rotação física e escolha entre \(MR\) e \(RM\) não estabelecidas. Nenhuma conclusão topológica nova é extraída deste teste.
