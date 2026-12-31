# Equivalência homotópica, equivalência simples e torção de Whitehead

## 1. Por que separar os níveis de equivalência?

Os capítulos 19 e 20 estudaram a classificação dos espaços lens e a torção de Reidemeister. É importante distinguir quatro perguntas:

1. Dois espaços são homotopicamente equivalentes?
2. Existe uma equivalência homotópica que seja simples?
3. São homeomorfos ou difeomorfos?
4. Uma equivalência específica tem torção de Whitehead nula?

Essas perguntas não são sinônimas. Uma equivalência homotópica pode carregar obstrução combinatória não trivial, medida pela torção de Whitehead.

## 2. Expansões e colapsos elementares

Se \(K\) é um complexo CW finito, uma expansão elementar acrescenta um par de células consecutivas \(e^n,e^{n+1}\) de modo que a nova célula \(e^n\) seja livre, isto é, incidente com coeficiente unitário na fronteira de \(e^{n+1}\). O colapso elementar remove esse par.

Uma equivalência simples-homotópica é uma composição finita de expansões, colapsos e equivalências celulares elementares, a menos de homotopia. Essas operações preservam o tipo de homotopia e têm torção de Whitehead nula.

## 3. Torção de Whitehead

Se \(f:K\to L\) é uma equivalência homotópica entre complexos CW finitos e conexos, a torção de Whitehead é um elemento
\[
\tau(f)\in\operatorname{Wh}(\pi_1(L)),
\]
onde
\[
\operatorname{Wh}(\pi)=K_1(\mathbb Z[\pi])/
\langle \pm g:g\in\pi\rangle.
\]
A definição é construída a partir do complexo de cadeias celulares relativo ao cilindro de mapeamento de \(f\), levantado ao recobrimento universal.

**Teorema de Whitehead.** Para complexos CW finitos, uma equivalência homotópica \(f\) é simples-homotópica se, e somente se,
\[
\boxed{\tau(f)=0\in\operatorname{Wh}(\pi_1(L)).}
\]
A torção depende da classe de homotopia de \(f\), não apenas dos espaços abstratos. Para uma equivalência simples, a torção é nula. A composição obedece à fórmula de aditividade com a ação induzida nos grupos de Whitehead.

## 4. Três níveis no exemplo dos espaços lens

Para \(p\ge2\) e \(\gcd(q,p)=\gcd(q',p)=1\), usamos a convenção padrão de \(L(p,q)\).

**Classificação homotópica.** Os espaços lens tridimensionais \(L(p,q)\) e \(L(p,q')\) são homotopicamente equivalentes se, e somente se, existe uma unidade \(m\) módulo \(p\) tal que
\[
\boxed{qq'\equiv \pm m^2\pmod p.}
\]

**Classificação simples-homotópica.** São simples-homotopicamente equivalentes se, e somente se,
\[
\boxed{q'\equiv \pm q^{\pm1}\pmod p.}
\]
Na dimensão três, essa condição coincide com a classificação não orientada por homeomorfismo (e, para variedades lens orientadas e suaves, com a classificação correspondente por difeomorfismo, respeitadas as convenções de orientação).

A primeira condição é mais fraca. O parâmetro \(m\) pode ser qualquer unidade, não necessariamente \(1\) ou \(q\).

## 5. Exemplo: \(L(7,1)\) e \(L(7,2)\)

Como
\[
1\cdot2\equiv 2^2\pmod7,
\]
o critério homotópico é satisfeito com \(m=2\). Portanto,
\[
L(7,1)\simeq L(7,2).
\]

Por outro lado, o inverso de \(1\) módulo \(7\) é \(1\), e
\[
\{\pm1,\pm1^{-1}\}=\{1,6\}\pmod7.
\]
Como \(2\notin\{1,6\}\), o critério simples-homotópico falha. Logo esses espaços não são simples-homotopicamente equivalentes e não são homeomorfos.

Esse exemplo corrige uma possível leitura excessiva dos capítulos anteriores: ter o mesmo grupo fundamental e a mesma homologia não basta para concluir equivalência homotópica; aqui ela é estabelecida pelo critério quadrático. A torção de Reidemeister separa a classe topológica que os dados homológicos não separam.

## 6. Relação entre as duas torções

A torção de Whitehead \(\tau(f)\) é um invariante da equivalência homotópica \(f\), com valores em \(\operatorname{Wh}(\pi)\). A torção de Reidemeister, por sua vez, é obtida ao aplicar representações apropriadas ao grupo fundamental e estudar os complexos celulares com coeficientes locais.

Em termos conceituais:
- Whitehead mede a obstrução para uma equivalência homotópica ser simples;
- Reidemeister fornece invariantes refinados que podem distinguir variedades com os mesmos invariantes homológicos;
- a classificação de espaços lens relaciona essas informações a congruências aritméticas.

Não se deve identificar os dois objetos: a torção de Reidemeister numérica/ciclotômica não é, por si só, o elemento \(\tau(f)\) em \(\operatorname{Wh}(\pi)\).

## 7. Certificado modular

O programa \`simulacoes/equivalencia_lens.py\` testa, com aritmética inteira:
1. coprimalidade dos parâmetros;
2. o critério homotópico \(qq'\equiv\pm m^2\pmod p\);
3. o critério simples \(q'\equiv\pm q^{\pm1}\pmod p\);
4. o exemplo \(L(7,1)\), \(L(7,2)\).

O código verifica as congruências para os parâmetros fornecidos. Não constrói uma equivalência homotópica, não calcula \(\tau(f)\) em \(\operatorname{Wh}(\pi)\) e não demonstra os teoremas gerais de classificação.

## 8. Quadro de implicações

| Relação | Implica homotopia? | Implica equivalência simples? |
|---|---:|---:|
| Homeomorfismo | Sim | Sim, para complexos finitos trianguláveis |
| Equivalência simples-homotópica | Sim | — |
| Equivalência homotópica | — | Não em geral |
| Mesmo \(\pi_1\) e mesma homologia | Não em geral | Não |

A implicação inversa de simples para homeomorfismo é especial para a classificação de espaços lens tridimensionais aqui citada; não é uma regra universal para todos os complexos CW.

## 9. Estado epistemológico

- **Teoremas clássicos aplicados:** Whitehead, classificação homotópica e simples-homotópica de espaços lens.
- **Dedução aritmética:** \(L(7,1)\simeq L(7,2)\), mas não são simples-homotopicamente equivalentes.
- **Verificação computacional:** congruências modulares exatas.
- **Em aberto neste estudo:** cálculo explícito da classe \(\tau(f)\) para uma equivalência específica entre esses dois espaços, em uma apresentação concreta de \(\operatorname{Wh}(C_7)\).
- **Limite:** o certificado modular não substitui a construção topológica nem o cálculo em \(K_1(\mathbb Z[C_p])\).

## Referências

- A. Ranicki, *Notes on Reidemeister torsion*, especialmente a discussão da classificação homotópica e homeomórfica dos espaços lens. [Notas em PDF](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/torsion.pdf).
- J. Milnor, “Whitehead torsion”, *Bulletin of the American Mathematical Society* 72 (1966), 358–426.
- J. H. C. Whitehead, “Simple homotopy types”, *American Journal of Mathematics* 72 (1950), 1–57.
- J. Milnor, *Whitehead Torsion*, Bulletin of the AMS, 1966.
- M. Powell, *Surgery Theory*, notas de curso, seção sobre equivalência simples e torção de Whitehead.
- K. Reidemeister, “Homotopieringe und Linsenräume”, *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 11 (1935), 102–109.
