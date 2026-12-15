# Etapa 523 — homologia e invariante de Euler após cirurgia no trevo — 15/12/2026

## Objetivo

Relacionar a homologia de uma cirurgia (p/q) no nó trevo ao número racional de Euler da fibragem de Seifert estendida, sem confundir a geometria da base orbifold com a geometria tridimensional total.

## Convenções

Usamos a base periférica ((\mu,\lambda)) e a classe da fibra regular
[
[f]=6[\mu]+[\lambda].
]
A inclinação de preenchimento é
[
\alpha=p\mu+q\lambda,qquad \gcd(p,q)=1,
]
com
[
\Delta=\Delta(\alpha,f)=|p-6q|.
]
O caso (Delta=0), preenchimento paralelo à fibra, fica excluído nesta etapa.

## Homologia da cirurgia

A homologia do exterior do nó é (H_1(E;\mathbb Z)\cong\mathbb Z), gerada pela classe do meridiano, enquanto a longitude preferida é nula em homologia. Ao preencher pela inclinação (p\mu+q\lambda), a relação adicionada em (H_1) é (p[\mu]=0). Portanto:
[
H_1(E(p/q);\mathbb Z)\cong
\begin{cases}
\mathbb Z/|p|\mathbb Z,&p\ne0,\\
\mathbb Z,&p=0.
\end{cases}
]
Em particular, a ordem do primeiro grupo de homologia, quando finito, depende de (p), não de (q).

## Número racional de Euler

Para uma variedade fechada orientável de Seifert com base orbifold (S^2(2,3,\Delta)), (Delta>0), o valor absoluto da ordem de (H_1), quando finito, satisfaz a fórmula padrão
[
|H_1|=2\cdot3\cdot\Delta\,|e|,
]
onde (e) é o número racional de Euler na convenção de invariantes normalizados de Seifert. Combinando com a homologia da cirurgia:
[
\boxed{|e|=\frac{|p|}{6\Delta}
=\frac{|p|}{6|p-6q|}},\qquad p\ne0,;\Delta>0.
]
Para (p=0), a homologia é infinita cíclica e a mesma relação de apresentação dá (e=0) nessa normalização. O sinal de (e) depende das convenções de orientação e normalização; registramos apenas seu valor absoluto, exceto no caso nulo.

Essa inferência usa a fórmula de homologia para fibrados de Seifert sobre esfera com pontos cônicos. A etapa não determina individualmente todos os coeficientes normalizados ((b;(alpha_i,\beta_i))), nem o sinal de (e).

## Exemplos

| Cirurgia ((p,q)) | (Delta=|p-6q|) | (H_1) | (|e|) |
|---|---:|---|---:|
| ((1,0)) | 1 | trivial | (1/6) |
| ((5,1)) | 1 | (mathbb Z/5) | (5/6) |
| ((5,2)) | 7 | (mathbb Z/5) | (5/42) |
| ((0,1)) | 6 | (mathbb Z) | 0 |
| ((7,1)) | 1 | (mathbb Z/7) | (7/6) |
| ((1,1)) | 5 | trivial | (1/30) |

A cirurgia meridional ((1,0)) recompõe (S^3), e o cálculo fornece (|e|=1/6), coerente com a fibragem de Seifert de (S^3) sobre (S^2(2,3)).

A cirurgia pela longitude ((0,1)) tem base orbifold (S^2(2,3,6)), característica orbifold nula, (H_1\cong\mathbb Z) e (e=0). Não deduzimos apenas desses dados uma identificação homeomorfa adicional da variedade.

## Separação das conclusões geométricas

A etapa 522 classifica a geometria bidimensional da base orbifold pelo sinal de (\chi_{\mathrm{orb}}). Esta etapa acrescenta (e), dado necessário para discutir a geometria tridimensional total. Não se deve inferir a geometria total apenas do sinal de (\chi_{\mathrm{orb}}); também é necessário aplicar o teorema de geometrização para variedades de Seifert, com as hipóteses e convenções adequadas.

O caso (Delta=0) continua separado: não há uma nova fibra excepcional de multiplicidade zero e a fórmula acima não se aplica.

## Verificador

`scripts/trefoil_seifert_euler_stage523.py` verifica:
- a homologia (H_1(E(p/q)));
- a relação entre (|H_1|), (Delta) e (|e|);
- exemplos com (p
e0) e a cirurgia longitudinal (p=0);
- a exclusão do preenchimento pela inclinação da fibra.

Os testes computacionais são auxiliares; os resultados gerais decorrem da apresentação de homologia da cirurgia e da fórmula padrão para a homologia de variedades de Seifert sobre (S^2).

## Bibliografia preliminar

- P. Orlik, *Seifert Manifolds*, invariantes normalizados e número racional de Euler.
- D. Rolfsen, *Knots and Links*, homologia de cirurgias de Dehn.
- W. D. Neumann e F. Raymond, trabalhos sobre invariantes de variedades de Seifert.

Referências preliminares; edição, páginas e convenções devem ser conferidas antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
