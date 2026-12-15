# Etapa 543 — centro característico e recuperação do quociente — 15/12/2026

## Objetivo

Demonstrar que, para a família de grupos de cirurgia Seifert estudada nas etapas 525–542, o subgrupo da fibra é exatamente o centro do grupo total, e portanto é característico. Em seguida, provar que qualquer isomorfismo de grupos totais induz um isomorfismo dos grupos triangulares de base.

A análise nesta etapa considera \(\Delta=|p-6q|\ge1\). O caso excepcional \(\Delta=0\), no qual a relação de cirurgia degenera e a fibra pode ser morta, permanece fora do enunciado.

## 1. Extensão central exata

A apresentação da etapa 525 e a análise do núcleo das etapas 526–530 dão a sequência exata
\[
1\longrightarrow \langle h\rangle
\longrightarrow G_{p/q}
\overset{\pi}{\longrightarrow}
\Gamma_\Delta
\longrightarrow1,
\]
onde
\[
\Gamma_\Delta=\langle x,y,z\mid
x^2=y^3=z^\Delta=xyz=1\rangle.
\]
A fibra \(\langle h\rangle\) é central por apresentação. Sua ordem é finita para \(1\le\Delta\le5\), com os valores obtidos na etapa 528, e infinita para \(\Delta\ge6\).

## 2. Lema: o centro da base é trivial

Para todo inteiro \(\Delta\ge1\), o grupo \(\Gamma_\Delta\) tem centro trivial.

### Caso \(1\le\Delta\le5\)

Os grupos são:
- \(\Delta=1\): grupo trivial;
- \(\Delta=2\): \(S_3\);
- \(\Delta=3\): \(A_4\);
- \(\Delta=4\): \(S_4\);
- \(\Delta=5\): \(A_5\).

Todos têm centro trivial. Para os quatro grupos não triviais, isso segue diretamente de suas ações fiéis como grupos de permutações ou rotações: nenhum elemento não identidade comuta com todos os elementos do grupo.

### Caso \(\Delta=6\)

\(\Gamma_6\) é o grupo triangular euclidiano \((2,3,6)\), agindo fielmente por isometrias orientadas do plano euclidiano. Se \(g\) pertence ao centro, comuta em particular com as rotações de ordens 2 e 3 em centros distintos. Uma isometria que comuta com uma rotação não trivial em torno de \(P\) deve preservar seu único ponto fixo \(P\). Logo \(g\) fixa os dois centros distintos. Uma isometria orientada do plano que fixa dois pontos distintos é a identidade. Portanto \(Z(\Gamma_6)=1\).

### Caso \(\Delta\ge7\)

\(\Gamma_\Delta\) é um grupo Fuchsiano cocompacto não elementar, agindo fielmente em \(\mathbb H^2\). Um elemento central comuta com todos os elementos hiperbólicos. Em particular, preserva os pares de pontos fixos no bordo de todos os elementos hiperbólicos. Como o grupo é não elementar, há elementos com conjuntos de pontos fixos distintos; a interseção dos estabilizadores desses pares é trivial. Assim \(Z(\Gamma_\Delta)=1\). Equivalentemente, pode-se usar o fato padrão de que grupos Fuchsianos cocompactos não elementares têm centro trivial.

## 3. Centro do grupo total

Seja \(g\in Z(G_{p/q})\). Como \(\pi\) é sobrejetiva, \(\pi(g)\) comuta com todos os elementos de \(\Gamma_\Delta\). Pelo lema,
\[
\pi(g)=1.
\]
Logo \(g\in\ker\pi=\langle h\rangle\). Reciprocamente, \(\langle h\rangle\) é central por construção. Portanto:
\[
\boxed{Z(G_{p/q})=\langle h\rangle.}
\]

A igualdade vale também quando a fibra é finita, não apenas no caso hiperbólico. Como o centro é definido intrinsecamente, é característico: todo isomorfismo de grupos leva o centro sobre o centro.

## 4. Consequência para isomorfismos totais

Se
\[
\Phi:G_{p/q}\overset{\cong}{\longrightarrow}G_{p'/q'}
\]
é um isomorfismo, então
\[
\Phi(Z(G_{p/q}))=Z(G_{p'/q'}).
\]
Passando ao quociente, obtém-se um isomorfismo induzido
\[
\overline\Phi:
G_{p/q}/Z(G_{p/q})
\overset{\cong}{\longrightarrow}
G_{p'/q'}/Z(G_{p'/q'}).
\]
Pela identificação da extensão:
\[
\boxed{\Gamma_\Delta\cong\Gamma_{\Delta'}.}
\]

Assim, a passagem de isomorfismos totais para isomorfismos dos quocientes não exige supor que o isomorfismo preserve uma fibra previamente escolhida: ela decorre da caracteristicidade do centro.

## 5. Recuperação de \(\Delta\) pelo quociente

A assinatura triangular é recuperável por invariantes de grupo:

- Para \(1\le\Delta\le5\), os grupos são finitos, com ordens \(1,6,12,24,60\), respectivamente.
- Para \(\Delta=6\), o grupo é infinito euclidiano e virtualmente \(\mathbb Z^2\).
- Para \(\Delta\ge7\), o grupo é hiperbólico não elementar; o maior grupo finito contido nele tem ordem \(\Delta\), pois os estabilizadores cônicos têm ordens \(2,3,\Delta\), e todo subgrupo finito é conjugado a um subgrupo de um estabilizador.

Essas três classes são distintas por finitude e tipo geométrico. Dentro da classe hiperbólica, a ordem máxima dos subgrupos finitos recupera \(\Delta\). Portanto
\[
\Gamma_\Delta\cong\Gamma_{\Delta'}
\quad\Longrightarrow\quad
\Delta=\Delta'.
\]
Consequentemente,
\[
\boxed{G_{p/q}\cong G_{p'/q'}
\Longrightarrow \Delta=\Delta'.}
\]

Combinando com a etapa 534, para \(\Delta,\Delta'\ge6\), também se recupera \(|p|=|p'|\) quando \(p,p'\ne0\), e o caso \(p=0\) é distinguido pela abelianização infinita. A etapa 533 já fornece a classificação por \((\Delta,|p|)\) na faixa esférica \(1\le\Delta\le5\). A conclusão global necessária já fica estabelecida para \(\Delta\ge1\):
\[
G_{p/q}\cong G_{p'/q'}
\Longrightarrow
(\Delta,|p|)=(\Delta',|p'|),
\]
com a convenção de que \(p=0\) é separado dos casos \(p\ne0\).

A recíproca para a faixa não esférica não é afirmada aqui. Ela requer verificar a equivalência das extensões centrais sob todas as ações de automorfismos do quociente e da fibra, e a compatibilidade com os parâmetros cirúrgicos.

## 6. Verificação computacional

O script verifica:
- as ordens dos quocientes esféricos;
- a separação aritmética dos regimes esférico, euclidiano e hiperbólico;
- a recuperação única de \(\Delta\) por esses invariantes em uma faixa de teste.

Esses testes verificam as contas finitas. A caracteristicidade do centro é demonstrada pelo argumento matemático de extensão central e centro trivial do quociente; não é inferida da enumeração.

## Conclusão

Para todo \(\Delta\ge1\), o centro do grupo total é precisamente a fibra central. Logo o centro é característico, qualquer isomorfismo total induz um isomorfismo dos quocientes triangulares e o quociente recupera \(\Delta\).

Isso estabelece uma direção necessária robusta para a classificação dos grupos de cirurgia. A recíproca não esférica continua em aberto.

## Próxima etapa

Aplicar a redução ao centro para estudar a ação completa de automorfismos nos parâmetros da extensão e determinar se \((\Delta,|p|)\) é suficiente para classificar os grupos totais na faixa \(\Delta\ge6\), distinguindo explicitamente o caso euclidiano \(\Delta=6\) do hiperbólico \(\Delta\ge7\).

## Referências

- Scott, P. “The Geometries of 3-Manifolds.” *Bulletin of the London Mathematical Society* 15 (1983), 401–487.
- Zieschang, H. “On the Homeotopy Groups of Surfaces.” *Mathematische Annalen* 206 (1973), 1–21.
- Hughes, S. “Cohomology of Fuchsian groups and non-Euclidean crystallographic groups.” *manuscripta mathematica* 170 (2023), 659–676.

## Homologação

CI aprovada na execução final `49617168508` (job `verify`, `success`). As primeiras execuções revelaram um erro de sintaxe no verificador e uma correção necessária na ordem do quociente trivial para \(\Delta=1\); ambos foram corrigidos antes da homologação final.
