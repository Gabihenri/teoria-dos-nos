# Etapa 327 — Sinal da longitude e orientação da fronteira — 15/12/2026

## Objetivo

Comparar o sinal da base periférica da cúspide com as convenções locais de meridiano positivo e longitude orientada ao longo da componente. A pergunta é se a inversão exata encontrada na Etapa 323 é um defeito de marcação ou justamente a correção necessária para um mapa periférico que preserve a orientação do exterior.

## Orientação da cúspide

As Etapas 325 e 326 estabeleceram:

[
\langle u_\mu\smile u_\lambda,[T]\rangle=+1,
]

com a orientação de \([T]\) sendo a orientação de fronteira induzida pela orientação tridimensional coerente da triangulação (fixada por (o_0=+1)). Portanto, a base ordenada \((\mu_s,\lambda_s)\) tem sinal positivo relativamente à orientação da superfície.

## Convenção local no exterior de um componente

Adotamos a orientação ambiente

[
\omega=dx\wedge dy\wedge dz,
]

a componente orientada no sentido \(+e_z\), e a orientação do disco normal \((e_x,e_y)\), de modo que

[
(e_z,e_x,e_y)
]

é uma base positiva do espaço ambiente. A borda positiva do disco é o meridiano positivo \(\mu=+e_\theta\). A longitude preferida orientada ao longo da componente é \(\lambda=+e_z\).

No toro de fronteira do exterior, o normal exterior aponta para dentro do tubo removido, isto é, \(-e_r\). Como

[
(-e_r,e_z,e_\theta)
]

é positivamente orientado, a base positiva da fronteira é \((\lambda,\mu)\), e não \((\mu,\lambda)\). Assim, a base ordenada (meridiano positivo, longitude preferida) tem sinal negativo relativamente à orientação de fronteira do exterior.

## Comparação dos dois modelos

A Etapa 323 verificou, em palavras livres, que

[
\lambda_s=\lambda_{\rm pref}^{-1}
]

para cada uma das três etiquetas possíveis de componente, enquanto a compatibilidade meridiana foi formulada mantendo o meridiano positivo.

Em coordenadas na base-alvo \((\mu,\lambda_{\rm pref})\), as duas possibilidades são:

1. Preservar meridiano e longitude: matriz \(I\). O grau orientado da aplicação entre as superfícies é \(-1\).
2. Preservar o meridiano e inverter a longitude: matriz

[
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
]

Como a base-alvo \((\mu,\lambda_{\rm pref})\) tem sinal negativo, essa matriz tem grau orientado \(+1\). Portanto, **a inversão da longitude é precisamente a escolha compatível com um mapa periférico que preserva a orientação e mantém o meridiano positivo**, sob as convenções locais declaradas.

O verificador `scripts/borromean_stage327_boundary_orientation_longitude_sign.py` usa os certificados das Etapas 323, 325, 326 e a convenção positiva de meridiano da Etapa 294. A CI [49483636582](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49483636582) concluiu com sucesso.

Certificado: `certificados/borromean_stage327_boundary_orientation_longitude_sign.json`.

## Correção interpretativa da Etapa 324

A Etapa 324 continua correta no seu escopo: nenhum dos oito automorfismos combinatórios do toro da cúspide atua por \(\operatorname{diag}(1,-1)\) na base interna \((\mu_s,\lambda_s)\). Mas isso não obstrui um mapa entre a cúspide e o toro-alvo de Meilhan, porque as bases ordenadas usadas nos dois lados têm orientações opostas.

Logo, não devemos tratar a inversão de longitude da Etapa 323 como incompatibilidade. Ela é exatamente o sinal esperado para preservar a orientação da superfície-alvo enquanto o meridiano positivo permanece fixo.

## Limites

1. A longitude-alvo é assumida orientada no sentido da componente.
2. O cálculo é local e periférico; não constrói um homeomorfismo global nem um caminho de basamento.
3. A cúspide *knot-strand* continua sem identificação com \(m_1,m_2,m_3\).
4. A escolha global de orientação dos tetraedros ainda precisa ser alinhada por um mapa geométrico marcado à orientação do diagrama.
5. Não se conclui que a representação semissimplicial e a apresentação de Wirtinger estejam identificadas como grupos periféricos marcados.

## Próxima etapa

Etapa 328: usar o sinal periférico agora compatibilizado para procurar um caminho de basamento e uma correspondência explícita entre o vértice-base da cúspide e um arco/meridiano do diagrama de Meilhan. Manter a simetria cíclica como liberdade até que um dado geométrico externo selecione a componente.
