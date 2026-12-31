# Índice das unidades ciclotômicas reais: uma base fundamental explícita

## 1. Problema e conclusão

Nos capítulos 24–25 foram definidas
\[
\alpha=\zeta_7+\zeta_7^{-1},\qquad
\beta=\zeta_7^2+\zeta_7^{-2},\qquad
\gamma=\zeta_7^3+\zeta_7^{-3}.
\]
Provamos a independência multiplicativa de \(\alpha,\beta\), mas ainda não conhecíamos o índice do subgrupo gerado.

Neste capítulo usamos a tabela clássica de unidades fundamentais de Cohen para o campo cúbico real de discriminante \(49\), e identificamos exatamente suas unidades com conjugadas de \(\alpha,\beta,\gamma\). Isso permite concluir:
\[
\boxed{\mathcal O_{K^+}^{\times}=\langle-1,\alpha,\beta\rangle,\qquad
[\mathcal O_{K^+}^{\times}:\langle-1,\alpha,\beta\rangle]=1.}
\]
A conclusão usa uma referência clássica para a fundamentalidade de um par; o verificador reproduz as identidades algébricas e a ação de Galois, não substitui a prova de fundamentalidade contida na referência.

## 2. Campo e convenções

Seja
\[
K^+=\mathbb Q(\zeta_7+\zeta_7^{-1}),\qquad
f(x)=x^3+x^2-2x-1.
\]
O campo tem grau \(3\), discriminante \(49\), assinatura \((3,0)\), grupo de Galois \(C_3\) e número de classe \(1\). A raiz \(\alpha\) de \(f\) gera o anel de inteiros:
\[
\mathcal O_{K^+}=\mathbb Z[\alpha].
\]
A base integral é \((1,\alpha,\alpha^2)\).

A automorfia \(\sigma(\zeta_7)=\zeta_7^2\) atua ciclicamente:
\[
\sigma(\alpha)=\beta,\qquad
\sigma(\beta)=\gamma,\qquad
\sigma(\gamma)=\alpha.
\]

## 3. Unidades fundamentais na tabela de Cohen

A tabela B.4 de Cohen para campos cúbicos totalmente reais lista, para o discriminante \(49\) e polinômio
\(x^3+x^2-2x-1\), o número de classe \(h=1\), o regulador \(R\approx0{,}5255\) e o par de unidades fundamentais, em coordenadas na base \((1,\alpha,\alpha^2)\):
\[
\varepsilon_1=(-1,1,1),\qquad
\varepsilon_2=(2,0,-1).
\]
Isto é,
\[
\varepsilon_1=\alpha^2+\alpha-1,\qquad
\varepsilon_2=2-\alpha^2.
\]
A tabela declara que esse par é um sistema de unidades fundamentais, não apenas duas unidades independentes.

Usando
\[
\alpha^3=-\alpha^2+2\alpha+1,
\]
obtemos
\[
\gamma=\zeta_7^3+\zeta_7^{-3}
=\alpha^3-3\alpha
=-\alpha^2-\alpha+1.
\]
Além disso, \(\beta=\alpha^2-2\). Portanto,
\[
\boxed{\varepsilon_1=-\gamma,\qquad \varepsilon_2=-\beta.}
\]

## 4. Transferência pela ação de Galois

Aplicando \(\sigma^2\) ao par fundamental:
\[
\sigma^2(\varepsilon_1)=-\sigma^2(\gamma)=-\beta,
\]
\[
\sigma^2(\varepsilon_2)=-\sigma^2(\beta)=-\alpha.
\]
Como \(\sigma^2\) é um automorfismo de \(K^+\), ele preserva o grupo de unidades e leva uma base fundamental a outra. Multiplicar geradores por \(-1\) e permutar sua ordem não altera o subgrupo gerado. Consequentemente,
\[
\langle-1,\varepsilon_1,\varepsilon_2\rangle
=\mathcal O_{K^+}^{\times}
\quad\Longrightarrow\quad
\langle-1,\alpha,\beta\rangle
=\mathcal O_{K^+}^{\times}.
\]
Logo o índice procurado é exatamente \(1\).

Esta conclusão fortalece o resultado do capítulo 25: a independência multiplicativa não apenas garante índice finito; a identificação com o par fundamental clássico determina o índice.

## 5. Regulador

A tabela de Cohen fornece \(R\approx0{,}5255\). Um cálculo de alta precisão para o campo fornece
\[
R=0.5254546821225723883388260454483245\ldots
\]
A matriz logarítmica de \(\alpha,\beta\), após omitir uma das três coordenadas, tem determinante em valor absoluto igual ao regulador, pois \(\alpha,\beta\) agora estão provados como geradores fundamentais módulo torsão.

O valor decimal é uma apresentação numérica do regulador; a prova de índice \(1\) acima vem da identificação com as unidades fundamentais da tabela clássica, não de coincidência decimal.

## 6. Verificador exato

O programa \`simulacoes/indice_unidades_ciclotomicas.py\`:
- reduz polinômios módulo \(f(x)\);
- verifica as identidades \(\beta=\alpha^2-2\), \(\gamma=-\alpha^2-\alpha+1\);
- verifica \(\varepsilon_1=-\gamma\) e \(\varepsilon_2=-\beta\);
- verifica a ação cíclica de \(\sigma\) e de \(\sigma^2\);
- confirma que o par transferido é \((-\beta,-\alpha)\).

O programa não descobre nem prova a fundamentalidade do par de Cohen. Essa é a entrada teórica citada explicitamente.

## 7. Consequência para o estudo de Whitehead

Temos agora uma base fundamental explícita para as unidades de \(K^+\). Isso fecha o problema do índice do subgrupo gerado por \(\alpha,\beta\) no grupo de unidades reais.

Ainda falta justificar, com a normalização integral precisa, como essa base se relaciona com uma base de \(\operatorname{Wh}(C_7)\). Mesmo uma descrição completa de \(\operatorname{Wh}(C_7)\) não fornece automaticamente as coordenadas de \(\tau(f)\): para isso continua necessária uma equivalência celular concreta e seu complexo de cadeias relativo.

## Referências

- H. Cohen, *A Course in Computational Algebraic Number Theory*, Graduate Texts in Mathematics 138, Springer, 1993, Tabela B.4 (campos cúbicos totalmente reais, discriminante \(49\)).
- LMFDB, “Number field 3.3.49.1: \(\mathbb Q(\zeta_7)^+\)”, dados de discriminante, assinatura, grupo de Galois e número de classe.
- NumberDB, “Regulators of cubic fields”, entrada de discriminante \(49\), com regulador de alta precisão e unidades fundamentais.
- L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer, 1997.
