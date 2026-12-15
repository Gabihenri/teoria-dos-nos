# Etapa 456 — invariância do ideal de Alexander por cálculo de Fox e Tietze — 15/12/2026

## 1. Objetivo

Demonstrar por que a construção de Alexander via matriz de Fox não depende da apresentação finita escolhida para o grupo, desde que a abelianização usada nos coeficientes seja transportada pela identificação do grupo. Com isso, a invariância sob Reidemeister segue da invariância do grupo do complemento e do teorema de Reidemeister.

A etapa não pretende substituir a prova de Fox/Tietze por uma simulação de movimentos diagramáticos individuais. Ela explicita o mecanismo algébrico que torna os ideais determinantalmente invariantes.

## 2. Módulo apresentado pela matriz de Fox

Seja
\[
G=\langle g_1,\ldots,g_n\mid r_1,\ldots,r_m\rangle
\]
uma apresentação finita e seja
\[
\alpha:G\longrightarrow H=G_{\mathrm{ab}}\cong\mathbb Z^\mu
\]
a abelianização. Ponha
\[
\Lambda=\mathbb Z[H]\cong
\mathbb Z[t_1^{\pm1},\ldots,t_\mu^{\pm1}].
\]
A matriz de Fox abelianizada é
\[
J_\alpha(P)=
\left(\alpha\!\left(\frac{\partial r_i}{\partial g_j}\right)\right)_
{1\le i\le m,\,1\le j\le n},
\]
usando a convenção de derivadas fixada no repositório. Ela apresenta, na formulação relativa padrão, o módulo de Alexander relativo associado ao recobrimento abeliano máximo. Equivalentemente, seus ideais determinantalmente definidos são os ideais elementares do módulo apresentado.

Para uma matriz \(J\), denote por \(I_k(J)\) o ideal gerado por todos os menores \(k\times k\). Esses ideais são os dados intrínsecos; quando um deles é principal, seu gerador só é definido até uma unidade de \(\Lambda\).

## 3. Identidades de Fox relevantes

A derivada de Fox satisfaz
\[
D_j(uv)=D_j(u)v+D_j(v),\qquad
D_j(g_i)=\delta_{ij},\qquad
D_j(g_i^{-1})=-\delta_{ij}g_i^{-1}.
\]
Daí:
\[
D_j(w^{-1})=-D_j(w)w^{-1}
\]
e
\[
D_j(uwu^{-1})
=D_j(u)wu^{-1}+uD_j(w)u^{-1}
-u w u^{-1}D_j(u)u^{-1}.
\]
Depois de passar ao quociente do grupo e abelianizar, os coeficientes de conjugação tornam-se unidades monomiais. Assim, conjugação de um relator multiplica sua linha por uma unidade; produto de relatores dá combinação linear das linhas, com coeficientes no anel de Laurent.

## 4. As duas operações de Tietze

O teorema de Tietze afirma que apresentações finitas do mesmo grupo se conectam por uma sequência de operações elementares. Para os ideais de Alexander, basta verificar as duas formas:

### T1 — acrescentar ou remover um relator consequência

Se \(r\) pertence ao subgrupo normal gerado pelos relatores existentes, escreva-o como produto finito de conjugados de relatores e inversos. Pelas identidades de Fox, a linha abelianizada de \(r\) pertence ao módulo gerado pelas linhas antigas. Portanto, acrescentar essa linha não altera nenhum ideal determinantal \(I_k\): cada menor novo é combinação dos menores antigos, pela multilinearidade do determinante; a inclusão inversa decorre de os menores antigos continuarem presentes.

A remoção é a operação inversa.

### T2 — acrescentar ou remover um gerador definido por uma palavra

Acrescente um gerador \(u\) e o relator \(u w^{-1}\), onde \(w\) é uma palavra nos geradores antigos. A derivada em relação a \(u\) tem coeficiente \(1\), e a linha nova tem a forma
\[
(-D_1(w),\ldots,-D_n(w),1)
\]
após a convenção de orientação da palavra. Por operações elementares de linhas e colunas, a matriz ampliada é equivalente a
\[
\begin{pmatrix}
J_\alpha(P)&0\\
0&1
\end{pmatrix}.
\]
Os menores de ordem correspondente aos ideais elementares da apresentação original coincidem com os menores da matriz estabilizada, pois o pivô \(1\) reduz cada menor relevante ao menor de ordem imediatamente inferior de \(J_\alpha(P)\). Logo, os ideais elementares são preservados.

A remoção de um gerador eliminável é a operação inversa.

## 5. Consequência para os movimentos de Reidemeister

Uma mudança local RI, RII ou RIII altera a apresentação de Wirtinger do diagrama, mas não altera o grupo do complemento. As apresentações antes e depois são relacionadas por transformações de Tietze (além de renomeação/permutação de geradores e relatores). O mapa para \(H_1\) também é transportado: meridianos correspondentes continuam representando as classes de abelianização apropriadas.

Assim:
1. os grupos apresentados são isomorfos pelo isomorfismo geométrico do complemento;
2. o isomorfismo transporta a abelianização e o anel \(\Lambda\);
3. as matrizes de Fox são equivalentes no sentido de Tietze;
4. os ideais elementares de Alexander coincidem;
5. todo gerador principal escolhido para o ideal relevante difere do outro por uma unidade de Laurent.

Isso demonstra a invariância do ideal de Alexander sob Reidemeister. Para um nó, \(\Lambda=\mathbb Z[t^{\pm1}]\), e o ideal relevante é principal, produzindo \(\Delta_K(t)\) até \(\pm t^k\). Para enlaces com \(\mu\) componentes, \(\Lambda\) tem \(\mu\) variáveis; em geral, o ideal pode não ser principal, e o objeto intrínseco é o ideal (ou a família de ideais elementares), não um gcd isolado tratado como se fosse sempre principal.

## 6. Limites e precisão

- A invariância do ideal determinantal é geral; uma expressão particular para \(\Delta\) depende da convenção e da unidade escolhida.
- A etapa anterior calculou um gcd para uma apresentação fixa dos Borromeanos. A presente etapa explica a invariância dos ideais, mas não reconstrói a apresentação de Wirtinger a partir de cada desenho de Reidemeister.
- A prova pressupõe a identificação correta do grupo do complemento e o transporte da abelianização.
- A verificação computacional abaixo usa matrizes polinomiais de teste; ela ilustra identidades exatas e não substitui o argumento geral.
- Nenhuma alegação de originalidade ou prioridade.

## 7. Auditoria computacional

O script verifica exatamente:
1. acrescentamento de uma linha redundante em um exemplo polinomial;
2. estabilização por um gerador e uma relação definidora, com bloco unitário;
3. operações elementares de linha e coluna;
4. multiplicação de uma linha por unidade de Laurent.

São cálculos simbólicos exatos em \(\mathbb Z[x,y,z]\), sem aproximação numérica.

## 8. Referências consultadas

- R. H. Crowell e R. H. Fox, *Introduction to Knot Theory*, Springer, 1977/1984, discussão da invariância dos ideais elementares por operações de Tietze. Texto consultado: https://djvu.online/file/bjxy5hTwQL9tH
- Stanford, *Knot Theory*, §5.2, teoremas 5.2.5–5.2.6: equivalência das matrizes de Fox sob transformações de Tietze e identificação dos ideais de Alexander. https://stanford.edu/~sfh/knot.pdf
- Notas de Fox calculus, Universidade de Zurique, Teorema 4.16: invariância das cadeias de ideais elementares sob equivalência de Tietze. https://user.math.uzh.ch/vorlesungen/mat723/fs19/web/1.Lecture%20notes/9.Fox%20calculus.pdf
- R. H. Fox, “Free differential calculus. I. Derivation in the free group ring”, *Annals of Mathematics* 57 (1953), 547–560.

## 9. Conclusão

A invariância não decorre do fato de uma matriz particular ter determinante constante; decorre da invariância dos módulos/ideais elementares apresentados pela matriz de Fox sob Tietze. O teorema de Reidemeister conecta os diagramas de um mesmo enlace por movimentos locais, e cada mudança de apresentação preserva os ideais de Alexander.

**Próxima etapa 457:** construção independente do polinômio de Alexander por superfície de Seifert, cálculo para o trevo e comparação com Fox; depois, examinar com cuidado as normalizações para enlaces.

## Arquivos

- Verificador: \`scripts/borromean_stage456_alexander_invariance.py\`
- Certificado: \`certificados/borromean_stage456_alexander_invariance.json\`
- Workflow: \`.github/workflows/borromean-stage456.yml\`

**Status:** aguardando CI.
