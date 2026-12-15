# Etapa 340 — Certificados explícitos no fecho normal — 15/12/2026

## Objetivo

Fechar a lacuna identificada na Etapa 339: provar diretamente que a automorfia \(\sigma\) preserva o fecho normal dos relatores da apresentação reduzida
\[
G=\langle a,b,c\mid A,B\rangle,
\quad a=g_{68},\ b=g_{665},\ c=g_{668}.
\]

A estratégia é transportar a ação para a apresentação de Wirtinger por meio do isomorfismo marcado \(\phi\) da Etapa 329. Na apresentação de Wirtinger, \(\tau\) permuta ciclicamente \(m_1,m_2,m_3\), e consequentemente
\[
R_1\xrightarrow{\tau}R_2\xrightarrow{\tau}R_3\xrightarrow{\tau}R_1.
\]

A compatibilidade \(\phi\circ\sigma=\tau\circ\phi\) é verificada nos três geradores. As aplicações \(\phi,\psi\) são verificadas como inversas livres.

## Certificado redundante de Wirtinger

A Etapa 329 fornece a identidade exata
\[
R_1=U P^{-1}U^{-1},
\qquad
P=(m_2^{-1}R_2m_2)(V R_3V^{-1}),
\]
com
\[
U=m_1m_2m_3^{-1},\qquad V=m_3m_1^{-1}m_3^{-1}.
\]
A igualdade é confirmada por redução livre. Logo \(R_1\) é produto de conjugados de \(R_2^{\pm1},R_3^{\pm1}\).

## Certificado explícito para \(\sigma(A)\)

Seja
\[
y=g_{68}^{-1}g_{665}g_{668}^{-1}g_{665}^{-1}g_{68}g_{665}^{-1}.
\]
A substituição de Nielsen e a identidade redundante acima dão a igualdade livre exata
\[
\boxed{\sigma(A)=B^{-1}\,yA^{-1}y^{-1}.}
\]
Portanto \(\sigma(A)\) pertence ao fecho normal de \(A,B\).

## Certificado explícito para \(\sigma(B)\)

Com
\[
z=g_{668}^{-1}g_{68}g_{665}^{-1},
\]
a igualdade livre exata é
\[
\boxed{\sigma(B)=zAz^{-1}.}
\]
Logo \(\sigma(B)\) também pertence ao fecho normal.

## Conclusão algébrica

As duas identidades provam que \(\sigma\) preserva o subgrupo normal que define \(G\), portanto induz um endomorfismo de \(G\). Como \(\sigma^3=\mathrm{id}\) já foi verificado no grupo livre, o endomorfismo induzido é invertível, com inversa \(\sigma^2\), e tem ordem exatamente 3 (a ação não é trivial).

Este é um fechamento efetivo da lacuna técnica da Etapa 339: a simetria de ordem três está bem definida na apresentação reduzida por certificados explícitos de fecho normal.

## O que ainda não foi resolvido

Isto **não** classifica os cociclos
\[
g\sigma(g)\sigma^2(g)=1
\]
módulo conjugação torcida. Também não prova completude de uma enumeração, não determina as classes de conjugação dos subgrupos \(C_3\) de \(\Gamma\), nem o número total de componentes do enlace geodésico singular.

O próximo passo será aproveitar a apresentação agora certificada para construir certificados de igualdade no quociente para candidatos de cociclo e, em separado, buscar um argumento de completude.

## Reprodutibilidade

O verificador \texttt{scripts/borromean_stage340_explicit_normal_closure_sigma.py} reconstrói as substituições a partir dos certificados das Etapas 329 e 332, verifica as identidades de Nielsen, a permutação dos relatores, a identidade redundante de \(R_1\), e as duas expressões em \(A,B\) por redução livre exata.

**Classificação:** prova algébrica exata de invariância do relator normal; sem alegação de originalidade ou prioridade. Bibliografia permanece preliminar.
