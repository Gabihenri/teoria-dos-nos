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
