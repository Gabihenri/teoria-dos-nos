# Etapa 337 — Quociente finito equivariantes \(A_4\) — 15/12/2026

## Resultado

A CI [49489171522](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49489171522) passou. O certificado está em:

`certificados/borromean_stage337_A4_equivariant_finite_quotient.json`.

Construímos um quociente finito não abeliano do grupo orbifold:

[
\boxed{\Gamma=G\rtimes C_3\twoheadrightarrow
V_4\rtimes C_3\cong A_4.}
]

O quociente é compatível com a simetria geométrica: os três meridianos são enviados aos três elementos não triviais de \(V_4\), e a simetria de ordem três os permuta ciclicamente.

## 1. Imagens dos meridianos

Usamos as permutações de quatro letras, com composição \(a\circ b\):

[
\begin{aligned}
\rho(m_1)&=(01)(23),\\
\rho(m_2)&=(02)(13),\\
\rho(m_3)&=(03)(12).
\end{aligned}
]

Elas geram o grupo de Klein:

[
V_4=\{1,\rho(m_1),\rho(m_2),\rho(m_3)\}.
]

A imagem do gerador orbifold \(t\) é a permutação

[
q=(0\ 2\ 1),
]

que satisfaz \(q^3=1\) e:

[
q\rho(m_1)q^{-1}=\rho(m_2),\quad
q\rho(m_2)q^{-1}=\rho(m_3),\quad
q\rho(m_3)q^{-1}=\rho(m_1).
]

## 2. Imagens na base de Tietze

Pela transformação inversa da Etapa 329:

[
\boxed{
\rho(g_{68})=(03)(12),\quad
\rho(g_{665})=(01)(23),\quad
\rho(g_{668})=(03)(12).
}
]

O verificador avalia exatamente os dois relatores reduzidos e confirma que ambos vão à identidade. Também confirma, nos três geradores, que a automorfia \(\sigma\) é transportada para a conjugação por \(q\).

As imagens geram um grupo de ordem 12, inteiramente contido em \(A_4\); portanto, o quociente obtido é exatamente:

[
V_4\rtimes C_3\cong A_4.
]

## 3. Subgrupos de ordem três

O grupo \(A_4\) tem oito elementos de ordem três, agrupados em quatro subgrupos cíclicos de ordem três. A conjugação por \(A_4\) age transitivamente nesses quatro subgrupos. O centralizador de \(q\) em \(A_4\) tem ordem três.

Assim, qualquer estabilizador local de isotropia de ordem três tem imagem em um dos quatro subgrupos conjugados de \(A_4\).

## 4. Consequência para o enlace singular

Este quociente é um teste não abeliano e equivariantes da extensão \(G\rtimes C_3\), mas **não distingue eixos singulares diferentes**: todos os subgrupos cíclicos de ordem três em \(A_4\) são conjugados.

Portanto, o quociente não fornece o número de componentes do enlace geodésico singular. Para avançar nessa questão, precisamos de um quociente mais refinado ou de uma classificação direta das classes de conjugação em \(\Gamma\).


## 5. Redução abeliana da equação de cociclo

A mesma CI também executou o verificador scripts/borromean_stage337_nonabelian_cocycle_reduction.py e preservou o certificado certificados/borromean_stage337_nonabelian_cocycle_reduction.json.

Para um elemento \(g t\) ter ordem três, a condição exata é

\[
N_\sigma(g)=g\,\sigma(g)\,\sigma^2(g)=1.
\]

A conjugação torcida por \(h\in G\) transforma \(g\) em

\[
g' = h g \sigma(h^{-1}).
\]

Na abelianização \(H_1(G)=\mathbb Z^3\), a ação de \(\sigma\) permuta ciclicamente as três classes meridianas. Portanto,

\[
N=I+\sigma+\sigma^2
=\begin{pmatrix}
1&1&1\\
1&1&1\\
1&1&1
\end{pmatrix}.
\]

O verificador prova, por cálculo integral de reticulados, que

\[
\ker N=\{(a,b,c):a+b+c=0\}
=\operatorname{im}(I-\sigma).
\]

Logo,

\[
H^1(C_3,H_1(G))=\ker N/\operatorname{im}(I-\sigma)=0.
\]

Consequência: toda classe de conjugação torcida de elementos \(g t\) de ordem três admite um representante com \([g]=0\) em \(H_1(G)\), isto é, com \(g\in[G,G]\).

Isso não calcula a cohomologia não abeliana \(H^1(C_3,G)\), nem prova que todas as classes sejam conjugadas à classe de \(t\). A classificação dos eixos singulares continua aberta.

## 6. Limites e próxima etapa

Ainda não encontramos:
- o gerador primitivo \(h\) de \(\operatorname{Fix}_G(\sigma)\cong\mathbb Z\) como palavra nos geradores de Tietze;
- as soluções da equação de cociclo não abeliano
  \[
  g\,\sigma(g)\,\sigma^2(g)=1;
  \]
- a classificação das soluções módulo conjugação torcida;
- o número de componentes do enlace singular.

**Etapa 338:** atacar a equação de cociclo usando a apresentação de dois geradores e dois relatores, começando por uma busca controlada de palavras curtas e certificando cada solução por redução exata. O objetivo é obter candidatos a classes de conjugação de subgrupos \(C_3\), sem interpretar uma busca limitada como classificação completa.
