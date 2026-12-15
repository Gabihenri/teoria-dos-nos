# Etapa 335 — Grupo orbifold, cúspide e volume exato — 15/12/2026

## Resultado registrado

A Etapa 335 constrói a apresentação do grupo orbifold do quociente pela simetria de ordem três e registra a cúspide e o volume.

O grupo é o produto semidireto:

[
\Pi=G\rtimes_{\sigma} C_3,
\qquad t^3=1,
\qquad tgt^{-1}=\sigma(g).
]

Na base de Tietze \((g_{68},g_{665},g_{668})\), a apresentação conserva os dois relatores independentes \(A,B\) do grupo do complemento e acrescenta as relações de conjugação pela automorfia \(\sigma\) da Etapa 332.

## 1. Cúspide do quociente

A simetria permuta transitivamente as três cúspides. O estabilizador de uma cúspide individual em \(C_3\) é trivial; por isso, a órbita das três extremidades produz uma única cúspide no quociente, com grupo periférico:

[
\pi_1(T^2)\cong\mathbb Z^2.
]

A marcação periférica pode ser tomada como \((m_1,\lambda_1^{-1})\), com as outras duas marcações relacionadas pela ação de \(t\).

## 2. Estabilizador de um eixo singular

O certificado registra a estrutura:

[
C_{\Pi}(t)\cong C_3\times\mathbb Z,
\qquad
C_G(t)=\operatorname{Fix}_G(\sigma)\cong\mathbb Z.
]

O fator infinito cíclico corresponde às translações ao longo de um eixo geodésico fixo. Seu gerador primitivo \(h\) ainda não foi identificado como palavra nos geradores \(g_{68},g_{665},g_{668}\).

## 3. Volume exato

O complemento hiperbólico de Borromean decompõe-se em dois octaedros ideais regulares. Denotando por \(v_8\) o volume de um octaedro ideal regular:

[
\operatorname{Vol}(M)=2v_8.
]

Como o quociente tem grau três:

[
\boxed{\operatorname{Vol}(M/C_3)=\frac{2v_8}{3}.}
]

## 4. Limites

- O número de componentes do enlace geodésico singular permanece indeterminado.
- O gerador primitivo \(h\) de \(\operatorname{Fix}_G(\sigma)\) ainda não está expresso como palavra.
- Comprimentos geodésicos, comprimentos complexos e forma da cúspide do quociente não foram calculados.

Certificado: `certificados/borromean_stage335_orbifold_group_and_volume.json`.
Verificador: `scripts/borromean_stage335_orbifold_group_and_volume.py`.

## Continuação

A Etapa 336 calcula a abelianização do grupo orbifold e as restrições homológicas sobre os meridianos singulares.
