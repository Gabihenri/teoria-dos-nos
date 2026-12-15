# Etapa 526 — ordem da fibra regular e centro dos grupos — 15/12/2026

## Objetivo

Determinar quando a classe da fibra regular \(h\) tem ordem finita ou infinita no grupo fundamental das cirurgias de Dehn no trevo, e separar o que pode ser deduzido da homologia do que exige a classificação geométrica ou a apresentação completa.

## Dados algébricos

Mantemos a apresentação da etapa 525:
\[
\pi_1(M_{p/q})=
\langle a,b,h\mid a^2=h,\ b^3=h,\ [h,a]=[h,b]=1,\ \mu^{p-6q}h^q=1\rangle,
\quad \mu=ab^{-1}.
\]
Escrevemos \(\Delta=|p-6q|\), com \(\gcd(p,q)=1\), e excluímos inicialmente \(\Delta=0\).

A homologia é
\[
H_1(M_{p/q})\cong
\begin{cases}
\mathbb Z/|p|\mathbb Z,&p\ne0,\\
\mathbb Z,&p=0.
\end{cases}
\]
Na abelianização, \(\mu\) gera \(H_1\) e \(h=6\mu\). Portanto, para \(p\ne0\), a imagem de \(h\) em \(H_1\) tem ordem
\[
\boxed{\operatorname{ord}_{H_1}([h])=\frac{|p|}{\gcd(|p|,6)}}.
\]
Para \(p=0\), \([h]=6[\mu]\) tem ordem infinita em \(H_1\), logo \(h\) também tem ordem infinita no grupo fundamental.

Se \(h\) tem ordem finita no grupo, essa ordem é múltipla da ordem da sua imagem em qualquer quociente, em particular em \(H_1\). A recíproca não é válida: a abelianização, isoladamente, não determina a ordem exata de \(h\).

## Classificação finita/infinita pela geometria

Para \(\Delta>0\), a base orbifold é \(S^2(2,3,\Delta)\).

- \(1\le\Delta\le5\): a base orbifold é esférica e a variedade fechada orientável de Seifert tem geometria esférica. Seu grupo fundamental é finito; consequentemente, \(h\) tem ordem finita.
- \(\Delta=6\): a base é euclidiana. Se \(p=0\), então a inclinação primitiva é \((0,\pm1)\), \(e=0\) e a geometria é \(E^3\). Se \(p\ne0\), \(e\ne0\) e a geometria é Nil. Em ambos os casos, o subgrupo da fibra regular é infinito cíclico.
- \(\Delta\ge7\): a base é hiperbólica e \(e\ne0\); a geometria é \(\widetilde{SL_2\mathbb R}\). A fibra regular gera um subgrupo infinito cíclico.

Assim, nesta família:
\[
\boxed{
\operatorname{ord}(h)<\infty \iff 1\le\Delta\le5
}
\]
e
\[
\boxed{
\operatorname{ord}(h)=\infty \iff \Delta\ge6.
}
\]
O preenchimento paralelo à fibra, \(\Delta=0\), permanece fora dessa classificação.

## Centro do grupo

A fibra regular é central na apresentação. Para os casos com base orbifold hiperbólica ou euclidiana, o grupo triangular orientado da base tem centro trivial; a sequência de Seifert identifica então o centro do grupo total com o subgrupo gerado pela fibra:
\[
Z(\pi_1(M_{p/q}))=\langle h\rangle\cong\mathbb Z
\quad(\Delta\ge6).
\]
Nos casos esféricos, o grupo total é finito e \(h\) é central. Como o quociente triangular tem centro trivial para \(\Delta=2,3,4,5\), o centro é precisamente a fibra; para \(\Delta=1\), o quociente triangular é trivial e o próprio grupo é gerado por \(h\). Portanto, também nesses casos \(Z(\pi_1)=\langle h\rangle\), agora um grupo cíclico finito.

A etapa não afirma uma fórmula universal para a ordem exata de \(h\) nos casos esféricos. A fórmula obtida via \(H_1\) é apenas a ordem da imagem de \(h\) na abelianização e fornece um divisor da ordem de \(h\), não necessariamente a própria ordem.

## Exemplos

| \((p,q)\) | \(\Delta\) | Geometria | Ordem de \([h]\) em \(H_1\) | Ordem de \(h\) no grupo |
|---|---:|---|---:|---|
| \((1,0)\) | 1 | Esférica | 1 | Finita |
| \((7,1)\) | 1 | Esférica | 7 | Finita |
| \((8,1)\) | 2 | Esférica | 4 | Finita |
| \((12,1)\) | 6 | Nil | 2 | Infinita |
| \((0,1)\) | 6 | \(E^3\) | Infinita | Infinita |
| \((5,2)\) | 7 | \(\widetilde{SL_2\mathbb R}\) | 5 | Infinita |

## Inclinação paralela à fibra

Para \(\Delta=0\), as únicas inclinações primitivas são \((6,1)\) e \((-6,-1)\). A relação de preenchimento mata \(h\). A fibragem Seifert descrita para \(\Delta>0\) degenera nesse preenchimento; o grupo e seu centro devem ser estudados por separado.

## Verificador

O script scripts/trefoil_fiber_center_stage526.py testa a classificação finita/infinita, a ordem da imagem de \(h\) na homologia e a restrição de divisibilidade para elementos de ordem finita. A rotina não tenta inferir a ordem exata de \(h\) a partir de \(H_1\), evitando confundir a ordem de um elemento com a ordem de sua imagem na abelianização.

## Referências preliminares

- P. Orlik, *Seifert Manifolds*, para grupos fundamentais, fibra central e invariantes de Seifert.
- W. P. Thurston, *The Geometry and Topology of Three-Manifolds*, para geometrias de Seifert e grupos triangulares.
- D. Rolfsen, *Knots and Links*, para grupo do trevo, sistema periférico e cirurgia de Dehn.

Conferir edição, páginas e convenções de orientação antes de citação formal. Não há alegação de originalidade.

## Homologação

Aguardar CI.
