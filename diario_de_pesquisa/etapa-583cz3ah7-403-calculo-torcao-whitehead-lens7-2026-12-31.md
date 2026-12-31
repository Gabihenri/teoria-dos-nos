# Etapa 583-CZ.3-AH.7.403 — cálculo da torção Whitehead da equivalência L(7,1) → L(7,2)

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Objetivo e base

Calculamos a torção do cone correto da etapa 402, não do cone antigo das etapas 395–398. Usamos as convenções de torsão de Davis–Kirk, seção 11.3, especialmente a regra para um complexo elementar
[
0\to R\xrightarrow{u}R\to0
]
concentrado nos graus (n,n-1):
[
\tau=(-1)^{n-1}[u]\in K_1(R).
]
Para o mapa de cadeias (f), a torção é a torção de seu cone (Definição 11.22).

## 2. Dados do mapa

Em (R=\mathbb Z[t]/(t^7-1)), temos
[
F_1=1+t+t^4+t^5,\qquad F_2=F_1,qquad
F_3=t-t^3+t^5.
]
O cone da etapa 402 tem diferenciais
[
d_1=(t^4-1,1),
quad
d_2=\begin{pmatrix}N&F_1\\0&-(t^2-1)\end{pmatrix},
]
[
d_3=\begin{pmatrix}t-1&F_1\\0&-N\end{pmatrix},
quad
d_4=\begin{pmatrix}F_3\\-(t^2-1)\end{pmatrix}.
]
A convenção de ordenação dos somandos do cone pode diferir da de Davis–Kirk; a permutação das bases altera apenas sinais, triviais no quociente de Whitehead.

## 3. Cancelamentos elementares

Todos os cancelamentos abaixo usam pivôs iguais a (1), e as mudanças de base têm determinante (1). Portanto, não acrescentam classe não trivial a (K_1(R)).

**Primeiro cancelamento.** Em (d_1=(t^4-1,1)), cancelamos o par correspondente ao pivô (1). O complexo reduz-se, no grau seguinte, à aplicação
[
g=(N,F_1):R^2\to R.
]

**Segundo cancelamento.** A identidade exata
[
(1+t^2)F_1-N=1
]
fornece uma seção (s=(-1,1+t^2)) de (g). Com (v=(0,1)), a matriz de mudança de base cujas colunas são (v,s) é
[
V=\begin{pmatrix}0&-1\\1&1+t^2\end{pmatrix},
qquad \det V=1.
]
Nessa base, (gV=(F_1,1)), e cancelamos novamente o pivô (1). O diferencial seguinte, restrito ao núcleo de (g), fica representado pela linha
[
((t-1)(1+t^2),1).
]

**Terceiro cancelamento.** Cancelamos o pivô (1) dessa última linha. O núcleo é gerado pelo vetor
[
(1,-(t-1)(1+t^2)).
]
A imagem de (d_4) é exatamente esse vetor multiplicado por (F_3), pois
[
(t-1)(1+t^2)F_3=t^2-1.
]
Assim, o cone é reduzido por mudanças de base de classe trivial ao complexo elementar
[
0\longrightarrow R\xrightarrow{F_3}R\longrightarrow0
]
concentrado nos graus (4) e (3).

## 4. (F_3) é uma unidade integral

Um inverso explícito em (R) é
[
F_3^{-1}=t^2-t^3+t^4-t^5+t^6.
]
A multiplicação dá
[
(t-t^3+t^5)(t^2-t^3+t^4-t^5+t^6)=1
quad\text{em }R.
]
Logo o complexo elementar residual é de fato acíclico e sua torsão está definida.

## 5. Classe em (operatorname{Wh}(C_7))

Pela regra de Davis–Kirk, como o diferencial residual está no grau (n=4),
[
\tau(f)=\tau(\operatorname{Cone}(f))=(-1)^3[F_3]=-[F_3].
]
Isto é, em notação multiplicativa, a classe é ([F_3]^{-1}). A igualdade vale na convenção de torsão fixada nesta etapa; trocar a convenção global de torsão inverte todas as classes.

No corpo ciclotômico, com
[
\alpha=\zeta_7+\zeta_7^{-1},\qquad
\beta=\zeta_7^2+\zeta_7^{-2},
]
temos a identidade exata
[
F_3(\zeta_7)=\zeta_7^3\alpha^{-2}\beta^{-1}.
]
O fator (\zeta_7^3) é uma raiz da unidade e representa unidade trivial no quociente de Whitehead. Portanto,
[
[F_3]\longleftrightarrow\alpha^{-2}\beta^{-1}
\quad\text{em }E_0.
]
Consequentemente,
[
\boxed{\tau(f)\longleftrightarrow\alpha^2\beta\in E_0.}
]

Usando a base integral do capítulo 29,
[
\eta_1=\alpha\beta^{-1},\qquad\eta_2=\beta^3,
]
temos
[
\alpha^2\beta=\eta_1^2\eta_2.
]
Assim, as coordenadas da torção na base ((\eta_1,\eta_2)) são
[
oxed{(2,1).}
]
A classe é não nula. Logo a equivalência específica construída não é simples-homotópica, em concordância com a classificação simples-homotópica dos espaços lens.

## 6. Verificação computacional exata

Foi adicionado `simulacoes/torcao_whitehead_lens_7.py`. O script verifica:
- as equações de cadeia do mapa;
- a identidade de seção ((1+t^2)F_1-N=1);
- a identidade de cancelamento ((t-1)(1+t^2)F_3=t^2-1);
- o inverso integral de (F_3) em (mathbb Z[C_7]);
- a identidade ciclotômica (F_3(\zeta_7)=\zeta_7^3\alpha^{-2}\beta^{-1}).

**Execução local concluída:** o script SymPy terminou com a mensagem
`OK: all exact identities verified`.
Não foi executada CI do GitHub.

## 7. Estado epistemológico

- Equivalência homotópica específica e mapa celular: construídos/aplicados conforme Davis–Kirk.
- Cone correto: derivado na etapa 402.
- Redução do cone por três cancelamentos com pivôs unitários: cálculo algébrico explícito.
- Unidade (F_3) e inverso em (\mathbb Z[C_7]): verificados exatamente.
- Classe da torção, na convenção Davis–Kirk: (\alpha^2\beta), coordenadas ((2,1)) na base ((\eta_1,\eta_2)).
- Não nulidade: imediata das coordenadas não nulas em (E_0\cong\mathbb Z^2).
- CI remota: não executada.

## Referências

- James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, §11.3, Definições 11.21–11.22, regra de torsão de complexo elementar; §11.6, Teorema 11.35 e equações (11.8)–(11.10. https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf
- Repositório, capítulo 29: `docs/pesquisa/29-indice-bass-whitehead-c7.md`, identificação (\operatorname{Wh}(C_7)\cong E_0) e base ((\eta_1,\eta_2)).
