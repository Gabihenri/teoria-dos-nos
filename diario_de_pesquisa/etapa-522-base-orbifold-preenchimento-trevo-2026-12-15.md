# Etapa 522 — base orbifold após preenchimento do exterior do trevo — 15/12/2026

## Objetivo

Classificar a geometria orbifold da base da fibragem de Seifert após uma cirurgia de Dehn no exterior do nó trevo, usando a inclinação da fibra regular determinada na etapa 521.

## Convenções e hipótese

Mantemos a base periférica orientada ((\mu,\lambda)) e a classe da fibra regular
[
[f]=6[\mu]+[\lambda].
]
Uma inclinação de preenchimento é
[
\alpha=p\mu+q\lambda,\qquad \gcd(p,q)=1.
]
A interseção com a fibra é
[
\Delta(\alpha,f)=|p-6q|.
]

Para (Delta>0), a fibragem de Seifert estende-se ao toro sólido anexado. O núcleo do toro sólido é uma fibra de multiplicidade (Delta) quando (Delta>1); para (Delta=1), é regular. A base orbifold fechada pode ser denotada (S^2(2,3,\Delta)), com a convenção de que a ordem 1 não representa um ponto cônico adicional.

## Característica de Euler orbifold

Para uma esfera com três ordens cônicas (2,3,\Delta), a característica é
[
\begin{aligned}
\chi_{\mathrm{orb}}
&=2-\left(1-\frac12\right)
 -\left(1-\frac13\right)
 -\left(1-\frac1\Delta\right)\\
&=\frac1\Delta-\frac16.
\end{aligned}
]
A expressão também fornece corretamente (chi_{\mathrm{orb}}=5/6) quando (Delta=1), caso em que a base é (S^2(2,3)).

## Classificação da base orbifold

| (Delta) | (chi_{\mathrm{orb}}) | Geometria da base orbifold |
|---:|---:|---|
| 1 | (5/6) | Esférica |
| 2 | (1/3) | Esférica |
| 3 | (1/6) | Esférica |
| 4 | (1/12) | Esférica |
| 5 | (1/30) | Esférica |
| 6 | (0) | Euclidiana |
| (geq7) | (<0) | Hiperbólica |

Portanto:
- (1\leq\Delta\leq5): base orbifold esférica;
- (\Delta=6): base orbifold euclidiana;
- (\Delta\geq7): base orbifold hiperbólica.

Essas são classificações da **base orbifold**, não uma classificação automática da geometria da variedade tridimensional total. A geometria da variedade de Seifert também depende do invariante de Euler da fibragem e de outros dados de Seifert.

## Inclinação da fibra: caso separado

Se (Delta=0), então (p-6q=0). Como ((p,q)) é primitivo, a inclinação é ((6,1)) ou ((-6,-1)), isto é, a própria fibra regular. O preenchimento paralelo à fibra não é coberto pela extensão padrão que cria uma fibra excepcional de multiplicidade positiva. Não atribuímos a esse caso uma base (S^2(2,3,0)), nem inferimos aqui a topologia da variedade resultante.

## Exemplos

| Inclinação ((p,q)) | (Delta=|p-6q|) | Base orbifold |
|---|---:|---|
| ((1,0)) | 1 | (S^2(2,3)), esférica |
| ((0,1)) | 6 | (S^2(2,3,6)), euclidiana |
| ((1,1)) | 5 | (S^2(2,3,5)), esférica |
| ((5,1)) | 1 | (S^2(2,3)), esférica |
| ((5,2)) | 7 | (S^2(2,3,7)), hiperbólica |
| ((7,1)) | 1 | (S^2(2,3)), esférica |
| ((6,1)) | 0 | Inclinação da fibra; caso separado |

## Conclusões

A aritmética da inclinação determina o tipo geométrico da base orbifold:
[
\boxed{\chi_{\mathrm{orb}}=\frac1{|p-6q|}-\frac16}
quad (|p-6q|\geq1).
]
A transição ocorre em (Delta=6): abaixo desse valor a base é esférica, no valor crítico é euclidiana e acima é hiperbólica.

Não se conclui, sem examinar o invariante de Euler e os dados completos da fibragem, a geometria geométrica tridimensional da variedade preenchida.

## Verificador

`scripts/trefoil_orbifold_filling_stage522.py` verifica a fórmula, os valores críticos, a classificação por sinal da característica orbifold e a identificação das inclinações de fibra.

Os testes computacionais são auxiliares; a classificação decorre do cálculo da característica de Euler orbifold e do critério padrão de geometria dos orbifolds esféricos, euclidianos e hiperbólicos de dimensão dois.

## Bibliografia preliminar

- P. Orlik, *Seifert Manifolds*, fibragens de Seifert e invariantes.
- W. D. Neumann e F. Raymond, trabalhos sobre invariantes de variedades de Seifert.
- W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, geometria orbifold e fibragens.

Referências preliminares; edição, páginas e convenções devem ser conferidas antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
