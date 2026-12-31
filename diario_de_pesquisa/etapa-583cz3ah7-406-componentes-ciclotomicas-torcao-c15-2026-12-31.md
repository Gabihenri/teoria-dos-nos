# Etapa 583-CZ.3-AH.7.406 — componentes ciclotômicas e normas da unidade residual em C15

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Ponto de partida

Damos continuidade exclusivamente ao representante (a=4) construído na etapa 405:
[
F_3(t)=(1+t+t^2+t^3)^2-N,qquad
N=1+t+\cdots+t^{14},
]
em (R=\mathbb Z[t]/(t^{15}-1)). A etapa 405 já forneceu um inverso integral explícito de (F_3). Não repetimos esse cálculo; usamos a unidade para estudar suas imagens nas componentes ciclotômicas racionais.

## 2. Decomposição racional relevante

A fatoração
[
t^{15}-1=\Phi_1(t)\Phi_3(t)\Phi_5(t)\Phi_{15}(t)
]
induz, após tensorizar com (\mathbb Q), a decomposição
[
\mathbb Q[C_{15}]\cong
\mathbb Q\times\mathbb Q(\zeta_3)\times
\mathbb Q(\zeta_5)\times\mathbb Q(\zeta_{15}).
]
A componente trivial é a augmentation (F_3(1)=1). Nas componentes não triviais, (N(\zeta_d)=0), de modo que
[
F_3(\zeta_d)=(1+\zeta_d+\zeta_d^2+\zeta_d^3)^2.
]

## 3. Avaliações exatas

Reduzindo nos respectivos anéis ciclotômicos, obtemos:
[
F_3(\zeta_3)=1,
\qquad
F_3(\zeta_5)=\zeta_5^3,
]
e
[
F_3(\zeta_{15})=
1+2\zeta_{15}+3\zeta_{15}^2+4\zeta_{15}^3
+3\zeta_{15}^4+2\zeta_{15}^5+\zeta_{15}^6.
]
A última expressão é a redução de ((1+t+t^2+t^3)^2) módulo (\Phi_{15}(t)).

## 4. Normas algébricas

Os resultantes exatos
[
\operatorname{Res}(\Phi_d,F_3)=
N_{\mathbb Q(\zeta_d)/\mathbb Q}(F_3(\zeta_d))
]
foram calculados para (d=3,5,15):
[
N_3=1,\qquad N_5=1,\qquad N_{15}=1.
]
Isso confirma, em cada componente ciclotômica, que a avaliação é uma unidade algébrica. É consistente com a unidade integral já provada na etapa 405, mas não substitui a identidade de inverso no anel de grupo.

## 5. Limite da conclusão sobre Whitehead

As avaliações e normas não fornecem, por si sós, coordenadas de ([F_3]) em uma base integral de (\operatorname{Wh}(C_{15})). Em particular:
- norma algébrica igual a (1) não implica que a unidade seja raiz da unidade;
- a decomposição racional não é um produto integral de anéis, pois há congruências de colagem entre as componentes;
- a classe em (K_1(\mathbb Z[C_{15}])) deve respeitar essas congruências, e a passagem ao quociente por unidades triviais ainda precisa ser feita.

Portanto, **não** declaramos a torção de (a=4) trivial nem não trivial nesta etapa. O resultado novo é a descrição exata das três avaliações e de suas normas.

## 6. Verificador

O arquivo `simulacoes/torcao_whitehead_lens_15.py` foi ampliado para verificar:
- as identidades de cadeia e o inverso integral já registrados;
- as reduções em (\mathbb Z[t]/(\Phi_3)), (\mathbb Z[t]/(\Phi_5)) e (\mathbb Z[t]/(\Phi_{15}));
- os três resultantes normativos iguais a (1).

As identidades e resultantes foram conferidos por cálculo simbólico exato. A CI remota não foi executada.

## 7. Próximo passo

Construir o quadrado de colagem integral para (\mathbb Z[C_{15}]), identificando as congruências entre as quatro componentes (d=1,3,5,15), e então descrever explicitamente o subgrupo de unidades que representa (\operatorname{Wh}(C_{15})). Só depois disso será legítimo calcular coordenadas integrais para ([F_3]) e comparar com (a=1).

## Referência

James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6, “Torsion and lens spaces”, equações (11.8)–(11.10): https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf
