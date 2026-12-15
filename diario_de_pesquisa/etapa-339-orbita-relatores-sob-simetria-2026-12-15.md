# Etapa 339 — Órbita dos relatores sob a simetria — 15/12/2026

## Objetivo

A Etapa 338 mostrou apenas que os cociclos que já satisfazem a norma como identidade livre são coboundários. A etapa atual começa a parte que faltava: a relação entre a ação de ordem três e o fecho normal dos dois relatores da apresentação.

Usamos (a=g_{68}), (b=g_{665}), (c=g_{668}), com
[
\sigma(a)=a^{-1}bc,\quad \sigma(b)=a^{-1}b,\quad \sigma(c)=b^{-1}.
]

Os relatores reduzidos são
[
A=a^{-1}bc b^{-1}ab a^{-1}c^{-1}ab^{-1},
]
[
B=a^{-1}bc^{-1}b^{-1}ca b^{-1}c^{-1}bc.
]

## Cálculo exato na palavra livre

Por substituição letra a letra e redução livre, o verificador obtém:
[
\begin{aligned}
\sigma(A)={}&c^{-1}b^{-1}ca^{-1}bc^{-1}b^{-1}ab a^{-1}bc b^{-1}a,\\
\sigma(B)={}&c^{-1}ab^{-1}a^{-1}bc b^{-1}ab a^{-1}.
\end{aligned}
]

As segundas imagens são:
[
\begin{aligned}
\sigma^2(A)={}&ab^{-1}c^{-1}bc a^{-1}bc^{-1}b^{-1}c,\\
\sigma^2(B)={}&ba^{-1}bc b^{-1}ac^{-1}b^{-1}ca^{-1}bc^{-1}b^{-1}a.
\end{aligned}
]

Também se verifica exatamente que (sigma^3(A)=A), (sigma^3(B)=B), e que (sigma^3) fixa cada gerador.

## Observação importante

Nenhuma das palavras (sigma(A),sigma(B)) coincide literalmente, após redução livre, com (A^{\pm1}) ou (B^{\pm1}). Isso **não** significa que a ação falhe em preservar o grupo: a preservação do fecho normal pode ocorrer por produtos de conjugados dos relatores.

O resultado mostra que não basta procurar uma permutação literal dos dois relatores. Precisamos de certificados no fecho normal, ou de transportar cuidadosamente a permutação dos relatores de Wirtinger através da transformação de Nielsen da Etapa 329.

## Estado do resultado

- Órbita livre dos relatores calculada exatamente.
- Identidade de ordem três verificada em (F(a,b,c)).
- Nenhum certificado explícito de fecho normal foi produzido nesta etapa.
- Nenhuma classificação de (H^1(C_3,G)) é alegada.
- O número de componentes do enlace singular continua em aberto.

## Próxima obrigação

Construir palavras (u_i,v_i) tais que (sigma(A)) e (sigma(B)) sejam produtos explícitos de conjugados de (A^{\pm1},B^{\pm1}), ou derivar tais expressões da apresentação de Wirtinger e validar a substituição de Nielsen. Só depois será legítimo enumerar cociclos no quociente com certificados de igualdade.

**Classificação:** cálculo exato em grupo livre; etapa preparatória, não resultado de completude. Bibliografia preliminar; sem alegação de originalidade ou prioridade.
