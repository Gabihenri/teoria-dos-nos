# Etapa 461 — invariância do Jones sob movimentos de Markov — 15/12/2026

## 1. Pergunta matemática

O polinômio calculado para o fecho de uma trança deve depender apenas do enlace orientado, não da palavra de trança escolhida. O teorema de Markov reduz a comparação entre fechos isotópicos a:
1. equivalências na apresentação do grupo de tranças;
2. conjugação;
3. estabilização/desestabilização positiva ou negativa.

Nesta etapa demonstramos algebricamente a compensação da estabilização pela normalização e construímos testes exatos para as relações de trança e conjugação.

## 2. Relações do grupo de tranças

Os geradores satisfazem
\[
\sigma_i\sigma_j=\sigma_j\sigma_i\quad (|i-j|>1)
\]
e
\[
\sigma_i\sigma_{i+1}\sigma_i
=\sigma_{i+1}\sigma_i\sigma_{i+1}.
\]
A representação de Temperley–Lieb usada no colchete associa
\[
\rho(\sigma_i)=A\,1+A^{-1}e_i,\qquad
\rho(\sigma_i^{-1})=A^{-1}1+Ae_i,
\]
com
\[
e_i^2=\delta e_i,\quad
e_ie_{i\pm1}e_i=e_i,\quad
e_ie_j=e_je_i\ (|i-j|>1),
\qquad \delta=-A^2-A^{-2}.
\]
As relações de Temperley–Lieb implicam as relações de Artin para os elementos \(\rho(\sigma_i)\). Portanto, palavras equivalentes no grupo de tranças têm a mesma imagem algébrica.

## 3. Conjugação

O fecho de uma trança é representado pela avaliação de um traço de Markov na álgebra de Temperley–Lieb. Pela propriedade cíclica,
\[
\operatorname{tr}(\rho(\alpha\beta\alpha^{-1}))
=\operatorname{tr}(\rho(\beta)).
\]
Além disso, o writhe é aditivo e invariante por conjugação:
\[
w(\alpha\beta\alpha^{-1})=w(\beta).
\]
Logo, o colchete do fecho e sua normalização são preservados por conjugação.

O programa testa uma conjugação não trivial explícita em três fios. O teste finito é uma verificação de regressão; a afirmação geral vem da propriedade do traço.

## 4. Estabilização de Markov

Se \(\beta\in B_n\), a estabilização positiva acrescenta o gerador novo \(\sigma_n\) em \(B_{n+1}\). Na avaliação do fecho, a identidade acrescenta um círculo, enquanto o diagrama \(e_n\) fecha em uma única conexão com o diagrama anterior. Assim:
\[
\langle\widehat{\beta\sigma_n}\rangle
=(A\delta+A^{-1})\langle\widehat\beta\rangle
=-A^3\langle\widehat\beta\rangle.
\]
Analogamente:
\[
\langle\widehat{\beta\sigma_n^{-1}}\rangle
=(A^{-1}\delta+A)\langle\widehat\beta\rangle
=-A^{-3}\langle\widehat\beta\rangle.
\]
O writhe varia em \(+1\) ou \(-1\), respectivamente. Portanto:
\[
(-A^3)^{-(w+1)}(-A^3)\langle\widehat\beta\rangle
=(-A^3)^{-w}\langle\widehat\beta\rangle,
\]
e
\[
(-A^3)^{-(w-1)}(-A^{-3})\langle\widehat\beta\rangle
=(-A^3)^{-w}\langle\widehat\beta\rangle.
\]
Concluímos que a normalização é preservada nas duas estabilizações.

## 5. Verificação computacional

O verificador usa a soma de estados da Etapa 460 e executa testes exatos em \(\mathbb Z[A^{\pm1}]\):
- relação de Yang–Baxter em \(B_3\);
- comutação de geradores distantes em \(B_4\);
- conjugação não trivial;
- writhe sob conjugação;
- fator do colchete na estabilização positiva;
- fator do colchete na estabilização negativa;
- cancelamento da normalização positiva;
- cancelamento da normalização negativa;
- igualdade dos polinômios após estabilização positiva;
- igualdade dos polinômios após estabilização negativa.

Os testes numéricos/simbólicos não substituem a prova para todas as palavras. A prova geral é dada pelas relações da representação, pelo traço de Markov e pelas identidades de estabilização acima.

## 6. Referências e auditoria de literatura

- V. F. R. Jones, “A polynomial invariant for knots via von Neumann algebras”, *Bulletin of the American Mathematical Society* 12 (1985), 103–111.
- Louis H. Kauffman, “State Models and the Jones Polynomial”, *Topology* 26 (1987), 395–407.
- Joan S. Birman, *Braids, Links, and Mapping Class Groups*, Annals of Mathematics Studies 82, Princeton University Press (1974).
- K. Murasugi, *Knot Theory and Its Applications*, Birkhäuser (1996), capítulos sobre tranças e polinômios de Jones.
- Notas de curso *Braids, the Artin Group, and the Jones*, UCLA, seção sobre teorema de Markov e normalização do colchete.

Essas referências tratam dos resultados clássicos utilizados. Não há alegação de novidade matemática nesta etapa.

## 7. Conclusão e limites

A invariância do Jones para fechos de tranças fica sustentada por três peças:
1. representação do grupo de tranças pela álgebra de Temperley–Lieb;
2. invariância do traço de Markov por conjugação;
3. cancelamento exato dos fatores de estabilização pelo writhe.

Com o teorema de Markov, isso estabelece a independência da apresentação da trança. O teorema de Alexander assegura que todo enlace orientado admite uma apresentação como fecho de trança.

O verificador cobre exemplos finitos e não demonstra sozinho as identidades gerais. A prova algébrica acima é o fundamento geral.

## Próxima etapa — 462

Estudar a relação de skein do Jones, deduzi-la diretamente das duas resoluções do colchete e implementar um verificador de skein para triplas \((L_+,L_-,L_0)\). Usar exemplos do trevo e do Hopf, deixando explícita a convenção de variável e orientação.

## Arquivos

- Verificador: \`scripts/borromean_stage461_markov_jones.py\`
- Certificado: \`certificados/borromean_stage461_markov_jones.json\`
- Workflow: \`.github/workflows/borromean-stage461.yml\`

**Status:** aguardando CI.
