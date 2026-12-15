# Etapa 329 — Isomorfismo de Nielsen com a apresentação de Wirtinger — 15/12/2026

## Resultado principal

Foi construída e verificada uma transformação de Nielsen explícita que identifica a apresentação semissimplicial reduzida com a apresentação de Wirtinger do enlace de Borromean. A identificação também transporta os ciclos periféricos: o meridiano da cúspide vai para \(m_1\), e a longitude vai para a inversa da longitude preferida da componente 1, com o sinal exigido pela Etapa 327.

A CI [49485358128](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49485358128) concluiu com sucesso.

Certificado: `certificados/borromean_stage329_explicit_wirtinger_isomorphism.json`.
Verificador: `scripts/borromean_stage329_explicit_wirtinger_isomorphism.py`.

## 1. Apresentação semissimplicial após Tietze

A Etapa 318 eliminou 670 geradores e deixou:

[
\langle g_{68},g_{665},g_{668}\mid A,B\rangle,
]

com 14 relatores listados, mas apenas duas palavras distintas após redução livre:

[
\begin{aligned}
A={}&g_{68}^{-1}g_{665}g_{668}g_{665}^{-1}g_{68}g_{665}
 g_{68}^{-1}g_{668}^{-1}g_{68}g_{665}^{-1},\\
B={}&g_{68}^{-1}g_{665}g_{668}^{-1}g_{665}^{-1}g_{668}
 g_{68}g_{665}^{-1}g_{668}^{-1}g_{665}g_{668}.
\end{aligned}
]

## 2. Transformação de Nielsen

Definimos o homomorfismo de grupos livres \(\phi\) por:

[
\boxed{
\begin{aligned}
g_{68}&\longmapsto m_1m_2^{-1},\\
g_{665}&\longmapsto m_1,\\
g_{668}&\longmapsto m_3^{-1}.
\end{aligned}}
]

O inverso explícito \(\psi\) é:

[
\boxed{
\begin{aligned}
m_1&\longmapsto g_{665},\\
m_2&\longmapsto g_{68}^{-1}g_{665},\\
m_3&\longmapsto g_{668}^{-1}.
\end{aligned}}
]

O verificador compõe as duas aplicações em cada gerador e confirma identidades exatas no grupo livre. Portanto, \(\phi\) é um automorfismo livre, não apenas uma atribuição de palavras.

## 3. Imagens dos relatores

Sejam \(R_1,R_2,R_3\) os três relatores da apresentação de Wirtinger reduzida, conforme a Etapa 186. A substituição exata fornece:

[
\phi(A)=C R_3^{-1}C^{-1},
\qquad
C=m_1m_2m_1^{-1}m_3^{-1},
]

e

[
\phi(B)=R_2^{-1}.
]

Assim, os dois relatores semissimpliciais geram, após a mudança livre de base, o mesmo subgrupo normal que \(R_2,R_3\).

## 4. Redundância do terceiro relator de Wirtinger

Também foi verificada uma identidade livre explícita que prova que \(R_1\) pertence ao fecho normal de \(R_2,R_3\). Defina:

[
U=m_1m_2m_3^{-1},\qquad
V=m_3m_1^{-1}m_3^{-1},
]

[
P=(m_2^{-1}R_2m_2)(VR_3V^{-1}).
]

A redução livre confirma:

[
\boxed{R_1=UP^{-1}U^{-1}.}
]

Logo, a apresentação de Wirtinger completa é equivalente à apresentação de três geradores com os dois relatores \(R_2,R_3\). Combinando essa identidade com \(\phi(A),\phi(B)\), obtemos um isomorfismo entre os grupos apresentados.

## 5. Transporte periférico

A Etapa 328 deu:

[
\mu_s=g_{665},
\qquad
\lambda_s=[g_{68}^{-1}g_{665},g_{668}].
]

Sob \(\phi\):

[
\boxed{\phi(\mu_s)=m_1.}
]

Além disso,

[
\begin{aligned}
\phi(\lambda_s)
&=[m_2,m_3^{-1}]\\
&=m_2m_3^{-1}m_2^{-1}m_3\\
&=\lambda_1^{-1},
\end{aligned}
]

onde a longitude preferida de Meilhan para a componente 1 é

[
\lambda_1=m_3^{-1}m_2m_3m_2^{-1}.
]

A inversão é exatamente a compatível com a orientação de fronteira e com o meridiano positivo, como demonstrado na Etapa 327.

## 6. Conclusão

**Demonstrado algebricamente:** a apresentação semissimplicial reduzida e a apresentação de Wirtinger do enlace de Borromean são isomorfas por uma transformação de Nielsen explícita. A aplicação transporta a periferia escolhida para a periferia da componente 1:

[
(\mu_s,\lambda_s)\longmapsto(m_1,\lambda_1^{-1}).
]

Isso é uma identificação algébrica marcada das apresentações e de seus ciclos periféricos, não apenas uma coincidência em \(S_3\).

## 7. Limites geométricos que permanecem

1. A escolha de \(m_1\) é uma marcação explícita entre três opções ciclicamente simétricas. A triangulação, isoladamente, não escolhe intrinsecamente \(m_1\) em vez de \(m_2\) ou \(m_3\).
2. Não foi construído um homeomorfismo ambiente nem uma isotopia entre o modelo geométrico da triangulação e o diagrama.
3. Não foi construído um caminho geométrico de basamento entre o vértice-base da cúspide e o ponto-base do diagrama.
4. A isomorfia de grupos periféricos não identifica, por si só, a realização geométrica específica do mapa.

Portanto, o resultado fecha a identificação **algébrica** com uma componente escolhida e deixa em aberto a realização geométrica marcada.

## Próxima etapa

Etapa 330: auditar a escolha cíclica \(m_1\leftrightarrow m_2\leftrightarrow m_3\) e construir as duas aplicações correspondentes por simetria. Depois, procurar um caminho ambiente ou uma triangulação comum que realize geometricamente a marcação, sem confundir a isomorfia algébrica já provada com uma isotopia ainda não construída.
