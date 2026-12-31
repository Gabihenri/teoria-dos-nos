# Etapa 583-CZ.3-AH.7.404 — segundo multiplicador admissível e invariância da classe calculada

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Motivação

Para (L(7,1)\to L(7,2)), a congruência de Davis–Kirk admite os multiplicadores (a=2) e (a=5=-2\pmod7), pois
[
2^2\cdot2\equiv5^2\cdot2\equiv1\pmod7.
]
A etapa 403 calculou a torção para (a=2). Nesta etapa verificamos o segundo representante admissível, sem repetir os cancelamentos completos do cone.

## 2. Mapa para (a=5)

Mantendo (r=1), (r'=4), a fórmula de Davis–Kirk dá
[
F_1^{(5)}=\sum_{j=0}^{9}t^{4j}
=t^6+t^5+2t^4+t^3+t^2+2t+2
]
em (R=\mathbb Z[t]/(t^7-1)). Escolhemos (F_2^{(5)}=F_1^{(5)}) e (eta=-7), obtendo
[
F_3^{(5)}=(1+t+t^2+t^3+t^4)F_1^{(5)}-7N
=-t^6+t^4+t.
]
A augmentation é (1).

Atenção à convenção: para (a=5), as diferenciais do domínio são (t^5-1,N,t^5-1), enquanto as do contradomínio permanecem (t^4-1,N,t-1). Não se pode reutilizar (t^2-1) do caso (a=2).

## 3. Verificações de cadeia

As identidades exatas são
[
(t^4-1)F_1^{(5)}=t^5-1,
]
[
(t-1)F_3^{(5)}=(t^5-1)F_2^{(5)}.
]
A equação central (NF_2^{(5)}=F_1^{(5)}N) é automática pela comutatividade do anel.

Um inverso integral de (F_3^{(5)}) é
[
(F_3^{(5)})^{-1}=t^6+t^3-t^2+t-1.
]
A multiplicação em (R) dá (1), de modo que o pivô residual é uma unidade.

## 4. Classe ciclotômica

No anel ciclotômico (O=\mathbb Z[\zeta_7]), verificamos
[
F_3^{(5)}(\zeta_7)
=\zeta_7^6\alpha^{-2}\beta^{-1},
]
com (alpha=\zeta_7+\zeta_7^{-1}) e (eta=\zeta_7^2+\zeta_7^{-2}).

Como (\zeta_7^6) é uma unidade trivial no quociente de Whitehead,
[
[F_3^{(5)}]=\alpha^{-2}\beta^{-1}
quad\text{em }\operatorname{Wh}(C_7).
]
A mesma regra de sinal usada na etapa 403 dá
[
\tau(f_5)=\alpha^2\beta,
]
com coordenadas ((2,1)) na base ((\eta_1,\eta_2)).

Portanto, os dois representantes admissíveis (a=2) e (a=5) examinados produzem a mesma classe em (\operatorname{Wh}(C_7)), sob as convenções de torsão e bases fixadas.

## 5. Verificação computacional

O verificador `simulacoes/torcao_whitehead_lens_7.py` foi ampliado para testar:
- a cadeia do mapa para (a=5), usando corretamente a diferencial (t^5-1) no domínio;
- o inverso integral de (F_3^{(5)});
- a identidade ciclotômica que produz a mesma classe de Whitehead.

As identidades foram conferidas por redução polinomial exata em (\mathbb Z[t]/(t^7-1)) e (\mathbb Z[t]/(\Phi_7(t))). Não foi executada CI remota.

## 6. Consequência e limite

A concordância entre os dois multiplicadores admissíveis fornece evidência adicional de que a classe ((2,1)) não depende da escolha entre (a=2) e (a=-2) nesta construção. Isso **não** demonstra uma fórmula geral para todos os espaços lens nem independência sob todas as escolhas de equivalência homotópica; tais afirmações exigiriam análise das classes de homotopia e da ação dos automorfismos nos grupos de Whitehead.

## 7. Estado epistemológico

- Segundo mapa admissível (a=5): construído pelas fórmulas Davis–Kirk.
- Equações de cadeia e inverso de (F_3^{(5)}): verificados exatamente.
- Classe de Whitehead: coincide com (alpha^2\beta), coordenadas ((2,1)).
- Generalização para (L(p,q)): em aberto.
- CI remota: não executada.

